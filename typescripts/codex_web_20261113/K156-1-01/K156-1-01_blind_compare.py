"""Replay the comparison of the independent readings with the first-pass and current pages."""
import argparse, csv, difflib, json, re
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parent
PREFIX="K156-1-01"
SIGN=dict(zip("varnothing emptyset phi Phi partial widetilde tilde in notin ne neq subset supset subseteq supseteq cap cup setminus times leq geq exists forall longmapsto mapsto longrightarrow rightarrow Rightarrow Longrightarrow Leftrightarrow Longleftrightarrow circ infty bigcup bigcap varepsilon epsilon ldots cdots mid".split(),"∅ ∅ φ Φ ∂ ~ ~ ∈ ∉ ≠ ≠ ⊂ ⊃ ⊆ ⊇ ∩ ∪ ∖ × ≤ ≥ ∃ ∀ ↦ ↦ → → ⇒ ⇒ ⇔ ⇔ ° ∞ ⋃ ⋂ ε ϵ … ⋯ |".split()))
GROUP=set("deleted inserted uline uuline margin text mathrm textsuperscript textcircled operatorname underline mathcal mathfrak mathscr mspage scanpage cotefile overset unsure illegible".split())
def flatten(s):
    out=[]
    i=0
    while i<len(s):
        if s[i]!="\\":
            out.append(s[i]);i+=1;continue
        command=re.match(r"\\(?:[A-Za-z]+|.)",s[i:])
        if not command:out.append("\\");i+=1;continue
        cmd=command[0][1:];i+=len(cmd)+1
        if cmd in GROUP and s[i:i+1]=="{":
            start=i+1;level=1;i+=1
            while i<len(s) and level:
                if s[i] in "{}" and s[i-1]!="\\":level+=1 if s[i]=="{" else -1
                i+=1
            arg=s[start:i-1]
            if cmd=="unsure":arg=arg.split("|")[0]
            if cmd=="illegible":arg="⟦"+arg+"⟧"
            if cmd=="textsuperscript":arg="^"+arg
            out.append(flatten(arg));continue
        if cmd in ["left","right","quad","qquad"," ",",",";",":","!","\\"]:continue
        out.append(SIGN.get(cmd,{"{":"⦃","}":"⦄"}.get(cmd,"\\"+cmd)))
    return "".join(out)
def norm(s):
    s=re.sub(r'%[^\n]*','',s);s=re.sub(r'\\(?:begin|end)\{[^{}]+\}',' ',s)
    for k in [r"\[",r"\]",r"\(",r"\)"]:s=s.replace(k," ")
    s=flatten(s).replace("''","”").replace("\x60\x60","“").replace("’","'")
    s=s.replace(r"\overline","¯").replace(r"\mathbin","").replace(r"\textstyle","")
    return re.sub(r"[\s{}&$]","",s).replace("⦃","{").replace("⦄","}")
def near(b,p):
    if b in p:return b
    m=difflib.SequenceMatcher(None,b,p,autojunk=False).find_longest_match()
    if not m.size:return ""
    left=max(0,m.b-m.a-16);right=min(len(p),m.b+len(b)-m.a+16)
    q=p[left:right];blocks=difflib.SequenceMatcher(None,b,q,autojunk=False).get_matching_blocks()
    real=[a for a in blocks if a.size>=min(2,len(b))]
    if not real:return q
    a,z=real[0],real[-1]
    return q[max(0,a.b-min(a.a,5)):min(len(q),z.b+z.size+min(len(b)-z.a-z.size,5))]
def target(page,place):
    if place=="author page":return (re.search(r"\\mspage\{([^}]+)",page).group(1) if r"\mspage{" in page else "absent")
    if place=="pencil leaf":return re.search(r"% archive sheet number: ([^\n]+)",page).group(1)
    return page
def cell(s):return str(s).replace("|",r"\|").replace("\n"," ")
def ms_code(s):
    if not s:
        return "—"
    ticks=chr(96)*(2 if chr(96) in s else 1)
    return ticks+cell(s)+ticks

def span_label(bounds):
    a,b=bounds
    return str(a) if a==b else f"{a}–{b}"

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-pages",type=Path,help="Directory of page files as written before the second reading")
    parser.add_argument("--scan",type=int)
    args=parser.parse_args()
    evidence=ROOT/"blind_alignment.json"
    records=json.loads(evidence.read_text(encoding="utf-8-sig")) if evidence.exists() else {}
    settlements_path=ROOT/"blind_settlements.json"
    decisions=json.loads(settlements_path.read_text(encoding="utf-8-sig")) if settlements_path.exists() else {}
    with (ROOT/(PREFIX+"_blind.tsv")).open(encoding="utf-8-sig") as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    differences=[];counts=Counter()
    for r in rows:
        n=int(r["scan"]);place=r["place"];key=f"{n:03} {place}"
        blind=norm(r["what the crop shows"])
        fn=f"{PREFIX}_156-1_scan{n:03}.tex"
        if args.first_pages and (not args.scan or args.scan==n):
            first_page=(args.first_pages/fn).read_text(encoding="utf-8-sig")
            records[key]=dict(first=near(blind,norm(target(first_page,place))),blind=blind)
        if key not in records:continue
        first=records[key]["first"];assert blind==records[key]["blind"]
        same=blind==first;counts[n,same]+=1
        if same:continue
        page=(ROOT/"pages"/fn).read_text(encoding="utf-8-sig")
        d=decisions.get(key)
        if d:
            lo,hi=d["final_lines"];segment="\n".join(page.splitlines()[lo-1:hi])
            assert segment.strip(),key
            final_excerpt=near(blind,norm(segment))
            if place in {"crossed aside","NB below","two rows"}:
                final_excerpt=norm(segment)
            first_excerpt=d["first_excerpt"]
            result=d["settlement"]
            label=f"{place} (TeX {span_label(d['final_lines'])})"
        else:
            label=place;first_excerpt=first
            final_excerpt=near(blind,norm(target(page,place)))
            result="See the page audit."
        differences.append((n,label,first_excerpt,r["what the crop shows"],final_excerpt,result))
        if args.scan==n:print(place,"|",first,"|",blind)
    if decisions:assert len(decisions)==len(differences)
    if args.first_pages:evidence.write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding="utf-8")
    n_diff=len(differences);n_agree=sum(v for (n,same),v in counts.items() if same)
    lines=["# The blind readings compared with the page files","",
        f"Of {n_diff+n_agree} recorded places, {n_agree} matched the first-pass excerpt after normalization and {n_diff} differed. The differences include typography, punctuation, readings and layers of correction. They count comparison records, so several records can concern one passage. Each row below gives the decision on the ink, including unresolved alternatives. [Full second-reading audit]("+PREFIX+"_audit.md)","",
        "The TSV preserves the independent reading made before opening each page. For matching, the script removes spaces and formatting, retains the first candidate of an uncertainty, and represents some TeX signs as Unicode characters. Different encodings of primes or raised circles can therefore still differ. The exact stages of the manuscript are preserved in the page files. For passages with a difference, the excerpts are located within the indicated lines. A long common string identifies corresponding words; it supplies no evidence about the intervening ink.","",
        "| Scan | Agreements | Differences |","|---:|---:|---:|"]
    for n in sorted(set(k[0] for k in counts)):
        lines.append(f"| {n:03} | {counts[n,True]} | [{counts[n,False]}](#scan-{n:03}) |")
    for n in sorted(set(v[0] for v in differences)):
        lines.extend(["",f"## Scan {n:03}","",
            "| Place | Independent reading | Settlement on the scan |","|---|---|---|"])
        for _,label,first,blind,final,result in (row for row in differences if row[0]==n):
            lines.append("| "+cell(label)+" | "+ms_code(blind)+" | "+cell(result)+" |")
        lines.extend(["","<details>","<summary>Normalized first-pass and final excerpts</summary>","",
            "| Place | First pass | Final transcription, first candidate |","|---|---|---|"])
        for _,label,first,blind,final,result in (row for row in differences if row[0]==n):
            lines.append("| "+cell(label)+" | "+ms_code(first)+" | "+ms_code(final)+" |")
        lines.extend(["","</details>"])
    (ROOT/(PREFIX+"_blind_compare.md")).write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"{n_agree+n_diff} independent places; {n_diff} comparison differences, {n_agree} normalized agreements.")
if __name__=="__main__":main()
