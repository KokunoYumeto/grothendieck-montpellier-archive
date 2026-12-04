"""Package the finished book, verify all bytes and compare previous snapshots.

Run in the project workspace with the unpacked input in source/. This is
separate from the timed checkpoint job and never overwrites an existing ZIP.
"""
import csv
import hashlib
import os
import tempfile
import zipfile
from pathlib import Path

work = Path("work")
target = Path("archives/HEXAGON_SERIES_VI_STACKS_FINAL.zip")
if target.exists():
    raise FileExistsError(target)
with Path("source/MANIFEST.tsv").open() as handle:
    source_digests = {r["sha256 (16)"] for r in csv.DictReader(handle, delimiter="\t")}
excluded = {"his", "source", "upload", "descent-literature", "__pycache__"}
suffixes = {".tmp", ".pending", ".zip", ".pyc", ".out", ".toc", ".aux", ".bbl", ".blg", ".fls", ".synctex", ".gz"}
with tempfile.TemporaryDirectory(dir=target.parent) as stage:
    dest = Path(stage) / target.name
    with zipfile.ZipFile(dest, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(work.rglob("*")):
            rel = path.relative_to(work)
            if not path.is_file() or excluded.intersection(rel.parts) or path.suffix in suffixes or rel.name == "COMPLETED":
                continue
            data = path.read_bytes()
            if hashlib.sha256(data).hexdigest()[:16] in source_digests:
                continue
            z.writestr(rel.as_posix(), data)
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None
        names = set(z.namelist())
        assert len(names) == len(z.namelist())
        required = """POST.tex POST.bib POST.pdf POST_WITH_HIS_TEXT.tex POST_WITH_HIS_TEXT.pdf
                      hislayer.sty archive.sty archive-portable.sty book-characters.sty READING.tsv IDEAS.tsv
                      RESULTS_CITED.tsv LITERATURE.tsv FIELD.tsv OUTLINE.md HIS_PASSAGES.tsv READING_FLAGS.tsv
                      SOURCES.tsv TO_POST.tsv NEW_FINDINGS.md PLACEMENT.md README.md CHECK_EVENTS.tsv
                      OPEN_DECISIONS.md POST.log POST_WITH_HIS_TEXT.log""".split()
        assert set(required) <= names, set(required) - names
        assert len([n for n in names if n.startswith("READING/") and n.endswith(".md")]) == 37
        for checkpoint in sorted(target.parent.glob("*_checkpoint_*.zip")):
            with zipfile.ZipFile(checkpoint) as previous:
                assert set(previous.namelist()) <= names, set(previous.namelist()) - names
        for entry in z.infolist():
            data = z.read(entry)
            assert hashlib.sha256(data).hexdigest()[:16] not in source_digests
            assert data == (work / entry.filename).read_bytes()
            assert not set(Path(entry.filename).parts).intersection(excluded)
    os.link(dest, target)
print(f"{target}, {len(names)} files, {target.stat().st_size:,} bytes")
print("SHA-256", hashlib.sha256(target.read_bytes()).hexdigest())
