"""Compare the recorded blind readings to localized excerpts of the transcription."""
import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ID = "K108-01"
WRAPPERS = set("unsure deleted inserted handwritten mathrm mathrel mathord uline".split())
MARK = chr(96)
DOUBLE_DELTA = r"\mathord{\rlap{\kern.09em\raisebox{.04ex}{\(\scriptstyle\diagup\)}}\Delta}"

def norm(s):
    """Expose preferred letters in markup and discard spacing. Keep indices, accents and alphabets."""
    s=s.replace(DOUBLE_DELTA,"⟦Δ⟧").replace(r"\v{C}","Č")
    pattern=r"\\("+"|".join(sorted(WRAPPERS))+r")\{"
    while (m:=re.search(pattern,s)):
        k=m.end()
        depth=1
        while depth:
            depth+=(s[k]=="{")-(s[k]=="}")
            k+=1
        content=s[m.end():k-1]
        if m[1]=="unsure":
            content=content.split("|")[0]
        s=s[:m.start()]+content+s[k:]
    for token in (r"\(",r"\)",r"\[",r"\]",r"\,",r"\ ",r"\qquad",r"\quad",r"\bigl",r"\bigr"):
        s=s.replace(token,"")
    return re.sub(r"\s+","",s).replace(r"\longleftarrow",r"\leftarrow")

def table(name):
    with (ROOT/name).open(encoding="utf-8",newline="") as fp:
        return list(csv.DictReader(fp,delimiter="\t"))

def show(s):
    return (MARK+s.replace("|","\\|")+MARK) if s else "∅"

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--first-pass",type=Path,help="also check retained excerpts against the original first-pass page directory")
    args=ap.parse_args()
    reads=table(ID+"_blind.tsv")
    alignment=table(ID+"_blind_alignment.tsv")
    assert [(r["scan"],r["place"]) for r in reads]==[(a["scan"],a["place"]) for a in alignment]
    pages={}
    for n in range(2,7):
        filename=f"{ID}_108_scan{n:03}.tex"
        pages[n]=norm((ROOT/"pages"/filename).read_text(encoding="utf-8"))
    rows=[]
    for r,a in zip(reads,alignment):
        n=int(r["scan"])
        start=int(a["final_offset"])
        actual=pages[n][start:start+int(a["final_length"])]
        if actual!=a["final_reading"]:
            raise ValueError(f"Current page differs at {n}, {r['place']}. Re-collate this place.")
        first=a["first_reading"]
        if args.first_pass:
            earlier=norm((args.first_pass/f"{ID}_108_scan{n:03}.tex").read_text(encoding="utf-8"))
            i=int(a["first_offset"])
            assert earlier[i:i+len(first)]==first
        blind=norm(r["what_the_crop_shows"])
        if blind!=first or a["state_difference"]=="yes":
            rows.append("| "+" | ".join([r["scan"],r["place"],show(r["what_the_crop_shows"]),
                show(first),show(a["audited_reading"]),show(actual),a["resolution"]])+" |")
    with (ROOT/(ID+"_blind_compare.md")).open("w",encoding="utf-8",newline="") as fp:
        fp.write("# Blind reading compared with the page files\n\n")
        fp.write(f"{len(reads)} localized entries, {len(rows)} differences from the first reading. ")
        fp.write("The first-pass column retains the localized readings before audit. The script slices the ")
        fp.write("current page at each recorded position and can also verify the initial excerpts against a first-pass directory. ")
        fp.write("Positions count Unicode characters after removing LaTeX spacing, state wrappers and secondary candidates. ")
        fp.write("An explicit state flag retains differences in cancellation, placement and candidate order that this normalization hides. ")
        fp.write("∅ means there was no corresponding earlier token. The witness column of the doubts file accounts for later changes.\n\n")
        fp.write("| Scan | Place | Blind entry | First pass | After audit | Final page | Resolution on the crop |\n")
        fp.write("|---|---|---|---|---|---|---|\n"+"\n".join(rows)+"\n")

if __name__=="__main__":
    main()
