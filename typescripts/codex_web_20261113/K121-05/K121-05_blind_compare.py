"""Test independently entered image readings against the supplied page files.
Use --first-pass DIR for pre-audit files. ⫶ separates ordered excerpts in a
diagram or in distinct lines. Each doubt is compared by its first candidate.
"""
import argparse, csv, re, unicodedata
from pathlib import Path
BASE = Path(__file__).resolve().parent
ID = "K121-05"
def macro_body(s, start):
    depth = 1
    for i in range(start,len(s)):
        if s[i] in '{}' and (not i or s[i-1]!='\\'): depth += 1 if s[i]=='{' else -1
        if not depth:return s[start:i],i+1
    raise ValueError("unclosed macro near "+s[start:start+54])
def first_candidate(s):
    depth=0
    for i,c in enumerate(s):
        if c=="|" and not depth and (not i or s[i-1]!="\\"):return s[:i]
        if c in "{}" and (not i or s[i-1]!="\\"):depth+=1 if c=="{" else -1
    return s
def norm(s):
    s=unicodedata.normalize("NFC",s)
    i=s.find("\\unsure{")
    while i!=-1:
        body,end=macro_body(s,i+8)
        s=s[:i]+first_candidate(body)+s[end:]
        i=s.find("\\unsure{")
    s=re.sub(r"\\(?:text|mathrm|mathord|mathrel|mathbin|left|right|bigl|bigr)(?![a-zA-Z])","",s)
    s=s.replace("\\,","").replace("\\;","").replace("\\!","").replace("\\quad","")
    s=s.replace("’","'").replace(chr(96)*2,"“").replace("''","”")
    return re.sub(r"[\s{}$]","",s)
def has(s,excerpt):
    cursor=0;corpus=norm(s)
    for part in excerpt.split(" ⫶ "):
        p=norm(part);k=corpus.find(p,cursor)
        if k<0:return False
        cursor=k+len(p)
    return True
def readtab(path):
    with path.open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def md(s):return s.replace("|","\\|").replace("\n"," ")
def report(pages,first_pass=False,save=True):
    blind=readtab(BASE/(ID+"_blind.tsv"));cf=BASE/(ID+"_collation.tsv")
    collation={(r["scan"],r["place"]):r for r in readtab(cf)} if cf.exists() else {}
    misses=[];diffs=[]
    for r in blind:
        n,place,reading=r["scan"],r["place"],r["reading"]
        page=(pages/f"{ID}_121_scan{int(n):03}.tex").read_text(encoding="utf-8")
        rec=collation.get((n,place))
        if rec:
            before=rec["first page reading"]
            sample=before if first_pass else rec["final page reading"]
            if rec["different"]=="yes":diffs.append((n,place,before,reading,rec["final page reading"],rec["result on the ink"]))
        else:sample=reading
        if sample!="∅" and not has(page,sample):misses.append((n,place,sample))
    lines=["# Blind comparison","",f"{len(blind)} site records; {len(diffs)} differences between the first and blind readings, including the position of graphic marks. The excerpts in the first two reading columns precede the witness check. The final column of readings gives the form used to locate the settled passage. Ordered excerpts are separated by ⫶ and ∅ denotes an omission. The location check preserves words, case and accents and normalizes TeX grouping, spacing and choice markup.","","| Scan | Place | First reading | Blind reading | Final reading or locator | Disposition |","| --- | --- | --- | --- | --- | --- |"]
    for n,place,before,blind_read,final,why in diffs:
        cells=[n,md(place),*["`"+md(x)+"`" for x in (before,blind_read,final)],md(why)]
        lines.append("| "+" | ".join(cells)+" |")
    lines+=["","## Location checks","",f"{len(blind)-len(misses)} of {len(blind)} site records located in the selected TeX files or explicitly entered as an omission."]
    for n,p,s in misses:lines.append(f"- {n}, {p} — {s}")
    if save:(BASE/(ID+"_blind_compare.md")).write_text("\n".join(lines)+"\n",encoding="utf-8")
    return misses
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--first-pass",type=Path);ap.add_argument("--inspect",action="store_true")
    a=ap.parse_args();missing=report(a.first_pass or BASE/"pages",bool(a.first_pass),not a.inspect)
    print(*missing,sep="\n") if missing else print("All recorded locations accounted for.")
    raise SystemExit(bool(missing))
