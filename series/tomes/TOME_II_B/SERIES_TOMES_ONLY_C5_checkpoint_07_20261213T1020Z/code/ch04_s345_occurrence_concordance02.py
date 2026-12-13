#!/usr/bin/env python3
"""Build a read-only-source S3/S4/S5 placement packet. No shared tables are changed.

All mathematical dispositions are explicit human-readable data in REVIEW.
This program only extracts occurrences, hashes witnesses, checks exact joins,
and assembles the packet. Candidate matching never constitutes proof admission.
"""
from __future__ import annotations
import argparse, csv, hashlib, io, json, re, subprocess, sys
from collections import defaultdict, Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/workspace/scratch/5bf771930fc0")
TOME = ROOT / "TOME_II_B"
OUT = TOME / "records/derivations/CH04_S345_OCCURRENCE_CONCORDANCE01_2026-12-06"
INPUTS = {}
READ_CACHE = {}
UTC0 = datetime.now(timezone.utc).isoformat()

def digest(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()

def canonical_bytes(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")

def read(path, required=True):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    key = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    if key in READ_CACHE:
        return READ_CACHE[key]
    if not path.exists():
        if required:
            raise FileNotFoundError(path)
        INPUTS[key] = {"available":False}
        return None
    b = path.read_bytes()
    READ_CACHE[key] = b
    INPUTS[key] = {"sha256":digest(b), "bytes":len(b),
                   "read_utc":datetime.now(timezone.utc).isoformat()}
    return b

def table(path):
    b = read(path)
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig")), delimiter="\t"))

def jsonfile(path):
    return json.loads(read(path).decode("utf-8"))

def jsonfields(text, key="statement"):
    vals = []
    for m in re.finditer(r'"'+re.escape(key)+r'"\s*:\s*', text):
        try:
            val, _ = json.JSONDecoder().raw_decode(text[m.end():])
        except (ValueError, json.JSONDecodeError):
            continue
        if isinstance(val, str):
            vals.append({"text":val, "json_value_start":m.end(), "sha256":digest(val)})
    return vals

def formal_statement_fields(text):
    result=[]
    for m in re.finditer(r"\\begin\{(theorem|proposition|lemma|corollary|counterexample|example)\}(?:\[[^\]]*\])?",text):
        env=m.group(1)
        end=text.find("\\end{"+env+"}",m.end())
        if end<0:
            continue
        end+=len("\\end{"+env+"}")
        val=text[m.start():end]
        if "\\begin{proof}" in val:
            continue
        result.append({"text":val,"source_char_interval":[m.start(),end],"sha256":digest(val),
                       "isolation":"complete formal environment without proof"})
    return result

def isolated_statement_fields(text):
    fields=jsonfields(text)+formal_statement_fields(text)
    if not fields and "\\begin{proof}" not in text and '"statement"' not in text:
        fields=[{"text":text,"sha256":digest(text),"isolation":"whole available plain witness"}]
    return fields

def normalized(text):
    # Only labels and insignificant whitespace are discarded. No hypotheses,
    # exponents, coefficients, degrees, field conditions or twists are changed.
    text = re.sub(r"\\label\{[^{}]*\}", "", text)
    return re.sub(r"\s+", "", text)

def labels(text):
    return re.findall(r"\\label\{([^{}]+)\}", text)

def rowhash(row):
    return digest(canonical_bytes(row))

def matches_alias(row, aliases):
    hits = []
    sid = row.get("source_id","")
    for a in aliases:
        if sid == a or sid == "SOURCE001:"+a or sid.endswith(":"+a):
            hits.append(a)
    return hits

def decision_copy(d):
    return {"coverage":d["coverage"],"destinations":d.get("destinations",[]),"note":d["note"]}

def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

def write_tsv(path, rows, fields):
    with path.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n",
                              extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v
                             for k,v in row.items()})

def source_locator_extract(path, label):
    b = read(path)
    text=b.decode("utf-8")
    at=text.find("\\label{"+label+"}")
    if at<0:
        return None
    begin=text.rfind("\\begin{proposition}",0,at)
    end=text.find("\\end{proposition}",at)
    if begin<0 or end<0:
        raise AssertionError(("unbounded formal statement",path,label))
    end+=len("\\end{proposition}")
    statement=text[begin:end]
    return {"source_file":str(Path(path).relative_to(ROOT)) if Path(path).is_absolute() else str(path),
            "source_file_sha256":digest(b),
            "line_start":text.count("\n",0,begin)+1,
            "line_end":text.count("\n",0,end)+1,
            "labels":labels(statement),"exact_statement":statement,
            "statement_sha256":digest(statement),
            "proof_bodies_extracted":False}

def build():
    chapter_text={}
    for filename, spec in REVIEW["production"].items():
        b=read(TOME/"chapters"/filename)
        assert digest(b)==spec["sha256"], ("production hash changed",filename,digest(b))
        chapter_text[filename]=b.decode("utf-8")
    inv=table(TOME/"INVENTORY.tsv")
    inv_by_id={r["row_id"]:r for r in inv}
    events=table(TOME/"CHECK_EVENTS.tsv")
    library=table(ROOT/"source/index/LIBRARY.tsv")
    links=table(TOME/"LIBRARY_LINKS.tsv")
    intake=TOME/"records/CH04_STATEMENT_INTAKE_2026-12-05"
    stage=TOME/"records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05"
    canonical=table(intake/"EXACT_CANONICAL_STATEMENT_GROUPS.tsv")
    canonical_occ=table(intake/"CANONICAL_SOURCE_OCCURRENCES.tsv")
    formal=table(intake/"FORMAL_STATEMENT_OCCURRENCES.tsv")
    idea_meta=table(intake/"IDEA_OCCURRENCE_METADATA.tsv")
    source_joins=table(intake/"SOURCE001_EXACT_OCCURRENCE_JOINS.tsv")
    transfer=table(intake/"TRANSFER_OCCURRENCES.tsv")
    transfer_adjud=table(TOME/"records/CH04_INCOMING_TRANSFER_ADJUDICATION_2026-12-05.tsv")
    units=table(stage/"STATEMENT_UNITS.tsv")
    unit_occ=table(stage/"UNIT_OCCURRENCES.tsv")
    unit_by_id={r["unit_id"]:r for r in units}
    coverage=table(TOME/"records/CH04_BEYOND_SEVEN_TARGETS_2026-12-06/CANONICAL_TARGET_COVERAGE.tsv")
    canonical_bindings=jsonfile(TOME/"records/CH04_BEYOND_SEVEN_TARGETS_2026-12-06/CANONICAL_OCCURRENCE_BINDINGS.json")
    scoped_bindings=jsonfile(TOME/"records/CH04_OCCURRENCE_SCOPE_FREEZE_2026-12-06/OCCURRENCE_BINDINGS.json")

    prior_paths=[
      "records/CH04_S3_S4_S5_ROOT_COMPARISON.json",
      "records/derivations/ch04_integral_trace_clean_sources_and_verification_2026-12-05.md",
      "records/derivations/ch04_integral_trace_clean_freeze_receipt_2026-12-05.md",
      "records/CH04_FIRST_SECTIONS_REGISTERED.json",
      "records/CH04_STATEMENT_INTAKE_SANITIZED_TARGETS_2026-12-05.md",
      "records/derivations/CH04_S7_SUPPLEMENTAL_OCCURRENCES12_2026-12-06.json"
    ]
    prior={}
    for p in prior_paths:
        b=read(TOME/p)
        prior[p]={"sha256":digest(b),"bytes":len(b)}
    root_review=jsonfile(TOME/"records/CH04_S3_S4_S5_ROOT_COMPARISON.json")
    first_registration=jsonfile(TOME/"records/CH04_FIRST_SECTIONS_REGISTERED.json")

    warnings=[]
    can_records=[]
    canonical_ids=set()
    for c in canonical:
        sid=c["source_id"]
        d=REVIEW["canonical"].get(sid)
        if not d:
            continue
        if d.get("sha256"):
            assert c["statement_sha256"]==d["sha256"], ("canonical statement changed",sid)
        canonical_ids.add(sid)
        copies=[o for o in canonical_occ if o["id"]==sid and o["statement_sha256"]==c["statement_sha256"]]
        can_records.append({"canonical":c,"decision":decision_copy(d),"occurrences":copies})
    for sid in REVIEW["canonical"]:
        if sid not in canonical_ids:
            warnings.append({"kind":"unmatched_canonical_alias","alias":sid})
    formal_records=[]
    for alias,d in REVIEW["formal"].items():
        copies=[f for f in formal if alias in json.loads(f["labels"])]
        assert len(copies)==d["expected_occurrences"], ("formal occurrence count",alias,len(copies))
        assert all(f["statement_sha256"]==d["sha256"] for f in copies), ("formal statement changed",alias)
        formal_records.append({"source_label":alias,"decision":decision_copy(d),"occurrences":copies})

    # Read-only extraction of every supplied b_picard_albanese.tex version.
    allfiles=subprocess.run(["rg","--files","source"],cwd=ROOT,text=True,
                            capture_output=True,check=True).stdout.splitlines()
    bpa_files=[p for p in allfiles if p.endswith("/b_picard_albanese.tex")]
    denominator_formal=[]
    for p in bpa_files:
        r=source_locator_extract(ROOT/p,"prop:bpa-exponent")
        if r:
            r["decision"]={"coverage":"exact_statement",
              "destinations":["prop:ch04-isogeny-inverse-denominator"],
              "note":"Full standalone proposition, distinct from the larger C.4b package."}
            denominator_formal.append(r)
    if not denominator_formal:
        warnings.append({"kind":"missing_standalone_denominator_formal"})

    selected_unit_bindings=[]
    clauses_by_id=defaultdict(list)
    for o in unit_occ:
        uid=o["unit_id"]
        if uid not in REVIEW["units"]:
            continue
        u=unit_by_id[uid]
        assert o["statement_sha256"]==u["statement_sha256"]
        d=decision_copy(REVIEW["units"][uid])
        selected_unit_bindings.append({"occurrence":o,"unit":u,"decision":d})
        if o["occurrence_id"] in inv_by_id:
            clauses_by_id[o["occurrence_id"]].append({"unit_id":uid,
                "statement_sha256":u["statement_sha256"],"decision":d,
                "isolation_method":o["isolation_method"],"source_interval":o["source_interval"],
                "witness_limit":o["witness_limit"]})

    selected_ids=set(clauses_by_id)|set(REVIEW["direct_master"])
    for rid,d in REVIEW["direct_master"].items():
        assert rid in inv_by_id, ("missing current master",rid)
        assert inv_by_id[rid]["source_id"]==d["source_id"],("master alias changed",rid)
    for r in inv:
        if matches_alias(r,REVIEW["canonical"]) or matches_alias(r,REVIEW["ideas"]):
            selected_ids.add(r["row_id"])

    unit_normal=defaultdict(list)
    for uid,d in REVIEW["units"].items():
        u=unit_by_id[uid]
        unit_normal[normalized(u["statement_only"])].append(uid)
    exact_added=[]
    for r in inv:
        for f in isolated_statement_fields(r["statement"]):
            norm=normalized(f["text"])
            if norm in unit_normal and r["row_id"] not in selected_ids:
                selected_ids.add(r["row_id"])
                for uid in unit_normal[norm]:
                    clauses_by_id[r["row_id"]].append({"unit_id":uid,
                      "statement_sha256":unit_by_id[uid]["statement_sha256"],
                      "current_isolated_statement_sha256":f["sha256"],
                      "decision":decision_copy(REVIEW["units"][uid]),
                      "isolation_method":"exact normalized isolated statement equality",
                      "witness_limit":"Equality applies only to the isolated statement witness; enclosing metadata, proof text and tails are not admitted."})
                exact_added.append({"row_id":r["row_id"],"source_id":r["source_id"],
                                    "units":unit_normal[norm]})

    formal_alias_candidates=[]
    all_formal_aliases=set(REVIEW["formal"])|{"prop:bpa-exponent","prop-bpa-exponent"}
    for r in inv:
        alias_hits=matches_alias(r,all_formal_aliases)
        label_hits=sorted(set(labels(r["statement"]))&all_formal_aliases)
        if alias_hits or label_hits:
            formal_alias_candidates.append({"row_id":r["row_id"],"source_id":r["source_id"],
              "source_alias_hits":alias_hits,"formal_label_hits":label_hits,
              "already_reviewed":r["row_id"] in selected_ids,
              "statement_sha256":digest(r["statement"]),
              "note":"An exact alias/label hit is a discovery result, not a proof or statement-equivalence admission."})

    # These are searches over every current row, not over the old 775/840 pools.
    search_patterns={
      "S3":r"(?:univers[a-z]*.{0,50}(?:Lefschetz|matrix|string)|(?:Lefschetz|matrix|string).{0,50}univers[a-z]*|unit.{0,12}lower|weighted.{0,12}lower|lower.{0,30}normaliz|\bSL-08\b|\bCL-SA07-20[4-9]\b|CL-SA07-21[0-6])",
      "S4":r"(?:kernel.{0,45}exponent|exponent.{0,45}kernel|denominator.{0,90}(?:isogen|kernel)|(?:isogen|kernel).{0,90}denominator|d[eé]nominateur.{0,80}(?:noyau|isog[eé]n)|C-SA06-26[4-6]|C\.4b|prop.bpa.exponent|denominator-examples|integral-tate-isogeny)",
      "S5":r"(?:actual.{0,12}Gysin|Gysin.{0,20}kernel|signed.{0,25}trace|WB-0001\.009|actual-kernel|bottom.{0,20}tensor)"
    }
    candidate_rows=[]
    census=[]
    for r in inv:
        fs=jsonfields(r["statement"])
        hay="\n".join(f["text"] for f in fs) if fs else r["statement"]
        hits=[target for target,pat in search_patterns.items()
              if re.search(pat,hay+"\n"+r["source_id"],re.I)]
        known=r["row_id"] in selected_ids
        c={"row_id":r["row_id"],"source_id":r["source_id"],
           "statement_sha256":digest(r["statement"]),
           "statement_characters":len(r["statement"]),
           "row_canonical_json_sha256":rowhash(r),
           "selected_for_bounded_review":known,
           "candidate_targets":hits,
           "search_witness":"isolated JSON statement" if fs else "raw inventory witness",
           "review_claim":"selected bounded witness; see selected records" if known else
              ("search hit only; no full reading claim" if hits else "metadata census only")}
        census.append(c)
        if hits:
            candidate_rows.append(c)

    aliases=set(REVIEW["canonical"])|set(REVIEW["formal"])|set(REVIEW["ideas"])
    aliases|={r["source_id"] for r in inv if r["row_id"] in selected_ids}
    prod_results=[]
    for filename,text in chapter_text.items():
        pattern=r"\\begin\{(theorem|proposition|lemma|corollary|example|counterexample|remark)\}(?:\[[^\]]*\])?"
        for m in re.finditer(pattern,text):
            env=m.group(1)
            end=text.find("\\end{"+env+"}",m.end())
            assert end>=0
            end+=len("\\end{"+env+"}")
            statement=text[m.start():end]
            labs=labels(statement)
            if not labs:
                continue
            main=labs[0]
            aliases.add(main)
            prod_results.append({"file":"chapters/"+filename,
              "file_sha256":REVIEW["production"][filename]["sha256"],
              "environment":env,"label":main,"all_labels":labs,
              "line_start":text.count("\n",0,m.start())+1,
              "line_end":text.count("\n",0,end)+1,
              "exact_statement":statement,"statement_sha256":digest(statement),
              "exact_master_label_hits":[r["row_id"] for r in inv
                 if main in labels(r["statement"]) or r.get("printed_label")==main or r["source_id"]==main],
              "exact_event_statement_hits":[e for e in events if e.get("statement_id")==main],
              "placement":"Root-owned; no master change made."})
    assert len(prod_results)==8,("unexpected production result count",len(prod_results))

    selected_master=[]
    for rid in sorted(selected_ids):
        r=inv_by_id[rid]
        if rid in REVIEW["direct_master"]:
            d=decision_copy(REVIEW["direct_master"][rid])
        else:
            c_alias=matches_alias(r,REVIEW["canonical"])
            i_alias=matches_alias(r,REVIEW["ideas"])
            if c_alias:
                d=decision_copy(REVIEW["canonical"][c_alias[0]])
            elif i_alias:
                d=decision_copy(REVIEW["ideas"][i_alias[0]])
            else:
                ds=[c["decision"] for c in clauses_by_id[rid]]
                d={"coverage":"bounded_isolated_clauses_only",
                   "destinations":sorted({x for q in ds for x in q["destinations"]}),
                   "note":"Use the individual unit dispositions. No enclosing raw master row is promoted."}
        selected_master.append({"master_row":r,"statement_sha256":digest(r["statement"]),
            "row_canonical_json_sha256":rowhash(r),"isolated_json_statements":jsonfields(r["statement"]),
            "decision":d,"clause_bindings":clauses_by_id.get(rid,[]),
            "unchanged_status":r.get("status"),"unchanged_checks":r.get("checks"),
            "enclosing_tail_limit":"A 4000-character witness may be a truncated original; no absent tail is supplied." if len(r["statement"])>=4000 else ""})

    event_records=[]
    for e in events:
        basis=[]
        sid=e.get("statement_id","")
        if sid in aliases or sid in selected_ids:
            basis.append({"kind":"exact_statement_id","value":sid})
        for r in selected_master:
            if e.get("event_id") and e["event_id"] in r["master_row"].get("checks",""):
                basis.append({"kind":"existing_master_checks_reference","row_id":r["master_row"]["row_id"]})
        # Source IDs may be a JSON list or delimited text; use exact members.
        raw=e.get("source_ids","")
        try:
            ss=json.loads(raw)
            if not isinstance(ss,list):
                ss=[ss]
        except Exception:
            ss=re.split(r"[;|\n]",raw)
        for sid2 in ss:
            if isinstance(sid2,str) and sid2.strip() in aliases:
                basis.append({"kind":"exact_event_source_id","value":sid2.strip()})
        if basis:
            event_records.append({"event":e,"binding_basis":basis})

    method_obligations=[
      {"label":"eq:ch04-integral-matrix-unit","target":"S3",
       "content":"E^(m)_(ba)=L^b R_m Lambda^a; threshold projections P=1-L Lambda, Q_t=P Lambda^t L^t P, R_t=Q_t-Q_(t+1).",
       "disposition":"Retain the bottom-threshold proof as a distinct complete method."},
      {"label":"eq:ch04-top-bottom-projection","target":"S3",
       "content":"R_m=Lambda^m(1-Lambda L)L^mP, including m=0 and the zero-length string.",
       "disposition":"Retain the separately verified endpoint formula."},
      {"proof_title":"A proof by removing the longest string","target":"S3",
       "content":"T=L^n Lambda^n; longest-block units Lambda^(n-b) T L^(n-a); remove the diagonal block identity and induct.",
       "disposition":"Retain this inherited proof separately from the bottom-threshold proof."},
      {"target":"S3","content":"Hard-Lefschetz primitive/string decomposition over the coefficient category actually used.",
       "disposition":"Required context for the last general-representation clause; not proved by the assumed-decomposition corollary."},
      {"target":"S3","content":"Arbitrary-base-ring graded universal property, uniqueness with prescribed projectors, and ungraded conjugation.",
       "disposition":"Separate statements; no full placement in the present S3."},
      {"target":"S4","content":"Full finite group scheme, actual Hom lattice and fppf descent; distinguish scheme exponent from rank and from geometric points.",
       "disposition":"Retain all three distinctions and the exact arbitrary-field scope."},
      {"target":"S4","content":"Mixed-curve realization, normalized divisor inverse and integral Tate-lattice index.",
       "disposition":"Remain outside S4; no whole-row promotion of C.4b or IIB-C14."},
      {"target":"S5","content":"Dual coefficient restriction, degree D-1 to D+1, twist (-1), geometric Frobenius, actual kernel, no semisimplicity required.",
       "disposition":"All are essential to the exact statement."}
    ]

    selected_ideas=[]
    for meta in idea_meta:
        if meta["id"] not in REVIEW["ideas"]:
            continue
        p=ROOT/meta["source_file"]
        source_rows=table(p)
        logical=int(meta["logical_row"])
        row=source_rows[logical-1]
        if row.get("id")!=meta["id"]:
            raise AssertionError(("idea logical row mismatch",meta["occurrence_id"],row.get("id")))
        selected_ideas.append({"metadata":meta,"source_row":row,
          "source_row_canonical_json_sha256":rowhash(row),
          "decision":decision_copy(REVIEW["ideas"][meta["id"]])})

    relevant_tokens=aliases|set(REVIEW["units"])
    def relevant(row):
        vals=list(row.values())
        return any(isinstance(v,str) and (v in relevant_tokens or
              any(a in v for a in REVIEW["canonical"]) or
              any(a in v for a in REVIEW["ideas"])) for v in vals)
    selected_joins=[r for r in source_joins if relevant(r)]
    selected_transfer=[r for r in transfer if relevant(r) or
        any(r.get("occurrence_id")==b["occurrence"]["occurrence_id"] for b in selected_unit_bindings)]
    selected_transfer_adjud=[r for r in transfer_adjud if relevant(r)]

    # Carry every matching binding from older pools, preserving original objects.
    def select_objects(data):
        if isinstance(data,list):
            result=[]
            for x in data:
                serialized=json.dumps(x,ensure_ascii=False)
                if any(rid in serialized for rid in selected_ids):
                    result.append(x)
            return result
        if isinstance(data,dict):
            return {k:select_objects(v) for k,v in data.items() if isinstance(v,(dict,list))}
        return []
    old_bindings=select_objects(scoped_bindings)
    can_binding_selected=[r for r in canonical_bindings
       if any(s in json.dumps(r,ensure_ascii=False) for s in canonical_ids)] if isinstance(canonical_bindings,list) else canonical_bindings

    library_queries=[]
    for alias in sorted(aliases):
        if alias.startswith("draft/"):
            continue
        lhits=[r for r in library if any(alias==v for v in r.values())]
        thits=[r for r in links if any(alias==v for v in r.values())]
        library_queries.append({"alias":alias,"exact_source_registry_hits":lhits,
          "exact_tome_link_hits":thits,
          "obligation":"Verify the result identity and destination before inserting any macro." if lhits or thits else
          "No exact registered number found in the searched tables. Root must resolve or create the correct association; do not borrow a nearby result number."})

    citekeys=set()
    for text in chapter_text.values():
        for m in re.finditer(r"\\[A-Za-z]*cite[A-Za-z]*(?:\s*\[[^\]]*\]){0,2}\s*\{([^}]+)\}",text,re.S):
            citekeys.update(k.strip() for k in m.group(1).split(","))
    source_credit={"new_primary_openings_by_this_comparison":[POST_DRAFT_METADATA],
      "production_citation_keys":sorted(citekeys),"entries":REVIEW["source_credit"],
      "prior_review_receipts":prior,
      "new_bibliography_keys_requested":[],
      "limitations":["The inherited Mumford 1970 p.169 citation was not opened for the scoped review and is not used as fresh support.",
        "The SGA4half orientation discrepancy is in supplied local transcription; no published-primary correction is claimed.",
        "The root-owned weights crosslink is retained without new verification.",
        "The later SGA5 blow-up locator repair was reported by root; it is not a new S3/S4/S5 source opening by this worker."]}
    expected_keys={e["key"] for e in REVIEW["source_credit"]}
    assert citekeys==expected_keys,("citation key set changed",citekeys,expected_keys)

    # Meaningful data-integrity/coverage adverse controls.
    s3=REVIEW["canonical"]["B-LA:universal-ring"]["sha256"]
    assert s3!=digest("altered statement with the same source alias")
    assert REVIEW["direct_master"]["IDX-05802"]["coverage"]=="partial_clauses"
    assert REVIEW["direct_master"]["IDX-00532"]["coverage"]=="partial_clauses"
    assert len(formal_records[0]["occurrences"])==8 and len(formal_records[1]["occurrences"])==8
    for rid in ["IDX-07420","IDX-07422","IDX-07423"]:
        assert rid in inv_by_id
        assert any(c["row_id"]==rid for c in census)
    assert normalized(r"\label{a} x^{D-1}(-1)") == normalized(r"\label{b} x^{D-1}(-1)")
    assert normalized(r"x^{D-1}(-1)") != normalized(r"x^{D+1}(1)")
    controls={"definition":"Exact statement comparison discards only labels/whitespace; all mathematical data are retained.",
      "positive_label_control":True,"adverse_degree_and_twist_control":True,
      "adverse_same_alias_different_hash_rejected":True,
      "mixed_C4b_and_Tate_lattice_rows_remain_partial":True,
      "all_eight_formal_versions_in_each_main_family_preserved":True,
      "complete_inventory_recovers_all_three_known_S7_omissions":True,
      "mathematical_computations_rerun":False,
      "earlier_computation_receipts_preserved":True}

    summary={"utc_started":UTC0,"identity":REVIEW["identity"],
      "production":REVIEW["production"],
      "counts":{"current_inventory":len(inv),"complete_current_census":len(census),
         "selected_current_master_rows":len(selected_master),
         "selected_unit_occurrences":len(selected_unit_bindings),
         "canonical_groups":len(can_records),
         "canonical_occurrences":sum(len(r["occurrences"]) for r in can_records),
         "main_formal_versions":sum(len(r["occurrences"]) for r in formal_records),
         "denominator_formal_versions":len(denominator_formal),
         "idea_metadata_occurrences":len(selected_ideas),
         "source001_joins":len(selected_joins),
         "incoming_transfer_occurrences":len(selected_transfer),
         "incoming_transfer_adjudications":len(selected_transfer_adjud),
         "preserved_check_events":len(event_records),
         "printed_labelled_results":len(prod_results),
         "broad_search_candidates":len(candidate_rows),
         "new_exact_isolated_statement_duplicates":len(exact_added),
         "formal_alias_candidates":len(formal_alias_candidates)},
      "warnings":warnings,"exact_added":exact_added,
      "review_scope":"Only selected bounded witnesses are source/statement reviewed. Complete census and search candidates do not claim full reading.",
      "mutations":"Only new own derivation packet and own generator; shared sources and production unchanged.",
      "admission":"none; root owns actual placement and any context or library-link completion."}

    exposure={"identity":REVIEW["identity"],
       "purpose":"Postfreeze source/statement comparison; not an independent reproof.",
       "read_in_full":["All three accepted current production sections",
          "CH04_S3_S4_S5_ROOT_COMPARISON.json",
          "ch04_integral_trace_clean_sources_and_verification_2026-12-05.md",
          "ch04_integral_trace_clean_freeze_receipt_2026-12-05.md",
          "CH04_FIRST_SECTIONS_REGISTERED.json",
          "The complete relevant S3/S4/S5 standalone target statements",
          "Selected canonical/formal statements and scope units identified in the packet"],
       "new_bounded_source_exposure":[
          "Inherited b_picard_albanese.tex lines 486–502: full denominator proposition; the preceding read at lines 462–487 also exposed the mixed-HL proof conclusion and setup.",
          "IDX-05376 / SL-08: available opening statement and bottom-threshold proof, then the universal-property statement/proof and ungraded-conjugation paragraph; the master witness ends in an incomplete exterior-lattice sentence.",
          "Selected isolated JSON statements and bounded raw master witnesses in CURRENT_MASTER_BINDINGS.json; not unavailable original dossier tails.",
          "Incidental first-1300-character prefixes: IDX-02302, IDX-02389, IDX-05374, IDX-05716 and IDX-05810; no proof admission follows.",
          "Incidental isolated statement search false positives: IDX-00509, IDX-00536, IDX-00537 and IDX-03716; outside these targets.",
          "Complete-inventory keyword outputs exposed identifiers and short prefixes; some tool output was truncated and its unseen parts were not read."
       ],
       "not_claimed":["No new isogeny/Tate theorem-passage opening; the postdraft Milne title/metadata opening and incidental returned text are separately disclosed",
          "No rereading or rerun of the full earlier computation program",
          "No full reading of all 9735 inventory statements or every candidate",
          "No unavailable original dossier source, unverified weights paper or unpublished tail read",
          "No new independent reproof and no human verification"],
       "operational":"Executor disconnects interrupted read-only passes. Session-storage drafts were not described as persisted before file/hash verification."}

    payloads={
      "SUMMARY.json":summary,
      "REVIEW_MAP.json":REVIEW,
      "CURRENT_MASTER_BINDINGS.json":selected_master,
      "FULL_INVENTORY_ALIAS_SEARCH.json":formal_alias_candidates,
      "CANONICAL_OCCURRENCE_BINDINGS.json":can_records,
      "FORMAL_VERSION_BINDINGS.json":{"main_families":formal_records,"denominator_versions":denominator_formal},
      "UNIT_OCCURRENCE_BINDINGS.json":selected_unit_bindings,
      "IDEA_CONTEXT_BINDINGS.json":selected_ideas,
      "SOURCE001_JOINS.json":selected_joins,
      "INCOMING_TRANSFERS.json":{"selected_occurrences":selected_transfer,"selected_adjudications":selected_transfer_adjud,"all_intake_occurrences_preserved":transfer,"all_prior_adjudications_preserved":transfer_adjud,"unselected_scope":"Preserved source metadata only; no new S3/S4/S5 reading or admission claimed."},
      "PRIOR_SCOPE_BINDINGS.json":old_bindings,
      "PRIOR_CANONICAL_BINDINGS.json":can_binding_selected,
      "INHERITED_CHECK_EVENTS.json":event_records,
      "PRINTED_AUXILIARIES.json":prod_results,
      "METHOD_AND_CONTEXT_OBLIGATIONS.json":method_obligations,
      "LIBRARY_LINK_OBLIGATIONS.json":library_queries,
      "SOURCE_CREDIT.json":source_credit,
      "PRIOR_REVIEW_BINDINGS.json":{"receipts":prior,"root_comparison":root_review,"first_registration":first_registration},
      "EXPOSURE.json":exposure,
      "COVERAGE_CONTROLS.json":controls,
      "POST_DRAFT_PRIMARY_METADATA_OPENING.json":POST_DRAFT_METADATA,
      "INPUT_SNAPSHOT.json":INPUTS
    }
    return summary,payloads,census,candidate_rows

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--freeze",action="store_true")
    args=parser.parse_args()
    summary,payloads,census,candidates=build()
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    print("CANDIDATES_NOT_SELECTED",json.dumps([
      {"row_id":r["row_id"],"source_id":r["source_id"],"targets":r["candidate_targets"]}
      for r in candidates if not r["selected_for_bounded_review"]],ensure_ascii=False))
    if not args.freeze:
        return
    if summary["warnings"]:
        raise RuntimeError("Resolve all alias/extraction warnings before freezing.")
    OUT.mkdir(parents=True,exist_ok=False)
    for filename,obj in payloads.items():
        write_json(OUT/filename,obj)
    fields=["row_id","source_id","statement_sha256","statement_characters",
        "row_canonical_json_sha256","selected_for_bounded_review","candidate_targets",
        "search_witness","review_claim"]
    write_tsv(OUT/"COMPLETE_CURRENT_INVENTORY_CENSUS.tsv",census,fields)
    write_tsv(OUT/"FULL_INVENTORY_SEARCH_CANDIDATES.tsv",candidates,fields)
    assert digest(REPORT_DRAFT)==MEMORY_RECEIPT["sha256"], "Session-memory draft digest changed"
    (OUT/"SESSION_MEMORY_DRAFT01.md").write_text(REPORT_DRAFT,encoding="utf-8")
    write_json(OUT/"SESSION_MEMORY_DRAFT01_RECEIPT.json",MEMORY_RECEIPT)
    report=REPORT+"\n\n## Frozen extraction counts\n\n"+json.dumps(summary["counts"],ensure_ascii=False,indent=2)+"\n"
    (OUT/"REVIEW_AND_HANDOFF.md").write_text(report,encoding="utf-8")
    products=[]
    for p in sorted(OUT.iterdir()):
        if p.is_file():
            b=p.read_bytes()
            products.append({"path":str(p.relative_to(TOME)),"sha256":digest(b),"bytes":len(b)})
    script=Path(__file__).resolve()
    receipt={"frozen_utc":datetime.now(timezone.utc).isoformat(),
      "identity":REVIEW["identity"],"generator":{"path":str(script.relative_to(TOME)),
      "sha256":digest(script.read_bytes())},"files":products,"inputs":INPUTS,
      "admission":"none; subject to root review and root-owned placement"}
    path=OUT/"FREEZE_RECEIPT.json"
    write_json(path,receipt)
    print("FROZEN_RECEIPT",str(path),digest(path.read_bytes()))

REVIEW = json.loads(r'''{"identity":{"model":"GPT-6 Astra (OpenAI)","mode":"ChatGPT Pro mode","reasoning_effort":"not separately exposed","volume":"TOME_II_B","work_type":"same-model source/statement comparison after independent proofs and root review; not a new independent reproof","human_verification":false,"approval":"Subject to root review; no master placement or admission is made here."},"production":{"04_integral_operators.tex":{"sha256":"a6388b0824befc485d1c88557301eb34aa2c61ab7aeae75b7823d5ae08b8448c","target":"S3"},"04_isogeny_denominators.tex":{"sha256":"ee0981f0baf119c4dedae7677f9ace8ba2d5ecc3c2c31e36a128888b29048d10","target":"S4"},"04_affine_trace.tex":{"sha256":"039758e646726d2744fde7274e938c6112df93e1f9caa4770dd952e003b563f6","target":"S5"}},"canonical":{"B-LA:universal-ring":{"sha256":"de956b5dd6f4b85303fb37dad84de3898b98d6f69f28313b828ab4e6639e792f","coverage":"exact_statement","destinations":["thm:ch04-integral-lefschetz-algebra"],"note":"Unit-step integral operators; one string of each length. The two production proofs are retained separately."},"WB-0001.009":{"sha256":"ea1fdf940ac42b9f1bd07dd335b0a109b73206b35a0baef9598b5872f43e13db","coverage":"exact_statement","destinations":["prop:ch04-gysin-trace-remainder","ex:ch04-affine-nonzero-kernel","rem:ch04-empty-affine-hypersurface"],"note":"Includes the actual, twisted Gysin kernel; the dual-coefficient restriction hypotheses; and the possibly empty hypersurface."},"E:RESEARCH_SA06:C.4b":{"sha256":"374a5b83c4248e58a1cd533776ee0a1804c232cea5309155218652a42e34d4f7","coverage":"partial_clauses","destinations":["prop:ch04-isogeny-inverse-denominator","ex:ch04-denominator-distinction"],"note":"Only actual-Hom inverse integrality, full finite group-scheme kernel exponent, and its prime support. Mixed curve maps, normalized inverse divisors, and integral Tate-lattice indices are not supplied by S4."},"B-PA:denominator-examples":{"sha256":"ddb04ef252735c45c00d74c81538baae9cce9e3a9f08ade94479849d8d7b66db","coverage":"partial_clauses","destinations":["ex:ch04-denominator-distinction"],"note":"Multiplication and diagonal-product examples are exact. The printed mu_p calculation distinguishes scheme exponent from geometric points, but it does not construct an ordinary elliptic Frobenius isogeny."},"B-PA:integral-tate-isogeny":{"sha256":"5bf77b94f004b6701dc9d99b44a0e23420852f359e2d0cdbd34f1916565590c8","coverage":"outside_with_related_input","destinations":[],"note":"The integral Tate-module index and invertibility statement remains outside S4. Its elementary prime-support input is covered by the denominator proposition."},"B-PA:divisor-hom":{"coverage":"outside","destinations":[],"note":"The integral Picard quotient/Hom identification is a separate geometric input, not a consequence of S4."},"B-PA:mixed-polarization":{"coverage":"outside","destinations":[],"note":"Mixed polarization construction remains outside S4."},"B-PA:jacobian-realization":{"coverage":"outside","destinations":[],"note":"Jacobian realization is not printed in S4."},"B-LA:strings":{"sha256":"f5f4fe18b46919596e05e4eab5e6c2404244e5f21eef73be2179d5db1d67681e","coverage":"conditional_context","destinations":["cor:ch04-string-multiplicities"],"note":"The production corollary assumes an explicit string decomposition. A general hard-Lefschetz-to-primitive-decomposition result must be supplied or linked separately."},"B-LA:central-annihilators":{"coverage":"outside","destinations":[],"note":"Intrinsic degree projectors and central annihilators in a general subalgebra are not proved by the explicit-string matrix-unit theorem."},"B-LA:degree-projectors":{"coverage":"outside","destinations":[],"note":"Both cutoff/inverse hypotheses and reconstruction in a general algebra remain separate."},"B-LA:primitive-projectors":{"coverage":"outside","destinations":[],"note":"Reconstruction of primitive projectors from inverse maps is a distinct statement."},"B-LA:integral-exterior":{"coverage":"distinct_adverse_control_outside","destinations":["ex:ch04-weighted-lowering-integral"],"note":"S3 proves a weighted-string integral obstruction. It does not print the distinct rank-four symplectic exterior-lattice calculation omega^2=2 vol."},"B-LA:ungraded-nonuniqueness":{"coverage":"outside","destinations":[],"note":"Conjugation by 1+tL and failure of an ungraded universal property remain separate."},"B-PA:mixed-lefschetz":{"coverage":"outside","destinations":[],"note":"Mixed degree-one hard Lefschetz and realization inverses remain outside S4."}},"formal":{"prop-bl-universal":{"sha256":"4a68de06e9e04cc6cb7730ecf70be9f834392cc78ebba28c7c8d757b00e92431","expected_occurrences":8,"coverage":"ring_exact_representation_conditional_context","destinations":["thm:ch04-integral-lefschetz-algebra","cor:ch04-string-multiplicities"],"note":"The matrix-ring and degree assertions are exact. The final assertion for every graded Lefschetz space uses the primitive/string decomposition, whereas the printed multiplicity corollary assumes that decomposition. Keep this explicit context dependency."},"prop-bl-actual-kernel":{"sha256":"f993f7918708fa3f1a0ee7abc69eab4f2bf4602c077ad3698a35d048e5cb65be","expected_occurrences":8,"coverage":"exact_statement","destinations":["prop:ch04-gysin-trace-remainder"],"note":"All eight formal versions are preserved, including superseded and current001 witnesses."}},"units":{"U0115":{"coverage":"outside","note":"Tensor-automorphism/Tate-twist issue is outside S3."},"U0116":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"The coefficient a(m-a+1) and the need to distinguish unit and classical lowering are printed. The full D/D-sharp conversion and the exterior-model calculation are not printed here."},"U0142":{"coverage":"outside_with_related_input","note":"Mixed degree-one ample Lefschetz and abelian realization; S4 supplies a denominator ingredient only."},"U0149":{"coverage":"outside","note":"General corner-grading algebra statement is separate from the explicit string model."},"U0150":{"coverage":"outside","note":"Intrinsic projector/annihilator statement needs its two-sided inverse hypotheses."},"U0151":{"coverage":"outside","note":"Subring projector containment and both support conditions remain separate."},"U0152":{"coverage":"conditional_context","destinations":["cor:ch04-string-multiplicities"],"note":"General hard Lefschetz implies primitive decomposition; production assumes the decomposition."},"U0153":{"coverage":"outside","note":"Equivalences between algebraic inverse maps, lowering and projectors are outside S3."},"U0154":{"coverage":"exact_isolated_clause","destinations":["thm:ch04-integral-lefschetz-algebra"],"note":"L Lambda and Lambda L endpoint calculations are explicitly proved in the string model. This does not close an enclosing truncated master row."},"U0155":{"coverage":"distinct_adverse_control_outside","destinations":["ex:ch04-weighted-lowering-integral"],"note":"The ordinary symplectic exterior lattice and factorial obstruction are not the printed weighted-string counterexample."},"U0156":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"Weighted string coefficients are printed; the identification with ordinary symplectic contraction remains separate."},"U0157":{"coverage":"exact_corrected_isolated_clause","destinations":["thm:ch04-integral-lefschetz-algebra"],"note":"Correct positions are 0 through n-i, not 0 through 2n-i. Preserve the inherited wrong-bound correction and the unavailable enclosing tail."},"U0158":{"coverage":"outside","note":"General graded universal property and prescribed degree projectors are not proved from the printed assumed-decomposition corollary alone."},"U0159":{"coverage":"outside","note":"Inverse-composite support correction remains outside S3."},"U0160":{"coverage":"outside","note":"The ungraded conjugation counterexample is distinct and remains open for placement."},"U0161":{"coverage":"outside","note":"Opposite/dual algebra and grading reversal remain outside S3."},"U0162":{"coverage":"special_case_only","destinations":["thm:ch04-integral-lefschetz-algebra","cor:ch04-string-multiplicities"],"note":"Longest-block peeling and nonzero multiplicities give the explicit-model case; retain the general top-block test separately."},"U0163":{"coverage":"outside","note":"The six-dimensional top-power-without-full-HL counterexample is not the S3 weighted-lowering counterexample."},"U0164":{"coverage":"outside","note":"Dependence on the chosen Lefschetz operator and scaling question remains outside S3."},"U0482":{"coverage":"outside","note":"General projector reconstruction with grading hypotheses remains separate."},"U0484":{"coverage":"outside","note":"Graded correspondence versus ordinary endomorphism/tensor character distinction remains separate."},"U0497":{"coverage":"partial_clauses","destinations":["thm:ch04-integral-lefschetz-algebra","ex:ch04-weighted-lowering-integral"],"note":"The unit-generated ring and classical coefficient overlap. Rational sl2/Casimir generation and the merged source context are not all printed."},"U0668":{"coverage":"heading_only","note":"A subsection heading is not a mathematical statement and cannot be promoted by S4."},"U0675":{"coverage":"partial_clauses","destinations":["thm:ch04-integral-lefschetz-algebra","ex:ch04-weighted-lowering-integral"],"note":"Integral unit-step algebra and weighted obstruction are printed; the bracket calculations and equality Q[E,Lambda]=Q[E,F,H] are not a printed S3 result."},"U0829":{"coverage":"exact_statement","destinations":["thm:ch04-integral-lefschetz-algebra"],"note":"Current SOURCE001 universal-ring statement."},"U0830":{"coverage":"exact_statement","destinations":["prop:ch04-gysin-trace-remainder"],"note":"Current SOURCE001 actual-kernel statement."},"U1146":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"Only the lowering-normalization distinction overlaps; manuscript A/B/C/D dictionary and remaining implications stay separate."},"U1148":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"Weighted coefficient is printed; the diagonal conversion and repeated (m!)^2 top factor are not printed as such."},"U1149":{"coverage":"outside","note":"The independently prescribed universal map and its projectors remain separate."},"U1151":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"Distinct literal version of the unit/classical conversion and factorial claim; preserve separately."}},"direct_master":{"IDX-00530":{"coverage":"partial_clauses","destinations":["prop:ch04-isogeny-inverse-denominator"],"note":"Rational inverse and d=1 integrality in the actual Hom lattice follow. The normalized Poincare-divisor realization is outside S4.","source_id":"E:DOSSIER_MOTIFS:C-SA06-264"},"IDX-00531":{"coverage":"exact_isolated_statement_with_historical_correction","destinations":["prop:ch04-isogeny-inverse-denominator","ex:ch04-denominator-distinction"],"note":"The isolated modern statement is exactly the kernel-exponent formula. Preserve the distinct historical order-of-kernel assertion as refuted, and do not claim the unavailable enclosing tail.","source_id":"E:DOSSIER_MOTIFS:C-SA06-265"},"IDX-00532":{"coverage":"partial_clauses","destinations":["prop:ch04-isogeny-inverse-denominator"],"note":"Prime support is exact; integral Tate-module invertibility/index is not proved in S4.","source_id":"E:DOSSIER_MOTIFS:C-SA06-266"},"IDX-05376":{"coverage":"partial_clauses","destinations":["thm:ch04-integral-lefschetz-algebra","cor:ch04-string-multiplicities","ex:ch04-weighted-lowering-integral"],"note":"The corrected integral product matrix ring, index range and rank are covered. General arbitrary-base-ring universal property, ungraded conjugation, and exterior-lattice realization are not wholly printed; available master witness ends in an incomplete sentence.","source_id":"E:HODGE_SIGN:SL-08"},"IDX-05427":{"coverage":"partial_clauses","destinations":["thm:ch04-integral-lefschetz-algebra","ex:ch04-weighted-lowering-integral"],"note":"Only normalized integral string algebra and normalization distinction. Do not treat the whole source finding about arbitrary-base-ring universality, exterior models or characteristic-zero qualifications as closed.","source_id":"E:HUA_FINDINGS:16-universal-lefschetz-ring"},"IDX-05802":{"coverage":"partial_clauses","destinations":["prop:ch04-isogeny-inverse-denominator","ex:ch04-denominator-distinction"],"note":"Kernel-exponent/actual-Hom clauses only; retain mixed-curve maps, normalized inverse divisors, and integral Tate-lattice index claims.","source_id":"E:RESEARCH_SA06:C.4b"},"IDX-02988":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"Weighted coefficient overlap only; keep D-conversion and factorial iteration separately.","source_id":"E:DOSSIER_MOTIFS:SA05-C1083"},"IDX-02640":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"Earlier literal normalization version; coefficient printed, D-conversion and factorial iteration not printed.","source_id":"E:DOSSIER_MOTIFS:SA05-1004"},"IDX-02665":{"coverage":"outside","destinations":[],"note":"Prescribed universal algebra map/projector comparison is not the concrete ring theorem.","source_id":"E:DOSSIER_MOTIFS:SA05-1029"},"IDX-02986":{"coverage":"partial_clauses","destinations":["ex:ch04-weighted-lowering-integral"],"note":"Normalization distinction only; retain the manuscript/printed A/B/C/D dictionary separately.","source_id":"E:DOSSIER_MOTIFS:SA05-C1081"},"IDX-03370":{"coverage":"outside","destinations":[],"note":"Relative Chow/sl2 degree shifts are a separate claim.","source_id":"E:DOSSIER_MOTIFS:SA06-261"}},"ideas":{"IIB-C14":{"coverage":"partial_clauses","destinations":["prop:ch04-isogeny-inverse-denominator","ex:ch04-denominator-distinction"],"note":"Keep mixed-ample degree-one Lefschetz, both realization inverses, and the actual ordinary elliptic Frobenius example as unplaced context. Preserve all three old master occurrences and all incoming transfer decisions."},"IIB-C23":{"coverage":"partial_clauses","destinations":["thm:ch04-integral-lefschetz-algebra","ex:ch04-weighted-lowering-integral"],"note":"The unit-string integral algebra and lowering distinction are printed. General degree-projector construction with two cutoffs, exterior-lattice counterexample and ungraded conjugation remain distinct."},"B-LA:actual-kernel":{"coverage":"exact_mathematics_external_crosslink_pending","destinations":["prop:ch04-gysin-trace-remainder","ex:ch04-affine-nonzero-kernel"],"note":"Identity and conic example are covered without semisimplicity. Retain the root-owned 2611.00789v3 section 5 weights crosslink as a separate unresolved bibliographic/context obligation, not a newly verified input."},"IIB-C24":{"coverage":"outside","destinations":[],"note":"Top power does not replace all hard-Lefschetz maps; separate counterexamples remain unplaced."},"IIB-C25":{"coverage":"outside","destinations":[],"note":"Restriction/Gysin string endpoint formulas and critical mixed square powers are outside S3/S5."},"IIB-C27":{"coverage":"outside","destinations":[],"note":"Global projector induction and algebraicity gates are outside S3/S5."}},"source_credit":[{"key":"MilneAV2022","locator":"Proposition 8.1, p. 12; degree paragraph and Theorem 8.2, pp. 13–14 (version 2 January 2022)","role":"Isogenies finite flat, degree equals kernel-scheme rank, multiplication degree.","exposure":"The mathematical isogeny locators were previously opened by the clean worker and root as documented in the reviewed receipts. A later exact-URL title/metadata opening is separately disclosed; the isogeny/Tate passages were not newly read in it."},{"key":"CH04-FGA212","locator":"Exposé 212, Theorems 5.1 and 5.3, Corollaries 5.4 and 5.5, pp. 110–112; Theorem 7.2 and Corollaries 7.3 and 7.4, pp. 115–116.","role":"Finite possibly infinitesimal subgroup quotients, fppf descent, imperfect-field scope.","exposure":"Supplied LaTeX reading recorded in prior source receipts; no new scan or primary opening by this comparison."},{"key":"CH04-SGA4XIV","locator":"Exposé XIV, Corollary 3.2, pp. 159–160.","role":"Affine cohomological vanishing with torsion prime to the characteristic and the l-adic passage used in the production proof.","exposure":"Prior supplied-LaTeX check preserved."},{"key":"CH04-SGA4XVIII","locator":"Exposé XVIII, 3.2.5 and 3.2.6.2, pp. 585–586.","role":"Smooth purity/duality and the positive (D)[2D] convention.","exposure":"Prior supplied-LaTeX check preserved. The local SGA4half transcription sign issue is not alleged to be a published-source error."},{"key":"SGA4HalfCycles","locator":"Rapport, 1.8 and 4.10–4.11; Applications, 1.13.","role":"l-adic passage, trace formula and smooth duality as exactly recorded in the prior receipts.","exposure":"Prior supplied-LaTeX checks preserved; do not broaden them into a full-volume reading."},{"key":"CH04-SGA4XVII","locator":"Exposé XVII, Theorem 5.4.3, p. 368.","role":"Compact-support Kunneth for the ordered external tensor product.","exposure":"Prior supplied-LaTeX check preserved."}]}''')
REPORT_DRAFT = json.loads(r'''"# S3/S4/S5 occurrence-to-result concordance and placement handoff\n\n## Status and scope\n\nThis packet compares the accepted Chapter 4 sections on integral string operators, inverse-isogeny denominators and the affine trace remainder with their exact source occurrences. It is a source/statement comparison after the independently frozen proofs and the scoped root review. It is not a new independent reproof, a master promotion, a typesetting acceptance or human verification.\n\n**Attribution:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. TOME_II_B; same-model work; no human verification. Every proposed placement remains subject to root review.\n\nThe two short canonical statements CAN17 and CAN53 have complete mathematical destinations. The larger C.4b package has a clause-level destination only. The standalone inverse-denominator proposition has a complete destination. Every duplicate/version is retained as a separate occurrence in the machine-readable files; equality of statements does not erase their source locators, inherited checks or version roles.\n\nThe full current INVENTORY is indexed independently of the earlier Chapter 4 pools. Exact source aliases, isolated statement fields and formal labels are searched there. The complete census records hashes and dispositions; it is not a claim that every statement or proof in the entire inventory was read. The selected records contain the actual bounded witnesses and review decisions. Any candidate discovered only by a broad search remains a candidate until its statement is read.\n\nNo shared master, bibliography, production section, wrapper or build was changed by this packet.\n\n## Main destinations\n\n| Source statement | Printed destination | Exact extent |\n|---|---|---|\n| CAN17, B-LA:universal-ring; SOURCE001-ca99a9b75c2e9a64 | thm:ch04-integral-lefschetz-algebra | Complete integral product-of-matrix-rings statement for unit raising and unit lowering, including the degree of every matrix unit and the case n=0. |\n| Eight formal occurrences of prop-bl-universal | thm:ch04-integral-lefschetz-algebra and cor:ch04-string-multiplicities | The matrix-algebra and grading assertions are exact. The final assertion for every graded Lefschetz space additionally needs the primitive/string decomposition; the current corollary assumes that decomposition. |\n| Standalone prop:bpa-exponent in the inherited Picard–Albanese section | prop:ch04-isogeny-inverse-denominator | Complete equivalence between actual Hom integrality and annihilation of the full kernel group scheme, exact least denominator and equality of prime supports. |\n| IDX-00531, E:DOSSIER_MOTIFS:C-SA06-265, isolated modern statement | prop:ch04-isogeny-inverse-denominator; ex:ch04-denominator-distinction | Complete isolated exponent statement. The historical claim using the number/order of kernel elements is preserved as a different, false formulation; an enclosing unavailable tail is not admitted. |\n| CAN04 / IDX-05802, E:RESEARCH_SA06:C.4b | prop:ch04-isogeny-inverse-denominator; ex:ch04-denominator-distinction | Actual-Hom inverse integrality, full kernel-scheme exponent and prime support only. Mixed curve maps, normalized inverse divisors and integral Tate-lattice index claims remain outside this destination. |\n| CAN05, B-PA:denominator-examples | ex:ch04-denominator-distinction | Multiplication maps and diagonal products are exact. The printed mu_p calculation does not itself construct an ordinary elliptic Frobenius isogeny. |\n| CAN53, WB-0001.009; SOURCE001-4428ee89b7f39287; eight formal prop-bl-actual-kernel occurrences | prop:ch04-gysin-trace-remainder | Complete identity with the actual twisted Gysin kernel, the precise dual-coefficient restriction range, geometric Frobenius and the possibly empty hypersurface. |\n| B-LA:actual-kernel idea and its conic example | prop:ch04-gysin-trace-remainder; ex:ch04-affine-nonzero-kernel; rem:ch04-empty-affine-hypersurface | Mathematical identity, nonzero kernel contribution and empty-boundary discussion are covered. The separate root-owned weights crosslink is not newly source-verified here. |\n\n## S3: integral operators and the surrounding universal-property claims\n\nThe printed theorem fixes one free integral string of each length. Its lowering operator has coefficient one. This precise normalization is indispensable: it is not an integral assertion about the weighted lowering in a classical sl2 representation.\n\nTwo genuinely different constructive proofs are retained. The bottom-vector proof uses P=1-L Lambda, the threshold tests Q_t=P Lambda^t L^t P and their differences R_t. It then obtains every matrix unit as L^b R_m Lambda^a. The longest-string proof starts with L^n Lambda^n, obtains the longest block, removes its block identity and proceeds by induction. The top-and-bottom formula R_m=Lambda^m(1-Lambda L)L^mP is also printed and verified independently on basis vectors. An occurrence carrying one of these routes is not silently replaced by the other.\n\nThe multiplicity corollary starts from an explicit decomposition into multiplicity spaces tensored with the strings. Its image is the product over nonzero multiplicities. It does not assert that absent strings acquire a nonzero block, and it does not prove a general hard-Lefschetz primitive-decomposition theorem.\n\nThis matters for the last sentence of the inherited formal universal-ring proposition and for the broader statements in HODGE_SIGN:SL-08 and the CL-SA07 sequence. A general graded module satisfying hard Lefschetz is not literally the input stipulated in the current multiplicity corollary. A separate verified decomposition statement, or a preceding proof establishing that decomposition in the applicable coefficient category, must be cited before the entire general-representation clause can be placed. The arbitrary-commutative-base-ring universal property and its uniqueness with prescribed degree projectors are broader still. This packet does not infer that the field-valued multiplicity corollary proves them.\n\nThe corrected matrix-index range is 0 through n-i on a string beginning in degree i. The inherited range 0 through 2n-i is not retained as true. The product algebra has free rank equal to the sum of (n-i+1)^2, so the rank conclusion in the corrected opening part of SL-08 follows directly. The whole SL-08 witness cannot be closed: besides this ring statement it contains the arbitrary-base-ring universal property, ungraded conjugation and an exterior-lattice discussion, and the available master text ends in an incomplete sentence.\n\nThe weighted-lowering counterexample is also kept distinct. On the length-three string at n=2, both nonzero lowering coefficients are divisible by 2. Modulo 2, the weighted lowering is zero and the remaining image on that block is generated by a single raising map. It cannot be the full matrix algebra. This exact obstruction does not replace the separately recorded rank-four symplectic exterior-lattice example, its omega-squared factorial, or the general repeated-lowering factor (m!)^2. Nor does it prove every rational sl2/Casimir generation statement bundled with a normalization comparison.\n\nThe following surrounding branches therefore remain independently placeable: reconstruction of degree projectors from two-sided inverse hypotheses and both cutoffs; primitive-projector reconstruction in a general subalgebra; ungraded conjugation by 1+tL; dual/opposite algebras with reversed grading; the general top-block test; the top-power-without-full-HL counterexample; dependence on the chosen Lefschetz operator; tensor-automorphism/Tate-character distinctions; and relative Chow degree shifts. An explicit-string calculation is not an admission of all those branches.\n\n## S4: the integral Hom lattice, the full kernel scheme and the surrounding geometry\n\nThe denominator proposition works over an arbitrary field. Its finite kernel is a group scheme, and all statements about its annihilator concern that full scheme. The integral object is Hom_k(A,B), embedded in its rationalization by torsion-freeness. The proof descends multiplication through the faithfully flat quotient B/K and proves the two inverse identities as actual homomorphisms. It then compares the primes in the exponent with the primes in the rank of the kernel.\n\nAccordingly, the exact modern statement isolated in C-SA06-265 is fully accounted for. The original wording suggesting that the least denominator is the number/order of kernel elements is not merely a different label for the modern result. The printed examples refute it: multiplication by a on a positive-dimensional abelian variety has denominator a and degree a^(2g), and ([2],[2]) has denominator 2 and degree 16. The mu_p calculation shows why the geometric point group is insufficient in characteristic p.\n\nThe neighboring C-SA06-264 statement has two layers. The actual-Hom claim that an isogeny inverse is integral precisely when the isogeny is an isomorphism follows from the proposition with d=1. The representation of that inverse by a normalized Poincare divisor is a separate Picard/Hom identification. S4 does not prove that geometric identification.\n\nSimilarly, C-SA06-266 and B-PA:integral-tate-isogeny contain more than prime support. The exact index of the integral Tate-lattice map and its invertibility criterion require a Tate-module statement. The group-scheme prime-support argument is an input to that discussion; it is not a substitute for the lattice assertion. Preserve the restriction on the characteristic prime and any torsion-free-target qualification present in the original statement.\n\nThe larger C.4b occurrence combines mixed curve correspondences, their genuine map between abelian varieties, rational inverses, normalized inverse divisors, the kernel-exponent formula and a free l-adic lattice index. Only the denominator/Hom clauses have destinations in S4. Do not mark the entire master row proved by this section.\n\nIIB-C14 additionally calls for a mixed-ample degree-one Lefschetz argument through a complete-intersection curve, both rational realization inverses and an ordinary elliptic Frobenius example. The exact denominator and the first two arithmetic examples are printed. A bare calculation for mu_p is not an assertion that a particular ordinary elliptic Frobenius has that kernel. This remains a separate context/example obligation unless root supplies a checked source or proof elsewhere.\n\nThe inherited general-isogeny proposition occurs in a Picard–Albanese source file as prop:bpa-exponent. Its extraction is retained separately from the short canonical package and from each original master row. The occurrence is not collapsed into C.4b merely because their denominator clauses agree.\n\n## S5: the trace identity and its exact boundary\n\nThe printed affine trace proposition is an exact destination for the short WB-0001.009 statement and all eight formal versions. Its hypothesis is restriction for the dual coefficient system: isomorphism below D-1 and injectivity in degree D-1, where D=kd. Duality produces the Gysin map from H_c^(D-1)(Y,G|Y)(-1) to H_c^(D+1)(X,G). The Tate twist and the boundary degree both belong to the statement.\n\nGeometric Frobenius acts on Q_l(-1) by r. Consequently the twisted point sum is r^n N_n, and the trace identity has the sign (-1)^(D-1). The source is not an unspecified virtual representation: it is the actual kernel of the displayed Gysin map together with the actual middle tensor cohomology. Additivity of trace in the boundary short exact sequence does not require semisimplicity. The section does not claim a new semisimplicity theorem or derive hard Lefschetz from the point count.\n\nThe conic example has a genuinely nonzero kernel term. For U=A^1, k=2 and Y identified with G_m, the tensor term vanishes and the remainder is q, supplied by Q_l(-1). It must not be discarded when transferring the theorem into a library description. The empty-hypersurface remark is also substantive: the restriction hypothesis then forces the relevant ordinary cohomology to vanish; it is not vacuous.\n\nNo general primitive-incidence statement, critical equivalence, projective Gysin formula or global positivity assertion is admitted merely because it also mentions a Gysin kernel. Those remain outside S5's affine hypothesis and precise degree range.\n\n## Printed auxiliaries and master obligations\n\nThe packet extracts every labelled result from the three current files and searches the complete current INVENTORY for its exact label. A label absent from the master is an explicit cataloguing obligation, even when its mathematics is already contained in a larger statement.\n\n| Printed label | Content | Placement obligation |\n|---|---|---|\n| thm:ch04-integral-lefschetz-algebra | Integral matrix blocks, graded matrix units and n=0 | Main S3 destination; both constructive proofs must remain attached. |\n| cor:ch04-string-multiplicities | Product over precisely the nonzero multiplicity spaces | Record as an auxiliary, with the supplied-decomposition hypothesis intact. |\n| ex:ch04-weighted-lowering-integral | Weighted lowering fails to generate the full integral algebra at n=2 | Separate adverse result; do not identify it with every exterior-lattice or rational sl2 comparison. |\n| prop:ch04-isogeny-inverse-denominator | Full group-scheme exponent and prime support | Give the exact standalone statement a destination without closing its broader geometric packages. |\n| ex:ch04-denominator-distinction | Multiplication, diagonal products and mu_p versus points | Preserve all three examples. A missing label-specific check event is a metadata gap, not a reason to suppress the example. |\n| prop:ch04-gysin-trace-remainder | Actual twisted Gysin kernel and signed trace identity | Main S5 destination, with exact dual-coefficient restriction range. |\n| ex:ch04-affine-nonzero-kernel | Conic example with nonzero kernel trace | Separate auxiliary and adverse test against dropping the kernel. |\n| rem:ch04-empty-affine-hypersurface | Empty Y with nonvacuous restriction hypotheses | Preserve the boundary case explicitly. |\n\nThe two integral projection formulas and the longest-block proof are additionally indexed as proof/method obligations. They need not be invented as new theorem environments, but a concordance must not lose them by referring only to the theorem's conclusion.\n\n## Idea context, incoming transfers and duplicate preservation\n\nThe idea records are not just labels. Their idea and example texts, cotes/scans, section fields, source-file locators and inherited hashes are preserved. IIB-C14 has three separate old master occurrences, including the reviewed-ledger copy; it also has three incoming transfer decisions. Those repetitions remain distinct. IIB-C23 has its old master occurrence, the incoming transfer decision and the separate source metadata versions. B-LA:actual-kernel retains the conic example and the root-owned weights crosslink.\n\nThe adjacent IIB-C24, IIB-C25 and IIB-C27 ideas are retained as outside the three accepted sections. They concern, respectively, all hard-Lefschetz maps rather than the top map alone; restriction/Gysin string endpoints and the critical mixed square; and global projector induction with its algebraicity gates. None is automatically discharged by S3 or S5.\n\nCanonical source occurrences, formal TeX witnesses, SOURCE001 joins, master rows and incoming transfer rows are different occurrence types. The packet preserves each separately. It does not replace their original status/check fields with a single synthesized status. Inherited check events remain inherited; the present comparison is a new bounded review event, not an earlier proof date.\n\nThe current complete-inventory pass specifically addresses the coverage failure that had omitted three S7 duplicates from the earlier scoped pools. The separate S7 supplement12 remains unchanged. Its omitted rows are also used as a coverage control: they must be present in the complete inventory census even though they are not S3/S4/S5 destinations.\n\n## Result-library links and source credit\n\nNo result-library number is inferred from a similar title or a nearby mathematical statement. The exact canonical aliases and the pertinent original E: aliases are checked against source/index/LIBRARY.tsv and the current LIBRARY_LINKS.tsv. Where there is no exact registered entry, root must resolve or create the correct result-library association before inserting a result-link macro. The absence of such a number does not create a new bibliographic source key.\n\nFor S3, the self-contained matrix-unit calculation needs its own result attribution and preserved manuscript/normalization context; it is not licensed to absorb all claims associated with a universal Lefschetz algebra. For S4, library descriptions must identify the actual Hom lattice and full finite group scheme. For S5, a description must include the actual kernel and distinguish the theorem from any broader weights or monodromy result.\n\nThe six production citation keys are already present in the scoped source review: MilneAV2022, CH04-FGA212, CH04-SGA4XIV, CH04-SGA4XVIII, SGA4HalfCycles and CH04-SGA4XVII. Their exact production locators and prior bounded reading records are reproduced in SOURCE_CREDIT.json. This packet does not claim to have reopened those primaries, and it does not add a new verified bibliography key. Mumford's inherited 1970 p.169 citation was not opened in the relevant review and is not used to support a fresh claim here.\n\nThe prior local SGA4half transcription has a duality-orientation inconsistency. The verified positive orientation in SGA4 XVIII supplies the production convention. No printed-primary scan was checked for that transcription issue, so it remains a local-source discrepancy, not an author correction.\n\nA later root message also corrected the S7 blow-up source locator from SGA5 VII 7.1/7.2 to 8.1, 8.3 and 8.5(b), leaving 7.2 for weak Lefschetz. That message does not alter any S3/S4/S5 destination. This comparison does not claim an independent opening of the newly read SGA5 range; root owns the later citation correction and receipt.\n\n## Bounded review and handoff\n\nThe worker read all three current production files and the scoped S3/S4/S5 root comparison, clean-source verification record, freeze receipt and first-section registration receipt. The relevant standalone target statements and selected canonical/formal/source-unit witnesses were read. New inherited-source exposure includes the exact Picard–Albanese denominator proposition and the immediately preceding bounded source context, the available SL-08 statement/proof text and the selected current-master witnesses identified in the exposure ledger. It does not extend to unread source tails, unavailable original dossiers, unverified weights papers or the entirety of the surrounding manuscript.\n\nThe earlier exact computation checks are preserved with their source/result hashes and adverse controls as recorded in the root-reviewed receipt. This worker did not rerun or expand them for this placement task. The new program performs only occurrence extraction, exact joins, hashing, coverage checks and artifact assembly. Its adverse controls reject a changed statement hash, retain partial clauses as partial, preserve all eight formal copies in each main family and recover the known S7 rows from the complete inventory.\n\nThe freeze receipt binds every generated file, the generator and every input snapshot used. It also distinguishes a full statement destination from an exact isolated clause, a conditional context, a specialization, a partial package and an outside branch. Root can use those distinctions to perform actual placement without losing older occurrences or broadening accepted scope.\n\nNo mathematical defect in the accepted S3/S4/S5 production was identified by this comparison. The outstanding work is exact placement and context/link resolution, with any general primitive-decomposition reference and the broader S4 geometric/Tate assertions kept explicit.\n"''')
REPORT = json.loads(r'''"# S3/S4/S5 occurrence-to-result concordance and placement handoff\n\n## Status and scope\n\nThis packet compares the accepted Chapter 4 sections on integral string operators, inverse-isogeny denominators and the affine trace remainder with their exact source occurrences. It is a source/statement comparison after the independently frozen proofs and the scoped root review. It is not a new independent reproof, a master promotion, a typesetting acceptance or human verification.\n\n**Attribution:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. TOME_II_B; same-model work; no human verification. Every proposed placement remains subject to root review.\n\nThe two short canonical statements CAN17 and CAN53 have complete mathematical destinations. The larger C.4b package has a clause-level destination only. The standalone inverse-denominator proposition has a complete destination. Every duplicate/version is retained as a separate occurrence in the machine-readable files; equality of statements does not erase their source locators, inherited checks or version roles.\n\nThe full current INVENTORY is indexed independently of the earlier Chapter 4 pools. Exact source aliases, isolated statement fields and formal labels are searched there. The complete census records hashes and dispositions; it is not a claim that every statement or proof in the entire inventory was read. The selected records contain the actual bounded witnesses and review decisions. Any candidate discovered only by a broad search remains a candidate until its statement is read.\n\nNo shared master, bibliography, production section, wrapper or build was changed by this packet.\n\n## Main destinations\n\n| Source statement | Printed destination | Exact extent |\n|---|---|---|\n| CAN17, B-LA:universal-ring; SOURCE001-ca99a9b75c2e9a64 | thm:ch04-integral-lefschetz-algebra | Complete integral product-of-matrix-rings statement for unit raising and unit lowering, including the degree of every matrix unit and the case n=0. |\n| Eight formal occurrences of prop-bl-universal | thm:ch04-integral-lefschetz-algebra and cor:ch04-string-multiplicities | The matrix-algebra and grading assertions are exact. The final assertion for every graded Lefschetz space additionally needs the primitive/string decomposition; the current corollary assumes that decomposition. |\n| Standalone prop:bpa-exponent in the inherited Picard–Albanese section | prop:ch04-isogeny-inverse-denominator | Complete equivalence between actual Hom integrality and annihilation of the full kernel group scheme, exact least denominator and equality of prime supports. |\n| IDX-00531, E:DOSSIER_MOTIFS:C-SA06-265, isolated modern statement | prop:ch04-isogeny-inverse-denominator; ex:ch04-denominator-distinction | Complete isolated exponent statement. The historical claim using the number/order of kernel elements is preserved as a different, false formulation; an enclosing unavailable tail is not admitted. |\n| CAN04 / IDX-05802, E:RESEARCH_SA06:C.4b | prop:ch04-isogeny-inverse-denominator; ex:ch04-denominator-distinction | Actual-Hom inverse integrality, full kernel-scheme exponent and prime support only. Mixed curve maps, normalized inverse divisors and integral Tate-lattice index claims remain outside this destination. |\n| CAN05, B-PA:denominator-examples | ex:ch04-denominator-distinction | Multiplication maps and diagonal products are exact. The printed mu_p calculation does not itself construct an ordinary elliptic Frobenius isogeny. |\n| CAN53, WB-0001.009; SOURCE001-4428ee89b7f39287; eight formal prop-bl-actual-kernel occurrences | prop:ch04-gysin-trace-remainder | Complete identity with the actual twisted Gysin kernel, the precise dual-coefficient restriction range, geometric Frobenius and the possibly empty hypersurface. |\n| B-LA:actual-kernel idea and its conic example | prop:ch04-gysin-trace-remainder; ex:ch04-affine-nonzero-kernel; rem:ch04-empty-affine-hypersurface | Mathematical identity, nonzero kernel contribution and empty-boundary discussion are covered. The separate root-owned weights crosslink is not newly source-verified here. |\n\n## S3: integral operators and the surrounding universal-property claims\n\nThe printed theorem fixes one free integral string of each length. Its lowering operator has coefficient one. This precise normalization is indispensable: it is not an integral assertion about the weighted lowering in a classical sl2 representation.\n\nTwo genuinely different constructive proofs are retained. The bottom-vector proof uses P=1-L Lambda, the threshold tests Q_t=P Lambda^t L^t P and their differences R_t. It then obtains every matrix unit as L^b R_m Lambda^a. The longest-string proof starts with L^n Lambda^n, obtains the longest block, removes its block identity and proceeds by induction. The top-and-bottom formula R_m=Lambda^m(1-Lambda L)L^mP is also printed and verified independently on basis vectors. An occurrence carrying one of these routes is not silently replaced by the other.\n\nThe multiplicity corollary starts from an explicit decomposition into multiplicity spaces tensored with the strings. Its image is the product over nonzero multiplicities. It does not assert that absent strings acquire a nonzero block, and it does not prove a general hard-Lefschetz primitive-decomposition theorem.\n\nThis matters for the last sentence of the inherited formal universal-ring proposition and for the broader statements in HODGE_SIGN:SL-08 and the CL-SA07 sequence. A general graded module satisfying hard Lefschetz is not literally the input stipulated in the current multiplicity corollary. A separate verified decomposition statement, or a preceding proof establishing that decomposition in the applicable coefficient category, must be cited before the entire general-representation clause can be placed. The arbitrary-commutative-base-ring universal property and its uniqueness with prescribed degree projectors are broader still. This packet does not infer that the field-valued multiplicity corollary proves them.\n\nThe corrected matrix-index range is 0 through n-i on a string beginning in degree i. The inherited range 0 through 2n-i is not retained as true. The product algebra has free rank equal to the sum of (n-i+1)^2, so the rank conclusion in the corrected opening part of SL-08 follows directly. The whole SL-08 witness cannot be closed: besides this ring statement it contains the arbitrary-base-ring universal property, ungraded conjugation and an exterior-lattice discussion, and the available master text ends in an incomplete sentence.\n\nThe weighted-lowering counterexample is also kept distinct. On the length-three string at n=2, both nonzero lowering coefficients are divisible by 2. Modulo 2, the weighted lowering is zero and the remaining image on that block is generated by a single raising map. It cannot be the full matrix algebra. This exact obstruction does not replace the separately recorded rank-four symplectic exterior-lattice example, its omega-squared factorial, or the general repeated-lowering factor (m!)^2. Nor does it prove every rational sl2/Casimir generation statement bundled with a normalization comparison.\n\nThe following surrounding branches therefore remain independently placeable: reconstruction of degree projectors from two-sided inverse hypotheses and both cutoffs; primitive-projector reconstruction in a general subalgebra; ungraded conjugation by 1+tL; dual/opposite algebras with reversed grading; the general top-block test; the top-power-without-full-HL counterexample; dependence on the chosen Lefschetz operator; tensor-automorphism/Tate-character distinctions; and relative Chow degree shifts. An explicit-string calculation is not an admission of all those branches.\n\n## S4: the integral Hom lattice, the full kernel scheme and the surrounding geometry\n\nThe denominator proposition works over an arbitrary field. Its finite kernel is a group scheme, and all statements about its annihilator concern that full scheme. The integral object is Hom_k(A,B), embedded in its rationalization by torsion-freeness. The proof descends multiplication through the faithfully flat quotient B/K and proves the two inverse identities as actual homomorphisms. It then compares the primes in the exponent with the primes in the rank of the kernel.\n\nAccordingly, the exact modern statement isolated in C-SA06-265 is fully accounted for. The original wording suggesting that the least denominator is the number/order of kernel elements is not merely a different label for the modern result. The printed examples refute it: multiplication by a on a positive-dimensional abelian variety has denominator a and degree a^(2g), and ([2],[2]) has denominator 2 and degree 16. The mu_p calculation shows why the geometric point group is insufficient in characteristic p.\n\nThe neighboring C-SA06-264 statement has two layers. The actual-Hom claim that an isogeny inverse is integral precisely when the isogeny is an isomorphism follows from the proposition with d=1. The representation of that inverse by a normalized Poincare divisor is a separate Picard/Hom identification. S4 does not prove that geometric identification.\n\nSimilarly, C-SA06-266 and B-PA:integral-tate-isogeny contain more than prime support. The exact index of the integral Tate-lattice map and its invertibility criterion require a Tate-module statement. The group-scheme prime-support argument is an input to that discussion; it is not a substitute for the lattice assertion. Preserve the restriction on the characteristic prime and any torsion-free-target qualification present in the original statement.\n\nThe larger C.4b occurrence combines mixed curve correspondences, their genuine map between abelian varieties, rational inverses, normalized inverse divisors, the kernel-exponent formula and a free l-adic lattice index. Only the denominator/Hom clauses have destinations in S4. Do not mark the entire master row proved by this section.\n\nIIB-C14 additionally calls for a mixed-ample degree-one Lefschetz argument through a complete-intersection curve, both rational realization inverses and an ordinary elliptic Frobenius example. The exact denominator and the first two arithmetic examples are printed. A bare calculation for mu_p is not an assertion that a particular ordinary elliptic Frobenius has that kernel. This remains a separate context/example obligation unless root supplies a checked source or proof elsewhere.\n\nThe inherited general-isogeny proposition occurs in a Picard–Albanese source file as prop:bpa-exponent. Its extraction is retained separately from the short canonical package and from each original master row. The occurrence is not collapsed into C.4b merely because their denominator clauses agree.\n\n## S5: the trace identity and its exact boundary\n\nThe printed affine trace proposition is an exact destination for the short WB-0001.009 statement and all eight formal versions. Its hypothesis is restriction for the dual coefficient system: isomorphism below D-1 and injectivity in degree D-1, where D=kd. Duality produces the Gysin map from H_c^(D-1)(Y,G|Y)(-1) to H_c^(D+1)(X,G). The Tate twist and the boundary degree both belong to the statement.\n\nGeometric Frobenius acts on Q_l(-1) by r. Consequently the twisted point sum is r^n N_n, and the trace identity has the sign (-1)^(D-1). The source is not an unspecified virtual representation: it is the actual kernel of the displayed Gysin map together with the actual middle tensor cohomology. Additivity of trace in the boundary short exact sequence does not require semisimplicity. The section does not claim a new semisimplicity theorem or derive hard Lefschetz from the point count.\n\nThe conic example has a genuinely nonzero kernel term. For U=A^1, k=2 and Y identified with G_m, the tensor term vanishes and the remainder is q, supplied by Q_l(-1). It must not be discarded when transferring the theorem into a library description. The empty-hypersurface remark is also substantive: the restriction hypothesis then forces the relevant ordinary cohomology to vanish; it is not vacuous.\n\nNo general primitive-incidence statement, critical equivalence, projective Gysin formula or global positivity assertion is admitted merely because it also mentions a Gysin kernel. Those remain outside S5's affine hypothesis and precise degree range.\n\n## Printed auxiliaries and master obligations\n\nThe packet extracts every labelled result from the three current files and searches the complete current INVENTORY for its exact label. A label absent from the master is an explicit cataloguing obligation, even when its mathematics is already contained in a larger statement.\n\n| Printed label | Content | Placement obligation |\n|---|---|---|\n| thm:ch04-integral-lefschetz-algebra | Integral matrix blocks, graded matrix units and n=0 | Main S3 destination; both constructive proofs must remain attached. |\n| cor:ch04-string-multiplicities | Product over precisely the nonzero multiplicity spaces | Record as an auxiliary, with the supplied-decomposition hypothesis intact. |\n| ex:ch04-weighted-lowering-integral | Weighted lowering fails to generate the full integral algebra at n=2 | Separate adverse result; do not identify it with every exterior-lattice or rational sl2 comparison. |\n| prop:ch04-isogeny-inverse-denominator | Full group-scheme exponent and prime support | Give the exact standalone statement a destination without closing its broader geometric packages. |\n| ex:ch04-denominator-distinction | Multiplication, diagonal products and mu_p versus points | Preserve all three examples. A missing label-specific check event is a metadata gap, not a reason to suppress the example. |\n| prop:ch04-gysin-trace-remainder | Actual twisted Gysin kernel and signed trace identity | Main S5 destination, with exact dual-coefficient restriction range. |\n| ex:ch04-affine-nonzero-kernel | Conic example with nonzero kernel trace | Separate auxiliary and adverse test against dropping the kernel. |\n| rem:ch04-empty-affine-hypersurface | Empty Y with nonvacuous restriction hypotheses | Preserve the boundary case explicitly. |\n\nThe two integral projection formulas and the longest-block proof are additionally indexed as proof/method obligations. They need not be invented as new theorem environments, but a concordance must not lose them by referring only to the theorem's conclusion.\n\n## Idea context, incoming transfers and duplicate preservation\n\nThe idea records are not just labels. Their idea and example texts, cotes/scans, section fields, source-file locators and inherited hashes are preserved. IIB-C14 has three separate old master occurrences, including the reviewed-ledger copy; it also has three incoming transfer decisions. Those repetitions remain distinct. IIB-C23 has its old master occurrence, the incoming transfer decision and the separate source metadata versions. B-LA:actual-kernel retains the conic example and the root-owned weights crosslink.\n\nThe adjacent IIB-C24, IIB-C25 and IIB-C27 ideas are retained as outside the three accepted sections. They concern, respectively, all hard-Lefschetz maps rather than the top map alone; restriction/Gysin string endpoints and the critical mixed square; and global projector induction with its algebraicity gates. None is automatically discharged by S3 or S5.\n\nCanonical source occurrences, formal TeX witnesses, SOURCE001 joins, master rows and incoming transfer rows are different occurrence types. The packet preserves each separately. It does not replace their original status/check fields with a single synthesized status. Inherited check events remain inherited; the present comparison is a new bounded review event, not an earlier proof date.\n\nThe current complete-inventory pass specifically addresses the coverage failure that had omitted three S7 duplicates from the earlier scoped pools. The separate S7 supplement12 remains unchanged. Its omitted rows are also used as a coverage control: they must be present in the complete inventory census even though they are not S3/S4/S5 destinations.\n\n## Result-library links and source credit\n\nNo result-library number is inferred from a similar title or a nearby mathematical statement. The exact canonical aliases and the pertinent original E: aliases are checked against source/index/LIBRARY.tsv and the current LIBRARY_LINKS.tsv. Where there is no exact registered entry, root must resolve or create the correct result-library association before inserting a result-link macro. The absence of such a number does not create a new bibliographic source key.\n\nFor S3, the self-contained matrix-unit calculation needs its own result attribution and preserved manuscript/normalization context; it is not licensed to absorb all claims associated with a universal Lefschetz algebra. For S4, library descriptions must identify the actual Hom lattice and full finite group scheme. For S5, a description must include the actual kernel and distinguish the theorem from any broader weights or monodromy result.\n\nThe six production citation keys are already present in the scoped source review: MilneAV2022, CH04-FGA212, CH04-SGA4XIV, CH04-SGA4XVIII, SGA4HalfCycles and CH04-SGA4XVII. Their exact production locators and prior bounded reading records are reproduced in SOURCE_CREDIT.json. The mathematical locators continue to rely on the prior bounded source review. After the initial placement draft, the title and date of the registered Milne work were freshly checked on its exact official URL; that metadata opening and the incidental returned text are disclosed below. No new mathematical source gate or bibliography key is claimed from it. Mumford's inherited 1970 p.169 citation was not opened in the relevant review and is not used to support a fresh claim here.\n\nThe prior local SGA4half transcription has a duality-orientation inconsistency. The verified positive orientation in SGA4 XVIII supplies the production convention. No printed-primary scan was checked for that transcription issue, so it remains a local-source discrepancy, not an author correction.\n\nA later root message also corrected the S7 blow-up source locator from SGA5 VII 7.1/7.2 to 8.1, 8.3 and 8.5(b), leaving 7.2 for weak Lefschetz. That message does not alter any S3/S4/S5 destination. This comparison does not claim an independent opening of the newly read SGA5 range; root owns the later citation correction and receipt.\n\n## Bounded review and handoff\n\nThe worker read all three current production files and the scoped S3/S4/S5 root comparison, clean-source verification record, freeze receipt and first-section registration receipt. The relevant standalone target statements and selected canonical/formal/source-unit witnesses were read. New inherited-source exposure includes the exact Picard–Albanese denominator proposition and the immediately preceding bounded source context, the available SL-08 statement/proof text and the selected current-master witnesses identified in the exposure ledger. It does not extend to unread source tails, unavailable original dossiers, unverified weights papers or the entirety of the surrounding manuscript.\n\nThe earlier exact computation checks are preserved with their source/result hashes and adverse controls as recorded in the root-reviewed receipt. This worker did not rerun or expand them for this placement task. The new program performs only occurrence extraction, exact joins, hashing, coverage checks and artifact assembly. Its adverse controls reject a changed statement hash, retain partial clauses as partial, preserve all eight formal copies in each main family and recover the known S7 rows from the complete inventory.\n\nThe freeze receipt binds every generated file, the generator and every input snapshot used. It also distinguishes a full statement destination from an exact isolated clause, a conditional context, a specialization, a partial package and an outside branch. Root can use those distinctions to perform actual placement without losing older occurrences or broadening accepted scope.\n\nNo mathematical defect in the accepted S3/S4/S5 production was identified by this comparison. The outstanding work is exact placement and context/link resolution, with any general primitive-decomposition reference and the broader S4 geometric/Tate assertions kept explicit.\n\n\n## Postdraft metadata opening\n\nAfter the session-memory draft frozen at 2026-12-06 03:25:27 UTC (SHA256 25958f2af2ae07d58c6396574dd441a7ec12072591a20a306114f5f54bd41b40), root requested the exact identity of MilneAV2022. The official URL https://www.jmilne.org/math/xnotes/AVs.pdf was opened at line 0. The returned title page identifies J. S. Milne, Abelian Varieties, January 2, 2022, as the revised original TeX of Chapter V of Arithmetic geometry (Storrs, Conn., 1984), Springer, 1986, pp. 103–150; its numbering is unchanged. This is a different work/version from the 2008 CourseNotes/AV.pdf.\n\nThe tool returned lines 0–150 despite the short title request. Thus this worker also received the initial conventions, Rigidity Theorem 2.1 and proof, Corollaries 2.2, 2.4 and 2.5 and their proof text, Remark 2.3, the rational-map Theorem 3.1 with its proof pointer, and Lemma 3.2 with the opening of its proof. The isogeny/Tate sections were not newly opened in that request. The earlier placement draft is preserved unchanged; this addition corrects the final ledger's temporal scope rather than retroactively changing the earlier exposure record.\n"''')
MEMORY_RECEIPT = json.loads(r'''{"utc":"2026-12-06 03:25:27 UTC","sha256":"25958f2af2ae07d58c6396574dd441a7ec12072591a20a306114f5f54bd41b40","utf8_bytes":20103,"status":"session-memory prose draft only; not filesystem persistence or completed extraction packet"}''')
POST_DRAFT_METADATA = json.loads(r'''{"recorded_utc":"2026-12-06 03:38:50 UTC","url":"https://www.jmilne.org/math/xnotes/AVs.pdf","work":"J. S. Milne, Abelian Varieties, January 2, 2022","request":"Root requested exact identity/URL of the already registered MilneAV2022 work.","web_reference":"turn868597609view0","requested_range":"open at line 0, short response","returned_range":"lines 0–150; title/contents/conventions and opening sections through the beginning of Lemma 3.2's proof","metadata_verified":"Title, author, date; revised original TeX of Chapter V, Arithmetic geometry (Storrs, Conn., 1984), Springer, 1986, pp.103–150; title page says numbering is unchanged.","incidental_exposure":"Rigidity Theorem 2.1 and proof; Corollaries 2.2, 2.4 and 2.5 and their proof text; Remark 2.3; rational-map Theorem 3.1 with proof pointer; Lemma 3.2 and opening of its proof.","not_claimed":"No new opening of the isogeny/Tate sections and no new verification of their mathematical locators in this metadata request; no download or local PDF hash.","draft_relation":"After the immutable session-memory placement prose frozen at 03:25:27 UTC; that earlier draft remains unchanged."}''')

if __name__=="__main__":
    main()
