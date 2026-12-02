"""Reproduce the comparison with the first reading, before it was edited in the audit."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
K = "K118-y02"


def read_tsv(name):
    with (ROOT / f"{K}_{name}.tsv").open(encoding="utf-8", newline="") as stream:
        return list(csv.reader(stream, delimiter="\t"))[1:]


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cell(text):
    return text.replace("|", r"\|").replace("\n", " ↵ ")


def compare():
    index = json.loads((ROOT / f"{K}_blind_sources.json").read_text(encoding="utf-8"))
    readings = read_tsv("blind")
    differences = {(scan, place): (first, result) for scan, place, first, result in read_tsv("blind_alignment")}
    expected = {(scan, place) for scan, place, _ in readings}
    assert differences.keys() <= expected
    assert len(expected) == len(readings) == sum(len(v["first_lines"]) for v in index.values())
    original = {}
    for scan, source in index.items():
        page = ROOT / "pages" / f"{K}_118_scan{int(scan):03}.tex"
        text = page.read_text(encoding="utf-8")
        assert sha(text) == source["audited_or_final_sha256"], page
        for start, end, first_text in reversed(source["restore_first"]):
            text = text[:start] + first_text + text[end:]
        assert sha(text) == source["first_sha256"], page
        original[scan] = text.splitlines()
    report = ["# Blind comparison of the hard places", "",
              f"The blind ledger contains {len(readings)} readings. The following {len(differences)} pairs required a decision on the crop. Each line number refers to the first transcription, before the audit. The saved first-reading text is reconstructed from the delivered page and checked against its original digest.",
              "", "The comparison uses the manually located passage for each blind record. French words, cropped glyph descriptions and TeX often encode the same mark differently. The settlement records the difference of reading, including places where the first reading was retained.", ""]
    for scan in index:
        report += [f"## Scan {int(scan):03}", "",
                   "|First lines|Place|Blind crop reading|First page reading, TeX|Decision on the ink|",
                   "|---|---|---|---|---|"]
        for s, place, blind in readings:
            if s != scan:
                continue
            numbers = index[s]["first_lines"][place]
            passage = "\n".join(original[s][i - 1] for i in numbers)
            assert passage.strip(), (s, place, numbers)
            if (s, place) not in differences:
                continue
            first, result = differences[(s, place)]
            assert not first or first in passage, (s, place, numbers, first)
            report.append("| " + " | ".join(cell(x) for x in (", ".join(map(str, numbers)), place, blind,
                                                   first or "(absent at this location)", result)) + " |")
        report.append("")
    return "\n".join(report) + "\n"


if __name__ == "__main__":
    report = compare()
    (ROOT / f"{K}_blind_compare.md").write_text(report, encoding="utf-8", newline="\n")
    print(report.splitlines()[2])
