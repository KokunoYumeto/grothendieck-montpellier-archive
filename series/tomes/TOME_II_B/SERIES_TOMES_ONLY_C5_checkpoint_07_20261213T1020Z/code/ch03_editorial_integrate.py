#!/usr/bin/env python3
"""Apply root-approved Chapter 3 editorial additions, without admissions.

Default is a read-only preflight; --apply saves history, writes the 42
proof anchors first, and then performs the approved editorial changes.
The frozen proposal and every master/consolidation packet are protected.
"""
from __future__ import annotations
import argparse, csv, difflib, hashlib, io, json, os, re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
WORK=BASE.parent
REC=BASE/"records"
FROZEN_RECEIPT_SHA="af168094db6574bd0f4bff284ffffa2b030d372a7a82bf6176306b62a9203733"
FROZEN_CONSOLIDATED_SHA="420e329b079641db9d392bf606f0b99df737fd29c4ab9ddc78273701efe7f020"
PREF="CH03_EDITORIAL_INTEGRATION_"
FORMAL={"lemma","theorem","proposition","corollary","definition","example","remark","correction","counterexample"}
TOKEN=re.compile(r"\\(begin|end)\{([^}]+)\}")
LABEL=re.compile(r"\\label\{([^}]+)\}")

def sha(s):
    return hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()

def load(p):
    return (BASE/p).read_text()

def table(p):
    return list(csv.DictReader(io.StringIO(load(p)),delimiter="\t"))

def atomic(p,s):
    p=BASE/p;p.parent.mkdir(parents=True,exist_ok=True)
    tmp=p.with_name(p.name+".tmp")
    with tmp.open("w",encoding="utf-8",newline="") as f:f.write(s)
    os.replace(tmp,p)

def dump(name,obj):
    atomic("records/"+PREF+name,json.dumps(obj,ensure_ascii=False,indent=2)+"\n")

def tsv(name,rows,fields=None):
    if fields is None:
        fields=list(dict.fromkeys(k for r in rows for k in r))
    b=io.StringIO(newline="")
    w=csv.DictWriter(b,fields,delimiter="\t",lineterminator="\n")
    w.writeheader();w.writerows(rows)
    atomic("records/"+PREF+name,b.getvalue())

def mask_comments(s):
    return re.sub(r"(?<!\\)%[^\n]*",lambda m:" "*len(m[0]),s)

def environments(s):
    stack=[];out=[]
    for m in TOKEN.finditer(mask_comments(s)):
        if m[1]=="begin":stack.append((m[2],m.start()))
        else:
            assert stack and stack[-1][0]==m[2],("unbalanced",m[0],stack[-3:])
            kind,start=stack.pop()
            out.append((kind,start,m.end()))
    assert not stack,stack
    return sorted(out,key=lambda a:a[1])

def assert_outside(s,pos):
    containing=[kind for kind,a,b in environments(s) if a<pos<b]
    assert "proof" not in containing,containing
    assert not any(k in FORMAL for k in containing),containing

def before_formal(s,label):
    needle=r"\label{"+label+"}"
    assert s.count(needle)==1,label
    pos=s.index(needle)
    spans=[(kind,a,b) for kind,a,b in environments(s) if kind in FORMAL and a<=pos<b]
    assert spans,("no formal environment",label)
    _,start,_=min(spans,key=lambda a:a[1])
    # Keep a preceding samepage wrapper attached to the original statement.
    m=re.search(r"\\begin\{samepage\}\s*$",s[:start])
    if m:start=m.start()
    assert_outside(s,start)
    return start

def after_label_line(s,label):
    needle=r"\label{"+label+"}"
    assert s.count(needle)==1,label
    pos=s.index(needle)+len(needle)
    end=s.find("\n",pos)
    pos=len(s) if end<0 else end+1
    assert_outside(s,pos)
    return pos

def insert(s,pos,text):
    return s[:pos]+text.rstrip()+"\n\n"+s[pos:]

def clean_anchor_lines(s,anchor_tex):
    for line in anchor_tex:
        s=s.replace(line+"\n","")
    return s

def preserved_blocks(s):
    return [(kind,s[a:b]) for kind,a,b in environments(s) if kind in FORMAL or kind=="proof"]

def excerpt(kind,row):
    p=WORK/"source"/kind/row["cote"]/row["page_file"]
    lines=p.read_text().replace("\r\n","\n").split("\n")
    a,b=int(row["first_line"]),int(row["last_line"])
    assert 1<=a<=b<=len(lines)
    return "\n".join(x for x in lines[a-1:b] if not x.lstrip().startswith("%")
                     and not x.lstrip().startswith(r"\scanpage"))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--apply",action="store_true")
    args=parser.parse_args()
    applied=REC/(PREF+"RECEIPT.json")
    assert not applied.exists(),"Immutable application receipt already exists; do not replay."
    now=datetime.now(timezone.utc).isoformat()
    stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    protected_paths=[
      "INVENTORY.tsv","CHECK_EVENTS.tsv","LIBRARY_LINKS.tsv",
      "records/INVENTORY_AMENDMENTS.jsonl","LITERATURE.tsv",
      "NEW_FINDINGS.md","TOME_PLAN.md","NOTATION.md",
      "TOME_references.bib","code/ch03_editorial_proposal.py",
      "code/ch03_consolidate_proposal.py","code/passage_headers.py","tools/hislayer.sty",
      "chapters/03_surface_zero_cycles.tex",
      "records/CH03_COMPLETE_PROPOSAL_RECEIPT.json","records/CH03_TAILS_SUPPLEMENT_RECEIPT.json",
    ]
    protected_paths += [str(p.relative_to(BASE)) for p in sorted(REC.glob("CH03_CONSOLIDATED_*"))]
    protected_paths += [str(p.relative_to(BASE)) for p in sorted(REC.glob("CH03_EDITORIAL_*"))
                        if not p.name.startswith(PREF)]
    protected_paths += [str(p.relative_to(BASE)) for p in sorted((BASE/"his").glob("*.tex"))]
    protected={p:sha((BASE/p).read_bytes()) for p in dict.fromkeys(protected_paths) if (BASE/p).exists()}
    assert protected["records/CH03_EDITORIAL_RECEIPT.json"]==FROZEN_RECEIPT_SHA
    assert protected["records/CH03_CONSOLIDATED_RECEIPT.json"]==FROZEN_CONSOLIDATED_SHA

    anchors=table("records/CH03_EDITORIAL_PROOF_ANCHORS_PROPOSED.tsv")
    ideas=table("records/CH03_EDITORIAL_IDEA_INSERTIONS.tsv")
    his=table("records/CH03_EDITORIAL_HIS_PASSAGES_PROPOSED.tsv")
    assert len(anchors)==42 and len(ideas)==17 and len(his)==3
    wrapper="chapters/03_chow_relations.tex"
    before={r["source_file"]:load(r["source_file"]) for r in anchors}
    for r in ideas:before.setdefault(r["source_file"],load(r["source_file"]))
    for p in (wrapper,"TOME.tex","HIS_PASSAGES.tsv"):before.setdefault(p,load(p))
    original_inputs=re.findall(r"\\input\{([^}]+)\}",before[wrapper])
    assert "chapters/03_surface_zero_cycles" not in original_inputs
    new_findings="chapters/00_ch03_new_findings.tex"
    new_his=["his/"+r["id"]+".tex" for r in his]
    for p in [new_findings]+new_his:assert not (BASE/p).exists(),p

    # Phase 1 is validated against all original pinned bytes before any write.
    all_current_labels=set()
    for p in list(BASE.glob("*.tex"))+list((BASE/"chapters").glob("*.tex")):
        all_current_labels.update(LABEL.findall(p.read_text()))
    mapping=[];map_names={};grouped=defaultdict(list);anchor_tex=[]
    for r in anchors:
        file=r["source_file"];s=before[file];line=int(r["insert_after_line"])
        assert sha(s)==r["source_sha256"],("pinned file changed",file)
        assert s.splitlines()[line-1]==r["exact_anchor_line"],("pinned line changed",r)
        suffix=r["result_label"].split(":",1)[1]
        proposed="proof:"+suffix
        collision=proposed in all_current_labels or proposed in map_names.values()
        if collision:
            proposed="proof:"+r["result_label"].replace(":","-")
            assert proposed not in all_current_labels and proposed not in map_names.values(),proposed
        map_names[r["proposed_proof_label"]]=proposed
        insertion=r"\phantomsection\label{"+proposed+"}"
        anchor_tex.append(insertion)
        grouped[file].append((line,insertion))
        mapping.append(dict(r,production_proof_label=proposed,production_insert_tex=insertion,
            collision_resolution="retained result-kind prefix" if collision else "none; short suffix is unique"))
    anchored=dict(before)
    for file,items in grouped.items():
        lines=before[file].splitlines(keepends=True)
        for line,text in sorted(items,reverse=True):
            assert lines[line-1].endswith("\n"),(file,line)
            lines.insert(line,text+"\n")
        anchored[file]="".join(lines)
        assert clean_anchor_lines(anchored[file],anchor_tex)==before[file],file
    after=dict(anchored)
    placement=[]

    # Replace only the opening; retain the exact existing input order and pending part.
    original=after[wrapper]
    first_input=original.index(r"\input{")
    heading_end=re.search(r"\\label\{ch:chow-relations\}\s*\n",original).end()
    heading=original[:heading_end].rstrip()+"\n\n"
    after[wrapper]=heading+load("records/CH03_EDITORIAL_OPENING_PROPOSED.tex").rstrip()+"\n\n"+original[first_input:]
    old_tail=original[original.index(r"\pendingpart"):]
    assert after[wrapper].endswith(old_tail)
    pending=load("records/CH03_EDITORIAL_PENDING_SCOPE_PROPOSED.tex").rstrip()
    after[wrapper]=after[wrapper].rstrip()+"\n\n"+pending+"\n"
    placement.append(dict(item="opening",file=wrapper,target="before first input",
        decision="approved opening replaces old opening; original heading, inputs and pending part retained"))
    placement.append(dict(item="pending surface scope",file=wrapper,target="after original pending paragraphs",
        decision="approved proposal-only surface route; no theorem or global-draft input added"))

    findings=load("records/CH03_EDITORIAL_NEW_FINDINGS_PROPOSED.tex")
    for old,new in map_names.items():findings=findings.replace("{"+old+"}","{"+new+"}")
    assert "ch03-editorial" not in findings
    after[new_findings]=findings
    transition="\\endgroup\n\\input{chapters/01_correspondences}"
    assert after["TOME.tex"].count(transition)==1
    after["TOME.tex"]=after["TOME.tex"].replace(transition,
        "\\input{chapters/00_ch03_new_findings}\n"+transition)
    placement.append(dict(item="22 New findings entries",file=new_findings,target="before the New findings endgroup",
        decision="new file, input once immediately before the unique Chapter1 transition; production proof labels substituted"))

    # Apply all approved IDEA dispositions; one is already present and remains untouched.
    for r in ideas:
        text=r["proposed_tex"];file=r["source_file"];target=r["target"]
        decision="approved insertion before formal environment"
        if not text:
            placement.append(dict(item=r["destination_id"],source_id=r["source_id"],file=file,target=target,
                decision="empty proposal retained: existing explanation and sourceplace already present; approved HIS passage added separately"))
            continue
        if r["destination_id"]=="CH03-EDITORIAL-IDEA-07":
            file=wrapper;target="input chapters/03_conditional_kuga_satake"
            needle=r"\input{chapters/03_conditional_kuga_satake}"
            assert after[file].count(needle)==1
            pos=after[file].index(needle);assert_outside(after[file],pos)
            decision="root-confirmed wrapper placement: KS file receives approved proof anchors only"
        elif r["destination_id"]=="CH03-EDITORIAL-IDEA-15":
            file="chapters/03_chow_finite_criteria.tex";target="prop:ch03-chow-graph-reduction"
            pos=before_formal(after[file],target)
            decision="root-directed override from cohomological graph proposition to Chow-reduction proposition"
        elif target.startswith("sec:"):
            pos=after_label_line(after[file],target)
            decision="section-target insertion after section label, outside every proof"
        else:pos=before_formal(after[file],target)
        after[file]=insert(after[file],pos,text)
        assert after[file].count(text)==1,(r["destination_id"],"duplicate")
        placement.append(dict(item=r["destination_id"],source_id=r["source_id"],file=file,target=target,
            decision=decision,inserted_tex_sha256=sha(text)))

    # The known proof mechanism follows its statement/credit and precedes the determinant bridge.
    bv=load("records/CH03_EDITORIAL_BV_MECHANISM_PROPOSED.tex").rstrip()
    k3="chapters/03_k3.tex"
    dimension_bridge=next(r["proposed_tex"] for r in ideas if r["destination_id"]=="CH03-EDITORIAL-IDEA-03")
    pos=after[k3].index(dimension_bridge);assert_outside(after[k3],pos)
    assert "BCE-BeauvilleVoisin2004" in after[k3][:pos]
    after[k3]=insert(after[k3],pos,bv)
    placement.append(dict(item="Beauville–Voisin mechanism",file=k3,target="after known canonical-mark statement and credit; before determinant bridge",
        decision="approved credited outline only; no new known theorem or mathematical check event"))

    # Passage markers are outside proofs; text is generated only for the three new IDs.
    d="chapters/03_diagonal_graphs.tex"
    marker_targets={
      "ch03-low-factor-relations":"prop:ch03-coordinate-operations",
      "ch03-compatible-equality-loci":"def:ch03-pointed-partitions",
      "ch03-euler-excess":"cor:ch03-low-factor-tables",
    }
    for r in his:
        pid=r["id"];target=marker_targets[pid];marker=r"\hispassage{"+pid+"}"
        assert marker not in after[d]
        pos=before_formal(after[d],target)
        after[d]=insert(after[d],pos,marker)
        placement.append(dict(item=pid,file=d,target="before "+target,
            decision="approved reader marker after the preceding proof/source explanation"))
        match=re.fullmatch(re.escape(r["cote"])+r"_scan(\d+)\.tex",r["page_file"])
        assert match
        head=r"\begin{hisblock}{Grothendieck, Montpellier archive, cote~"+r["cote"]+", p.~"+match[1]+".}"
        after["his/"+pid+".tex"]="\n".join([head,r"\begin{hisfrench}",excerpt("his_french",r),
            r"\end{hisfrench}",r"\begin{hisenglish}",excerpt("his_english",r),
            r"\end{hisenglish}",r"\end{hisblock}",r"\begin{hiscommentary}",r["commentary"],
            r"\end{hiscommentary}",""])
    old_rows=table("HIS_PASSAGES.tsv")
    assert {r["id"] for r in his}.isdisjoint(r["id"] for r in old_rows)
    proposal_his=load("records/CH03_EDITORIAL_HIS_PASSAGES_PROPOSED.tsv")
    header,append=proposal_his.split("\n",1)
    assert before["HIS_PASSAGES.tsv"].splitlines()[0]==header
    assert before["HIS_PASSAGES.tsv"].endswith("\n")
    after["HIS_PASSAGES.tsv"]=before["HIS_PASSAGES.tsv"]+append

    # Verify the original page bytes against the frozen reading receipt.
    for r in table("records/CH03_EDITORIAL_SOURCE_READS.tsv"):
        assert sha((WORK/r["source_path"]).read_bytes())==r["sha256"]
    preview=load("records/CH03_EDITORIAL_HIS_PREVIEW.tex")
    for p in new_his:assert after[p].strip() in preview,p

    # Every old mathematical formal environment and proof is byte-preserved after
    # removing only the newly approved page anchors.
    block_rows=[]
    for file,s in before.items():
        if not file.startswith("chapters/"):continue
        cleaned=clean_anchor_lines(after[file],anchor_tex)
        old_blocks=preserved_blocks(s);new_blocks=preserved_blocks(cleaned)
        assert old_blocks==new_blocks,("changed mathematical block",file)
        block_rows.append(dict(file=file,formal_and_proof_blocks=len(old_blocks),
            before_sequence_sha256=sha(json.dumps(old_blocks,ensure_ascii=False)),
            after_sequence_sha256=sha(json.dumps(new_blocks,ensure_ascii=False)),
            unchanged_except_proof_anchors=True))
    ks="chapters/03_conditional_kuga_satake.tex"
    assert clean_anchor_lines(after[ks],anchor_tex)==before[ks]
    assert re.findall(r"\\input\{([^}]+)\}",after[wrapper])==original_inputs
    assert r"\input{chapters/03_surface_zero_cycles}" not in after[wrapper]
    assert old_tail.rstrip() in after[wrapper]
    assert after["HIS_PASSAGES.tsv"].startswith(before["HIS_PASSAGES.tsv"])
    assert len(list(csv.DictReader(io.StringIO(after["HIS_PASSAGES.tsv"]),delimiter="\t")))==8
    for r in ideas:
        if not r["proposed_tex"]:continue
        hit=[p for p,s in after.items() if r["proposed_tex"] in s]
        assert len(hit)==1,(r["destination_id"],hit)
        assert_outside(after[hit[0]],after[hit[0]].index(r["proposed_tex"]))
    for p in new_his:
        assert not any(x in after[p].splitlines()[0] for x in ("_scan","lines ","http","\\url"))
    # Check every new reference against all production labels, including the new proof anchors.
    labels_after=set()
    for p in list(BASE.glob("*.tex"))+list((BASE/"chapters").glob("*.tex")):
        rel=str(p.relative_to(BASE));labels_after.update(LABEL.findall(after.get(rel,p.read_text())))
    labels_after.update(LABEL.findall(after[new_findings]))
    for old,new in map_names.items():
        assert sum(s.count(r"\label{"+new+"}") for s in after.values())==1,new
        assert old not in after[new_findings]
    refs=re.findall(r"\\(?:ref|eqref|pageref)\{([^}]+)\}",after[new_findings])
    assert all(t in labels_after for t in refs),set(refs)-labels_after
    assert len(re.findall(r"\\textbf\{",after[new_findings]))==22
    assert after["TOME.tex"].count(r"\input{chapters/00_ch03_new_findings}")==1
    for p,h in protected.items():assert sha((BASE/p).read_bytes())==h,p

    changed={p:s for p,s in after.items() if p not in before or s!=before[p]}
    summary={"mode":"apply" if args.apply else "preflight","anchors":42,
        "anchor_name_collisions":sum(r["collision_resolution"]!="none; short suffix is unique" for r in mapping),
        "idea_dispositions":17,"new_idea_paragraphs":16,
        "new_findings":22,"new_reader_passages":3,"changed_or_created_files":len(changed),
        "formal_and_proof_blocks_unchanged":sum(r["formal_and_proof_blocks"] for r in block_rows),
        "KS_body_unchanged_except_anchors":True,"masters_and_frozen_packets_unchanged":True,
        "full_build":"not run; root will perform two-edition LuaLaTeX and visual review",
        "chapter_admission":False}
    if not args.apply:
        print(json.dumps(summary,indent=2));return

    history=REC/("HISTORY_CH03_BEFORE_EDITORIAL_INTEGRATION_"+stamp)
    assert not history.exists();history.mkdir()
    history_manifest={}
    for p in sorted(changed):
        if p in before:
            dest=history/p;dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_text(before[p],encoding="utf-8",newline="")
            history_manifest[p]={"existed":True,"sha256":sha(before[p])}
        else:history_manifest[p]={"existed":False}
    (history/"MANIFEST.json").write_text(json.dumps(history_manifest,indent=2)+"\n")
    approval={
      "at_utc":now,"approved_by":"/root",
      "basis":"Root message explicitly authorizes approved Chapter3 editorial integration; root read full opening, all22 findings, BV/pending fragments, all17 IDEA decisions and insertions, all42 anchor destinations and selected HIS table/commentary.",
      "followup":"Root explicitly agreed IDEA14 existing explanation and IDEA07 wrapper placement.",
      "limits":"No master, frozen packet, global uninput draft, source original, filler or reader-layer edits. KS file changes are only approved proof anchors. Editorial acceptance is not chapter admission.",
      "frozen_proposal_receipt_sha256":FROZEN_RECEIPT_SHA,
      "new_findings_proof_label_convention":"proof:<original result-label suffix>, checked for collisions",
      "history":str(history.relative_to(BASE)),
      "model":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override"
    }
    dump("APPROVAL.json",approval)
    # Write anchors as the first production mutation.
    for p in sorted(grouped):
        assert load(p)==before[p],("concurrent change before anchors",p)
        atomic(p,anchored[p])
    phase1={p:sha((BASE/p).read_bytes()) for p in sorted(grouped)}
    dump("ANCHOR_PHASE.json",{"at_utc":datetime.now(timezone.utc).isoformat(),
        "anchors_written_before_other_edits":True,"file_hashes":phase1,"anchors":42})
    # Then write the already validated editorial result.
    for p,s in changed.items():
        expected=anchored[p] if p in anchored else None
        if expected is not None:assert load(p)==expected,("concurrent editorial change",p)
        else:assert not (BASE/p).exists(),p
        if expected!=s:atomic(p,s)
    for p,s in after.items():assert load(p)==s,p
    for p,h in protected.items():assert sha((BASE/p).read_bytes())==h,p
    tsv("PROOF_ANCHOR_MAP.tsv",mapping)
    tsv("PLACEMENTS.tsv",placement)
    tsv("MATHEMATICAL_TEXT_PRESERVATION.tsv",block_rows)
    delta=[]
    for p in sorted(changed):
        delta.extend(difflib.unified_diff(before.get(p,"").splitlines(keepends=True),
            after[p].splitlines(keepends=True),fromfile="before/"+p,tofile="after/"+p))
    atomic("records/"+PREF+"DIFF.patch","".join(delta))
    for r in placement:
        file=r["file"]
        if "inserted_tex_sha256" in r:
            text=next(x["proposed_tex"] for x in ideas if x["destination_id"]==r["item"])
            r["actual_first_line"]=after[file][:after[file].index(text)].count("\n")+1
    tsv("PLACEMENTS.tsv",placement)
    outputs={p:{"before_sha256":sha(before[p]) if p in before else None,
                "after_sha256":sha(after[p]),"bytes":len(after[p].encode())} for p in sorted(changed)}
    receipt=dict(at_utc=datetime.now(timezone.utc).isoformat(),approval=approval,
        summary=summary,production_changes=outputs,history_manifest=history_manifest,
        protected_before_after_equal=protected,
        anchor_phase_hashes=phase1,
        code_sha256=sha(Path(__file__).read_bytes()),
        proof_anchor_map_sha256=sha((REC/(PREF+"PROOF_ANCHOR_MAP.tsv")).read_bytes()),
        placements_sha256=sha((REC/(PREF+"PLACEMENTS.tsv")).read_bytes()),
        diff_sha256=sha((REC/(PREF+"DIFF.patch")).read_bytes()),
        discrepancies=[
          "IDEA14 has no new paragraph because the approved proposal is empty; existing explanation remains and its reader passage was added.",
          "IDEA07 is in the wrapper before the KS input, as root confirmed, so KS body is changed only by anchors.",
          "IDEA15 uses the root-directed Chow-reduction target, replacing the proposal's cohomological graph target."
        ],
        new_mathematical_events=0,master_mutations=0,chapter_admission=False)
    dump("RECEIPT.json",receipt)
    print(json.dumps(dict(summary,receipt_sha256=sha(applied.read_bytes()),
        history=str(history.relative_to(BASE))),indent=2))

if __name__=="__main__":
    main()

