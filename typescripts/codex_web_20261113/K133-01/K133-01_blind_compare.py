"""Rebuild the position-specific comparison. Run with Python 3 from any directory."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ID = "K133-01"

def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def normalized(s):
    s=s.replace("’","'").replace("œ","oe").replace("...","…")
    s=re.sub(r"\\(?:quad|qquad|limits|displaystyle)\b|\\[,;!]", "", s)
    i=s.find(r"\unsure{")
    while i>=0:
        start=i+len(r"\unsure{"); depth=1; end=start; bar=None
        while end<len(s) and depth:
            ch=s[end]
            if ch=="{": depth+=1
            elif ch=="}": depth-=1
            elif ch=="|" and depth==1 and bar is None: bar=end
            end+=1
        if depth: break
        s=s[:i]+s[start:bar if bar is not None else end-1]+s[end:]
        i=s.find(r"\unsure{")
    for cmd in ("deleted","inserted","text","uline","mathord","mathbin"):
        s=s.replace("\\"+cmd+"{","{")
    s=s.replace(r"\ldots","…").replace(r"\longrightarrow",r"\to")
    return re.sub(r"[\s{}&$]","",s)

def localize(page,excerpt,row,col):
    if col == "witness_line" and row.get("witness_column"):
        line = int(row[col])
        column = int(row["witness_column"])
        offset = sum(len(x) for x in page.splitlines(keepends=True)[:line-1]) + column - 1
        if not page.startswith(excerpt, offset):
            raise ValueError(f"Changed source at {row['scan']}, line {line}, column {column}")
        return excerpt, line
    hits=list(re.finditer(re.escape(excerpt),page))
    if not hits:
        raise ValueError(f"Missing passage: {row['scan']} / {row['place']}")
    line=int(row[col])
    def cost(m):
        p=m.start(); q=m.end()
        left=row["left_context"]; right=row["right_context"]
        agreement=int(bool(left) and page[:p].endswith(left))+int(bool(right) and page[q:].startswith(right))
        return abs(page.count("\n",0,p)+1-line),-agreement
    hit=min(hits,key=cost)
    return hit.group(),page.count("\n",0,hit.start())+1

def cell(s):
    return s.replace("|",r"\|").replace("\n"," ").replace("\r","")

def main():
    blind=read(ID+"_blind.tsv"); loc=read(ID+"_blind_locations.tsv")
    assert [(r["scan"],r["place"]) for r in blind]==[(r["scan"],r["place"]) for r in loc]
    pages={}
    allrows=[]; differences=[]
    for b,l in zip(blind,loc):
        n=int(b["scan"])
        if n not in pages: pages[n]=(ROOT/"pages"/f"{ID}_133_scan{n:03}.tex").read_text("utf8")
        actual,line=localize(pages[n],l.get("witness_span") or l["settled_span"],l,
                              "witness_line" if l.get("witness_line") else "settled_line")
        semantic=normalized(b["what the crop shows"])==normalized(l["first_pass_span"])
        agreement=l["settlement"]=="Same reading"
        row=[str(n),b["place"],b["what the crop shows"],l["first_pass_span"],actual,f"L{line}",
             l["settlement"] if not agreement else ("Same reading" if semantic else "Same reading, compared in context")]
        allrows.append(row)
        if not agreement: differences.append(row)
    def grid(rows):
        header=["Scan","Place","Independent reading","First pass","Current page, exact span","Line","Settlement"]
        return "\n".join("| "+" | ".join(cell(s) for s in row)+" |" for row in [header,["---"]*len(header),*rows])
    report=[f"# Independent readings · {ID}",f"{len(blind)} places in {len(pages)} scans. {len(differences)} differences or changes of candidate order were adjudicated on the images.",
            "The first transcription at each position was captured before correction. Line numbers and current excerpts refer to the delivered page files. Orthography, old strokes, missing strokes and proposed alternatives were compared at the specified location. Differences in TeX spacing, a single-token blind reading drawn from a longer passage, and uncertainty markup around the same reading are recorded as agreement in context.",
            "## Different readings and settlements",grid(differences) if differences else "None.",
            "Two further features were distinguished when comparing the full pages. On scan 6 the lower vérifie and the raised teste carry separate cancellations. On scan 9 an open circle with an upright stem occurs twice, linking the opening assumption and the margin. The former reading 1° was removed. The page audit gives the before and after text.", 
            "## All comparisons in scan order",grid(allrows)]
    (ROOT/(ID+"_blind_compare.md")).write_text("\n\n".join(report)+"\n",encoding="utf8",newline="\n")
    print(f"{len(allrows)} positions, {len(differences)} adjudications, {len(pages)} scans.")

if __name__=="__main__":
    main()

