"""Check the final publication and its printed navigation, from the book directory.

The project checker takes the input packet separately. This independent check
also compares the page-evidence manifests with the actual PDFs.
"""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import fitz

book = Path.cwd()
audit = book / "editorial" / "audit"
source = (book / "POST.tex").read_text()
labels = re.findall(r"\\label\{([^}]+)\}", source)
duplicates = [key for key, count in Counter(labels).items() if count > 1]
assert not duplicates, duplicates
references = re.findall(r"\\(?:page)?ref\{([^}]+)\}", source)
assert set(references) <= set(labels), set(references) - set(labels)
assert (book / "POST_WITH_HIS_TEXT.tex").read_text().splitlines() == [
    r"\PassOptionsToPackage{on}{hislayer}", r"\input{POST}"
]

def rows(name):
    with (book / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))

for table in sorted(book.glob("*.tsv")):
    records = rows(table.name)
    assert records and all(all(v and v.strip() for v in row.values()) for row in records), table.name
    print(f"{table.name}: {len(records):,} records")

literature = rows("LITERATURE.tsv")
bib = re.findall(r"^@\w+\{([^,]+),", (book / "POST.bib").read_text(), re.M)
assert len(set(bib)) == len(bib) == len(literature)
assert len({r["work"] for r in literature}) == len(literature)
scans = {(r["cote"], r["page_file"]) for r in rows("READING.tsv")}
for row in rows("HIS_PASSAGES.tsv"):
    assert (row["cote"], row["page_file"]) in scans
    assert int(row["first_line"]) <= int(row["last_line"])
planned = {r["id"] for r in rows("HIS_PASSAGES.tsv")}
assert planned == set(re.findall(r"\\hispassage\{([^}]+)\}", source))
assert len(list((book / "READING").glob("*.md"))) == 37

seen = set()
for name, column in [("PAGE_ROWS_R_D33_D58", "scan"), ("ALG_PHYSICAL_REVIEW", "page_file"),
                      ("T_PHYSICAL_PLACEMENT", "page_file"), ("D_PHYSICAL_PLACEMENT", "page_file"),
                      ("PAGE_ROWS_D01_D09_D63", "physical_page")]:
    for row in rows("editorial/audit/" + name + ".tsv"):
        number = int(re.findall(r"\d+", row[column])[-1])
        seen.add((row["cote"], f'{row["cote"]}_scan{number:03}.tex'))
assert seen == scans, (len(seen), len(scans), seen.symmetric_difference(scans))

for stem, manifest_name in [("POST", "PRINT_PAGES"), ("POST_WITH_HIS_TEXT", "READER_PAGES")]:
    path = book / (stem + ".pdf")
    evidence = json.loads((audit / (manifest_name + ".json")).read_text())
    assert evidence["pdf_sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    pdf = fitz.open(path)
    assert len(pdf) == len(evidence["pages"])
    destinations = pdf.get_toc()
    assert destinations and all(1 <= t[2] <= len(pdf) for t in destinations)
    for page, data in zip(pdf, evidence["pages"]):
        assert data["physical"] == page.number + 1
        assert data["characters"] == len(page.get_text()) > 0
        assert data["question_pairs"] == 0 and not data["clipped"]
    log = (book / (stem + ".log")).read_text(errors="replace")
    assert not re.search(r"Overfull|Missing character|undefined references|multiply defined|Rerun to get cross", log, re.I)
    body = "\n".join(p.get_text() for p in pdf)
    assert ("Manuscript transcription" in body) == (stem == "POST_WITH_HIS_TEXT")
    assert ("English witness" in body) == (stem == "POST_WITH_HIS_TEXT")
    print(f"{stem}.pdf: {len(pdf)} pages, {len(destinations)} valid outline destinations, SHA-256 {evidence['pdf_sha256']}")
print(f"{len(scans):,} physical leaves covered by the independent navigation registers")
print(f"{len(planned)} companion selections, {len(labels)} distinct TeX labels, {len(references)} reference occurrences")
assert (audit / "series_done.log").read_text().strip() == "complete"
print("Supplied series checker: complete")
