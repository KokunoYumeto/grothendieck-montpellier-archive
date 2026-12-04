"""Verify both delivered books against their page ledgers and the supplied page and anchor catalogues."""
import csv
import hashlib
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import fitz

root = Path(__file__).resolve().parents[1]
book = root / "deliver"
source = root / "source"
audits = book / "audits"


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def rows(name):
    return read(book / (name + ".tsv"))


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write(path, columns, records):
    with path.open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(records)


def proof_name(key):
    return "result:" + re.sub("[^a-zA-Z0-9:-]+", "-", key)


tex = (book / "POST.tex").read_text()
assert (book / "POST_WITH_HIS_TEXT.tex").read_text().splitlines() == [
    r"\PassOptionsToPackage{on}{hislayer}", r"\input{POST}"]
sections = re.findall(r"\\label\{(sec:[^}]+)\}", tex)
assert len(set(sections)) == len(sections) == 63
assert set(sections) == {r["section"] for r in rows("SOURCES")}
french = {(p.parent.name, p.name) for p in (source / "his_french").glob("*/*.tex")}
english = {(p.parent.name, p.name) for p in (source / "his_english").glob("*/*.tex")}
reading = [(r["cote"], r["page_file"]) for r in rows("READING")]
independent = read(audits / "primary-audit-index.tsv")
assert len(reading) == len(set(reading)) == len(french) == len(independent) == 1297
assert set(reading) == french == {(r["cote"], r["page_file"]) for r in independent}
assert english <= french and len(english) == 1276
assert {p.stem for p in (book / "READING").glob("*.md")} == {c for c, n in french}
for rec in independent:
    assert (audits / rec["evidence_file"]).is_file()
    assert int(rec["evidence_line"]) >= 2

result_ids = {r["id"] for r in rows("RESULTS_CITED")}
findings = {r["id"] for r in rows("FINDINGS")}
events = {r["statement_id"] for r in rows("CHECK_EVENTS")}
expected = {proof_name(key) for key in findings}
assert len(result_ids) == len(rows("RESULTS_CITED")) == 234
assert len(findings) == len(rows("FINDINGS")) == 246
assert result_ids <= findings <= events
proofs = re.findall(r"\\label\{(result:[^}]+)\}", tex)
assert len(proofs) == len(expected) and set(proofs) == expected
front = tex.split(r"\section*{New findings}", 1)[1].split(r"\section*{What the reader can do}", 1)[0]
front_labels = re.findall(r"\\pageref\{(result:[^}]+)\}", front)
assert len(front_labels) == len(set(front_labels)) == 235
other = read(source / "index/ANCHORS_III.tsv")
anchor_rows = rows("ANCHORS_AUDITED")
assert len(other) == len(anchor_rows) == 96
assert len({r["id"] for r in anchor_rows}) == 48
for inp, rec in zip(other, anchor_rows):
    assert rec["id"] == inp["our_id"] and rec["proof_label"] in expected
    assert rec["section"] in sections and rec["export_relation"] == inp["link"]

for name in ["READING","RESULTS_CITED","IDEAS","LITERATURE","FIELD","CHECK_EVENTS","HIS_PASSAGES","READING_FLAGS","SOURCES","SEARCHES","EXTERNAL_SOURCES"]:
    for line, row in enumerate(rows(name), 2):
        assert None not in row and all(v and v.strip() for v in row.values()), (name, line)
        if name in ["READING","RESULTS_CITED","IDEAS","LITERATURE","FIELD","SOURCES"]:
            for field in ["section", "section_or_why"]:
                assert set(re.findall(r"sec:[\w-]+",row.get(field, ""))) <= set(sections)
field_ids = {re.sub(r"v\d+$", "", r["source"]) for r in rows("FIELD")}
supplied_field = {r["id"] for r in read(source / "field/HEXAGON.tsv")}
assert len(supplied_field) == 14 and supplied_field <= field_ids
assert len(rows("IDEAS")) == 87 and len(rows("HIS_PASSAGES")) == 28
assert len(read(audits / "manuscript-coverage.tsv")) == 35
selected = {r["id"] for r in rows("HIS_PASSAGES")}
assert set(re.findall(r"\\hispassage\{([^}]+)\}",tex)) == selected
assert {r["passage_id"] for r in read(audits/"edition-passage-boundaries.tsv")} == selected
assert all(re.fullmatch("[a-f0-9]{64}",r["sha256"]) for r in rows("EXTERNAL_SOURCES"))

idea_rows = rows("IDEAS")
queries = rows("SEARCHES")
bridges = read(audits / "ideas-and-searches.tsv")
assert len(bridges)==len(idea_rows) and len({r["idea_id"] for r in bridges})==len(idea_rows)
for record in bridges:
    idea = idea_rows[int(record["IDEAS_line"])-2]
    assert (idea["id"],idea["section"]) == (record["idea_id"],record["section"])
    references = record["SEARCHES_lines"].split(",")
    fingerprints = record["query_SHA256_prefixes_in_same_order"].split(",")
    assert len(references)==len(fingerprints)>0
    for line,fingerprint in zip(references,fingerprints):
        query = queries[int(line)-2]["query"]
        assert hashlib.sha256(query.encode()).hexdigest()[:16] == fingerprint

check_rows = []
destinations = []
for job in ["POST", "POST_WITH_HIS_TEXT"]:
    pdf = book / (job + ".pdf")
    log = (book / (job + ".log")).read_text()
    assert all(key not in log for key in ["Missing character:", "There were undefined references", "multiply defined", "undefined citations"])
    over = [float(x) for x in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide", log)]
    assert max(over, default=0) <= 2
    aux = {}
    for line in (book / (job + ".aux")).read_text().splitlines():
        if line.startswith(r"\newlabel{result:"):
            key, folio = re.match(r"\\newlabel\{([^}]+)\}\{\{[^}]*\}\{([^}]+)\}",line).groups()
            assert key not in aux
            aux[key] = (folio, line.rsplit("}{",2)[1])
    assert set(aux) == expected
    with fitz.open(pdf) as document:
        names = document.resolve_names()
        printed = Counter()
        for p in list(document)[1:14]:
            for link in p.get_links():
                if "nameddest" in link:
                    printed[link["nameddest"]] += 1
        expected_links = Counter(aux[k][1] for k in front_labels)
        assert not (expected_links - printed), (job, expected_links - printed)
        for key, (folio, dest) in aux.items():
            physical = names[dest]["page"] + 1
            assert document[physical-1].get_label() == folio, (job,key,folio,physical)
            destinations.append([job,key,folio,physical,dest,"yes" if key in front_labels else "alias"])
        bib = (book / (job + ".bbl")).read_text()
        assert bib.count(r"\bibitem{") == 100
        check_rows.append([job,len(document),digest(pdf),len(aux),len(front_labels),100,sum(x>2 for x in over),max(over,default=0),0])
write(audits / "proof-destinations.tsv", ["edition","proof_label","printed_folio","physical_page","pdf_named_destination","in_findings"], destinations)
write(audits / "builds.tsv", ["edition","physical_pages","pdf_sha256","source_proof_labels","findings_links_verified","bibliography_entries","boxes_over_2pt","largest_logged_horizontal_excess_pt","missing_glyphs"],check_rows)
completion=subprocess.run([sys.executable,str(source/"tools/series_done.py"),str(source)],cwd=book,check=True,text=True,capture_output=True)
assert completion.stdout.strip() == "complete"
(audits / "series-done.txt").write_text(completion.stdout)
for line in check_rows:
    print(*line,sep="\t")
print(completion.stdout.strip())
