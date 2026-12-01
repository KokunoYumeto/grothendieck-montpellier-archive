"""Recreate the comparison from the blind record, the audit and the editable pages."""
from pathlib import Path
import csv
import re

ROOT = Path(__file__).resolve().parent
ID = "K107-02"
# First and last TeX lines containing the tokens seen in each named crop.
LOCATIONS = {
    "15": "first=5 pull=6 lim=7-8 cosk=15 sides=26-28 small=36-37 parallel=42 question=49 box1=55 box2=56 edge=57 jcl=71-72 jstrike=75 folio=99",
    "16": "num=2 fun=3 sym=3 strike=5 left=7 term=12 when=10 loc=15 valid=20 qword=15 id=22 de=22 last=24 folio=26",
    "17": "folio=73 stable=3 bang=5 exps=7-13 brace=12 vert=18 cancel=25-26 hat=29 dual=32-37 alloc=47 even=56 cond=60-61 space=67 long=68",
    "18": "title=3 filter=3-4 folio=6",
    "19": "head=2-3 cat=7-8 test=9 std=11 iota=11 pi=17 dleft=19-20 dmid=19-20 dend=19 equiv=28 count=28 scrap=28 as=28 under=28 w=26 star=33-34 Y=33 folio=36 by=13 is=24 enough=28",
    "20": "delta=35 date=19-21 folio=37",
    "21": "head=2-3 among=3 same=3 the=3 sur=5 right=7 compat=10 rep=10 where=10 diag=13 ends=19 lr=19 raised=21 may=21 let1=29 let2=29 margin=26 cross=26 ref=31 folio=32 citation=31 eq=10 map=10",
    "22": "lift=4-5 sketch=9-14 path=18-19 exp=23 lower=27-28 proc=33-41 sheet=67",
    "23": "folio=2 square=5-15 top=18-21 lines=22-25 remark=27 sums=30-32 sumend=31 center=38-39 words=41 strict=48 laston=48 left=44-45 mid=51-53 textlow=56 rewrite=58 endwords=67-69 bottom=61-65 sheet=71",
    "24": "first=4-6 second=10-19 sheet=78 ids=47-54",
    "25": "folio=2 opening=6-7 hom=7 text=9 transition=9 morphisms=9 restr=11 condition=13 bounds=17-19 tower=24-26 extend=29 push=33-39 pushr=37-42 union=46-48 retract=53 question=55-57 struck=59 limit=59 name=61 sheet=63 pb=4 prime=13 marker=31 zi=59",
    "26": "date=5-7 error=28-29 bytes=15-32 sheet=40"
}

def cell(x):
    return str(x).replace("|", r"\|").replace("\n", " ")

def main():
    with (ROOT / (ID+"_blind.tsv")).open(encoding="utf8", newline="") as f:
        blind = list(csv.DictReader(f,delimiter="\t"))
    audit = (ROOT / (ID+"_audit.md")).read_text(encoding="utf8")
    decisions = {}
    for scan, block in re.findall(r"^## Scan (\d+)\n(.*?)(?=^## Scan \d+\n|\Z)", audit, re.M|re.S):
        part = block.split("### Differences and decisions\n",1)[1]
        for place, result in re.findall(r"^- (\w+) — (.+)$",part,re.M):
            decisions.setdefault((int(scan),place),[]).append(result)
    known = {(int(r["scan"]),r["place"]) for r in blind}
    assert known.issuperset(decisions) and len(known)==len(blind)
    doubts=(ROOT/(ID+"_doubts.md")).read_text(encoding="utf8")
    witness_changes={}
    for row in doubts.partition("## Witness check")[2].splitlines():
        m=re.match(r"^\| (\d+), L\d+ \| \d+-(\w+)\.jpg ",row)
        if m:
            outcome=row.rstrip(" |").rsplit(" | ",1)[1]
            if outcome!="unchanged":
                witness_changes.setdefault((int(m[1]),m[2]),[]).append(outcome.replace(r"\|","|"))
    ranges = {(int(n),k):v for n,s in LOCATIONS.items() for k,v in
              (item.split("=") for item in s.split())}
    assert known==set(ranges)
    head = ["# Blind readings compared with the page files","",
            f"{len(blind)} crop records cover scans 15–26. {len(decisions)} places had a reading or markup difference. A place can involve more than one decision.","",
            "The crop descriptions were written before reopening each page file. Decisions below compare those descriptions with the first pass. The line concordance extracts the corresponding source from the page files beside this script, including any later witness decisions.","",
            "## Differences and their settlement","","| Scan | Place | Blind reading | First reading, second reading and decision | Later change at the same crop |","|---|---|---|---|---|"]
    concordance = ["","## All crop records with their TeX passages",""]
    for n in range(15,27):
        filename=f"{ID}_107_scan{n:03}.tex"
        lines=(ROOT/"pages"/filename).read_text(encoding="utf8").splitlines()
        concordance.extend([f"### Scan {n}",""])
        for record in (r for r in blind if int(r["scan"])==n):
            name=record["place"]; reading=record["what_the_crop_shows"]; key=(n,name)
            if key in decisions:
                later=" · ".join(witness_changes.get(key,[])) or "—"
                head.append("| "+" | ".join(map(cell,[n,name,reading," ".join(decisions[key]),later]))+" |")
            span=ranges[key]; start,*rest=map(int,span.split("-")); end=rest[0] if rest else start
            assert 1<=start<=end<=len(lines)
            code="\n".join(lines[start-1:end])
            concordance.extend([f"**{name}** · {filename}, line {span}","",reading,"","~~~tex",code,"~~~",""])
    (ROOT/(ID+"_blind_compare.md")).write_text("\n".join(head+concordance)+"\n",encoding="utf8",newline="\n")
    print(f"{len(blind)} source locations compared; {len(decisions)} places with a recorded difference.")

if __name__=="__main__":
    main()
