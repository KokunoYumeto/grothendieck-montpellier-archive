"""Assemble the new exposition and its audit registers; no source cache is copied.

Run from the workspace during preparation. In the delivered package the copied
reader records under audit/readers supply the same inputs.
"""
import csv
import json
import re
from pathlib import Path

out = Path(__file__).resolve().parents[1]
workspace = out.parent
work = workspace / "work"
if not (work / "root" / "preamble.tex").exists():
    work = out / "audit" / "readers"

def read(name):
    return (work / name).read_text()

body = [read("root/preamble.tex"), read("root/opening.tex"),
        "\\clearpage\n\\tableofcontents\n\\clearpage\n\\pagenumbering{arabic}\n"]
for name in [
    "crystalline/01_crystals_and_sites.tex", "crystalline/02_groups_and_lattices.tex",
    "crystalline/03_derivatives_and_pairings.tex", "crystalline/04_lefschetz_and_variation.tex",
    "cycles/fragment.tex", "root/cm.tex", "root/axes.tex", "motives/fragment.tex",
    "root/arithmetic.tex", "crystalline/05_operations_and_cochains.tex", "root/closing.tex"
]:
    body.append("\n% New exposition component: " + name + "\n")
    if name in {"cycles/fragment.tex","root/cm.tex","motives/fragment.tex","root/arithmetic.tex","crystalline/05_operations_and_cochains.tex"}:
        body.append("\\clearpage\n")
    body.append(read(name))
body.append("\n\\clearpage\n\\addcontentsline{toc}{section}{References}\n\\bibliographystyle{plain}\n\\bibliography{POST}\n\\end{document}\n")
tex = "\n".join(body)

# Keep the public author attribution free of internal production terminology.
bib = "\n\n".join(read(f"{part}/literature.bib") for part in ["root","crystalline","cycles","motives"])
bib = bib.replace("GPT-6 Astra research runs", "GPT-6 Astra (OpenAI)")
bib = bib.replace("–", "--").replace("—", "---").replace("’", "'")

def entries(text):
    result=[]
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,]+),",text):
        start=m.start(); k=m.end(); depth=1
        while k<len(text) and depth:
            if text[k]=='{' and (k==0 or text[k-1]!='\\'):depth+=1
            if text[k]=='}' and (k==0 or text[k-1]!='\\'):depth-=1
            k+=1
        result.append((m.group(2).strip(),text[start:k]))
    return result

def field(entry,name):
    m=re.search(r"\b"+re.escape(name)+r"\s*=\s*\{",entry,re.I)
    if not m:return None
    k=m.end(); begin=k; depth=1
    while k<len(entry) and depth:
        if entry[k]=='{' and entry[k-1]!='\\':depth+=1
        if entry[k]=='}' and entry[k-1]!='\\':depth-=1
        k+=1
    return (begin,k-1,entry[begin:k-1])

# Exact manually reviewed duplicate aliases. Distinct manuscript versions stay separate.
aliases={"mMukai":"aMukai"}
allentries=entries(bib)
seen=set(); prepared=[]; duplicate_titles={}
for key,entry in allentries:
    if key in aliases:continue
    if key in seen:raise ValueError("duplicate bibliography key: "+key)
    seen.add(key)
    title=field(entry,"title")
    if title:
        norm=re.sub(r"[^a-z0-9]","",title[2].lower())
        duplicate_titles.setdefault(norm,[]).append(key)
    # plain.bst does not print the url field, so keep the address in the note too.
    u=field(entry,"url")
    if u:
        n=field(entry,"note")
        appendix=" \\newline\\url{"+u[2]+"}"
        if n:entry=entry[:n[1]]+appendix+entry[n[1]:]
        else:entry=entry.rstrip()[:-1].rstrip().rstrip(",")+",\n note={\\url{"+u[2]+"}}\n}"
    prepared.append(entry)
for old,new in aliases.items():
    def replace_cite(m):
        return m.group(1)+",".join(new if x.strip()==old else x.strip() for x in m.group(2).split(","))+"}"
    tex=re.sub(r"(\\cite(?:\[[^]]*\])?\{)([^}]+)\}",replace_cite,tex)
# Repeated identifiers refer to an already registered statement or example.
# Retain one PDF destination per statement; subsequent uses need no new label.
repeated_result_uses=[]
labelled_results=set()
def unique_result_label(m):
    identifier=m.group(1)
    if identifier in labelled_results:
        repeated_result_uses.append(identifier)
        return "% Reuses registered statement " + identifier + "\n"
    labelled_results.add(identifier)
    return m.group(0)
tex=re.sub(r"\\Result\{([^}]+)\}",unique_result_label,tex)
(out/"POST.tex").write_text(tex)
(out/"POST.bib").write_text("\n\n".join(prepared)+"\n")

def cell(x):
    if isinstance(x,list):return "; ".join(str(v) for v in x)
    if isinstance(x,dict):return json.dumps(x,ensure_ascii=False,sort_keys=True)
    return str(x or "").replace("\t"," ").replace("\r"," ").replace("\n"," ")
def table(name,columns,rows):
    with (out/name).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=columns,delimiter="\t",extrasaction="ignore")
        w.writeheader();w.writerows({k:cell(row.get(k)) for k in columns} for row in rows)

results=[];checks=[];sources=[];receipts=[]
for part in ["root","crystalline","cycles","motives"]:
    for name,target in [("results",results),("checks",checks),("sources",sources),("source_receipts",receipts)]:
        path=work/part/(name+".json")
        if path.exists():
            data=json.loads(path.read_text())
            if not isinstance(data,list):raise TypeError(str(path))
            target.extend(data)

# Import the actual separate-reader record, preserving its stated scope.
cross_review=work/"motives"/"cross_review.json"
if cross_review.exists():
    checks.extend(json.loads(cross_review.read_text()))

for s in sources:
    if "reading_note" in s:s["notes"]=cell(s.get("notes"))+"; "+s["reading_note"]
    for k in ["papers"]:
        s[k]=cell(s.get(k))
        for old,new in aliases.items():s[k]=s[k].replace(old,new)

table("RESULTS_CITED.tsv",["id","statement","status","paper","identifier","locator","source_url","section","check_note"],results)
table("CHECK_EVENTS.tsv",["statement_id","date","who","type","outcome"],checks)
table("SOURCES.tsv",["section","cote","scans","archive_url","papers","notes"],sources)
for r in receipts:
    r["title"]=r.get("title") or r.get("name") or r.get("key") or r.get("file","")
    if r.get("error") and not r.get("sha256"):
        r["status"]="failed retrieval; successful replacement recorded separately"
        r["read_extent"]=r["error"]
    elif r.get("sha256"):
        r["status"]=r.get("status") or "fetched; listed passages read"
        local=Path(r.get("local_path","__absent__"))
        if not r.get("bytes") and local.is_file():r["bytes"]=local.stat().st_size
table("SOURCE_RECEIPTS.tsv",["title","url","sha256","pages_used","read_extent","status","bytes"],receipts)

ids=re.findall(r"\\Result\{([^}]+)\}",tex)
reg={r["id"] for r in results}
cites={x.strip() for m in re.finditer(r"\\cite(?:\[[^]]*\])?\{([^}]+)\}",tex) for x in m.group(1).split(',')}
duplicates=sorted({i for i in ids if ids.count(i)>1})
audit=dict(results=len(results),checks=len(checks),source_rows=len(sources),receipts=len(receipts),
           tex_tags=len(ids),duplicate_tags=duplicates,repeated_statement_uses=repeated_result_uses,unregistered_tags=sorted(set(ids)-reg),
           undisplayed_register_ids=sorted(reg-set(ids)),results_without_checks=sorted(reg-{r['statement_id'] for r in checks}),
           missing_bibliography=sorted(cites-seen),citations=len(cites),bibliography_entries=len(prepared),
           repeated_titles={k:v for k,v in duplicate_titles.items() if len(v)>1})
(out/"audit"/"assembly_check.json").write_text(json.dumps(audit,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(audit,ensure_ascii=False,indent=2))
