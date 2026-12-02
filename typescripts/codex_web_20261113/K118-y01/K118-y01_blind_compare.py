"""Run beside the page directory. The alignment records the human comparison."""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ID = "K118-y01"

def read(suffix):
    with (ROOT / f"{ID}_{suffix}.tsv").open(encoding="utf-8", newline="") as src:
        return list(csv.reader(src, delimiter="\t"))[1:]

def cell(value):
    return value.replace("\n", " ").replace("|", r"\|")

def compare():
    blind = read("blind")
    alignment = read("blind_alignment")
    assert len(blind) == len(alignment)
    pages = {str(int(p.stem[-3:])):p.read_text(encoding="utf-8") for p in (ROOT/"pages").glob("*.tex")}
    changes = ROOT/f"{ID}_witness_changes.tsv"
    if changes.exists():
        for scan, pos, old, new in reversed(read("witness_changes")):
            pos = int(pos)
            s = pages[scan]
            assert s[pos:pos+len(new)] == new, (scan, pos)
            pages[scan] = s[:pos]+old+s[pos+len(new):]
    log = (ROOT/"progress.log").read_text(encoding="utf-8-sig")
    if "transcription frozen " in log:
        block = log.split("transcription frozen ", 1)[0].splitlines()
        for scan, s in pages.items():
            digest = hashlib.sha256(s.encode("utf-8")).hexdigest()
            assert f"frozen SHA-256 scan {int(scan):03} {digest}" in block
    lines = ["# Differences in the blind reading", "",
             "The blind record was written from the crops before the corresponding first-pass file was reopened. The alignment supplies the first-pass span and the span settled on the crop. Unicode descriptions and LaTeX were matched by reading. This program checks the paired records, the settled spans against the pages, and the frozen hashes when available. It reverses any recorded witness edits in memory.", "",
             "| Scan | Place | First pass | Independent reading | Settled text | Decision on the crop |",
             "|---|---|---|---|---|---|"]
    count = 0
    for (n, loc, b), (a, where, before, after, status, why) in zip(blind, alignment):
        assert (n, loc) == (a, where)
        assert before and after and after in pages[n], (n, loc, after)
        assert status in {"agreement", "difference"}, (n, loc)
        if status == "difference":
            lines.append("| "+" | ".join(cell(v) for v in (n, loc, before, b, after, why))+" |")
            count += 1
    lines.extend(["", f"{count} differences among {len(blind)} independently recorded places. The page audit also lists edits made while comparing the rest of each page."])
    (ROOT/f"{ID}_blind_compare.md").write_text("\n".join(lines)+"\n", encoding="utf-8", newline="\n")
    print(lines[-1])

if __name__ == "__main__":
    compare()
