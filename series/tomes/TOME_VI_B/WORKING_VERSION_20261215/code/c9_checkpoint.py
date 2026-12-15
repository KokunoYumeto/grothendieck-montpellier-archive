#!/usr/bin/env python3
"""Stream one complete C9 checkpoint ZIP, retaining mathematical working evidence.

Optional --ready waits for final edition checks while writing the immutable
stable code portion first; final TeX sources are captured with the matching PDFs. The current records, working notes, outgoing note
and canonical PDF pair are written last. No copied source bundle or split ZIP
is created. The final CRC verification uses the one archive itself.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import time
import zipfile

STATE = Path(__file__).resolve().parents[2]
SKIP = {'.aux', '.bbl', '.blg', '.toc', '.out', '.fls', '.fdb_latexmk',
        '.synctex', '.pyc', '.pyo', '.tmp', '.bak', '.stdout'}
IMAGES = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.ppm', '.pgm', '.tiff', '.bmp'}
PDFS = {'TOME_VI_B/TOME.pdf', 'TOME_VI_B/TOME_WITH_HIS_TEXT.pdf'}


def selected(path):
    rel = path.relative_to(STATE)
    suffix = path.suffix.lower()
    if not path.is_file() or any(x.startswith('.') or x == '__pycache__' for x in rel.parts):
        return False
    if suffix in SKIP or suffix in IMAGES or suffix in {'.zip', '.tar', '.tgz'}:
        return False
    if suffix == '.pdf':
        return rel.as_posix() in PDFS
    if suffix == '.log':
        return rel.as_posix() in {'TOME_VI_B/TOME.log', 'TOME_VI_B/TOME_WITH_HIS_TEXT.log',
                                  'TOME_VI_B/records/pdflatex_compatibility.log'}
    # Gzipped mathematical certificate streams are retained as evidence.
    if suffix == '' and path.read_bytes()[:4] == b'\x7fELF':
        return False
    return True


def late(path):
    rel = path.relative_to(STATE)
    return (len(rel.parts) <= 2 or 'records' in rel.parts or 'work_notes' in rel.parts
            or path.suffix in {'.tex', '.sty', '.bib', '.pdf', '.log'})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--number', type=int, required=True)
    parser.add_argument('--ready', type=Path)
    args = parser.parse_args()
    output = STATE.parent/f'{STATE.name}_checkpoint_{args.number:02d}.zip'
    assert not output.exists(), output
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    manifest = []
    written = set()

    def add(archive, path):
        rel = path.relative_to(STATE).as_posix()
        assert rel not in written
        data_hash = hashlib.sha256()
        count = 0
        with archive.open(STATE.name+'/'+rel, 'w', force_zip64=True) as dest, path.open('rb') as src:
            while chunk := src.read(1024*1024):
                dest.write(chunk)
                data_hash.update(chunk)
                count += len(chunk)
        manifest.append(dict(path=rel, bytes=count, sha256=data_hash.hexdigest()))
        written.add(rel)

    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED,
                         compresslevel=6, allowZip64=True) as archive:
        early = [p for p in sorted(STATE.rglob('*')) if selected(p) and not late(p)]
        for path in early:
            add(archive, path)
        print(json.dumps({'stream_started_utc': started, 'early_members': len(early),
                          'archive': str(output), 'awaiting_final_checks': bool(args.ready)}), flush=True)
        while args.ready and not args.ready.exists():
            time.sleep(1)
        later = [p for p in sorted(STATE.rglob('*')) if selected(p) and p.relative_to(STATE).as_posix() not in written]
        assert all((STATE/p).is_file() for p in PDFS), 'Canonical PDF pair missing'
        note = STATE/f'{STATE.name}_checkpoint_{args.number:02d}_out.md'
        assert note.is_file(), 'Outgoing note missing'
        for path in later:
            add(archive, path)
        assert {x for x in written if x.endswith('.pdf')} == PDFS
        all_tex = {p.relative_to(STATE).as_posix() for p in STATE.rglob('*.tex')}
        assert all_tex <= written, sorted(all_tex-written)
        archive.writestr(STATE.name+'/CHECKPOINT_CONTENTS.json', json.dumps({
            'stream_started_utc': started,
            'stream_finished_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'members': manifest,
        }, indent=2)+'\n')
    with zipfile.ZipFile(output) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(set(archive.namelist()))
    with output.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    print(json.dumps({'archive': str(output), 'bytes': output.stat().st_size,
                      'sha256': digest, 'members': len(manifest)+1,
                      'finished_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}), flush=True)


if __name__ == '__main__':
    main()
