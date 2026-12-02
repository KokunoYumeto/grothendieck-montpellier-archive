#!/usr/bin/env python3
"""Package the complete generated deliverables without original attachments/cache."""
from __future__ import annotations
import argparse, csv, hashlib, json, pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP_DIRS = {'.tex-runtime', '__pycache__', '.git'}
SKIP_SUFFIXES = {'.aux', '.out', '.toc', '.pyc', '.synctex', '.fls', '.fdb_latexmk'}

def included(path):
    rel = path.relative_to(ROOT)
    if any(part in SKIP_DIRS for part in rel.parts): return False
    if path.suffix in SKIP_SUFFIXES or path.suffix == '.zip': return False
    # Final, baseline and early logs are already kept in logs/; omit duplicate
    # working-directory logs while preserving every diagnostic in logs/review.
    if len(rel.parts) == 1 and path.suffix == '.log': return False
    if path.name.startswith('.') or path.name.endswith(('.tmp', '.bak')): return False
    return path.is_file()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--output', type=pathlib.Path, required=True); ap.add_argument('--checkpoint', action='store_true'); args = ap.parse_args()
    target = args.output.resolve()
    if target.exists(): raise SystemExit('Refusing to overwrite an existing archive: '+str(target))
    if not args.checkpoint:
        audit = json.loads((ROOT/'qa/package_audit.json').read_text())
        if audit['errors'] or audit['review_notes']: raise SystemExit('Final audit is not clean')
        required = ['README.md','TYPESETTING.md','CHANGES_EN.tsv','TERMS_CHANGED.tsv','TERMS_ADDED.tsv','REPORT.tsv','REPORT_EXCEPTIONS.md','CHECK_EVENTS.tsv','OPEN_DECISIONS.md','SUSPECT_READINGS.tsv','EN_WRITTEN_HERE.tsv']
        missing = [x for x in required if not (ROOT/x).is_file()]
        if missing: raise SystemExit('Missing required reports: '+', '.join(missing))
        if len(list(ROOT.glob('*.pdf')))!=36 or len(list(ROOT.glob('*_master.tex')))!=18: raise SystemExit('Wrong PDF/master count')
        with (ROOT/'qa/VISUAL_INSPECTION_SUMMARY.tsv').open(newline='') as f:
            inspected = list(csv.DictReader(f, delimiter='\t'))
        if len(inspected)!=36 or any(int(r['inspected count'])==0 for r in inspected): raise SystemExit('Visual signoff is incomplete')
        with (ROOT/'qa/source_mark_audit/MARK_AUDIT_DIFFERENCES.tsv').open(newline='') as f:
            differences = list(csv.DictReader(f, delimiter='\t'))
        if differences: raise SystemExit('Source/PDF mark reconciliation is incomplete')
        with (ROOT/'qa/SCALE_SUMMARY.tsv').open(newline='') as f:
            scale_rows = list(csv.DictReader(f, delimiter='\t'))
        if any(float(r['scale factor'])<.70 for r in scale_rows): raise SystemExit('A resize falls below the requested floor')
    files = sorted(p for p in ROOT.rglob('*') if included(p) and p.name!='PACKAGE_MANIFEST.tsv')
    if not args.checkpoint:
        final_names = {p.relative_to(ROOT).as_posix() for p in files}|{'PACKAGE_MANIFEST.tsv'}
        for checkpoint in sorted(ROOT.parent.glob('ARCHIVE_READERS_4_checkpoint_*.zip')):
            with zipfile.ZipFile(checkpoint) as z: previous_names = set(z.namelist())
            missing = previous_names-final_names
            if missing: raise SystemExit('Files from '+checkpoint.name+' missing from final: '+', '.join(sorted(missing)))
    # Read each included file once, so a checkpoint's hash and ZIP member always
    # refer to the same bytes even if a later review output is being written.
    captured = {p: p.read_bytes() for p in files}
    manifest = ROOT/'PACKAGE_MANIFEST.tsv'
    with manifest.open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t'); w.writerow(['file','bytes','SHA256'])
        for p in files:
            data = captured[p]; w.writerow([p.relative_to(ROOT).as_posix(), len(data), hashlib.sha256(data).hexdigest()])
    files.append(manifest)
    captured[manifest] = manifest.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(files): z.writestr(p.relative_to(ROOT).as_posix(),captured[p])
    with zipfile.ZipFile(target) as z:
        bad = z.testzip()
        if bad: raise SystemExit('CRC check failed: '+bad)
        names = z.namelist()
        if any(n.endswith('.zip') for n in names): raise SystemExit('Nested ZIP found')
        pdfs = [n for n in names if '/' not in n and n.endswith('.pdf')]
        masters = [n for n in names if n.endswith('_master.tex')]
        english = [n for n in names if n.startswith('english_new/') and n.endswith('.tex')]
    print(json.dumps({'archive':str(target),'files':len(files),'bytes':target.stat().st_size,'SHA256':hashlib.sha256(target.read_bytes()).hexdigest(),'PDFs':len(pdfs),'masters':len(masters),'English pages':len(english),'CRC':'all members verified'},indent=2))

if __name__ == '__main__': main()
