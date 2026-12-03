#!/usr/bin/env python3
"""Refresh physical-bounds and grayscale evidence only for changed PDF bytes."""
from pathlib import Path
import concurrent.futures
import hashlib
import json

from audit_pdf_bounds import audit as bounds
from audit_reading_colors import audit as colors

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(job):
    kind, path = job
    return kind, path, (bounds(path) if kind == 'bounds' else colors(path))


def main():
    paths = list(sorted((ROOT/'books').glob('*.pdf'))) + list(sorted((ROOT/'SAMPLE').glob('*.pdf')))
    assert len(paths) == 32
    bounds_path = ROOT/'reports/bounds_final/SUMMARY.json'
    color_path = ROOT/'reports/READING_COLORS_FINAL.json'
    previous_bounds = {(r['group'], r['pdf']): r for r in json.loads(bounds_path.read_text())}
    # The sample and Book I deliberately have identical basenames. Bind by
    # actual PDF hash and use the directory/name pair for current output keys.
    previous_colors = {r['pdf_sha256']: r for r in json.loads(color_path.read_text())}
    new_bounds, new_colors, jobs, records = {}, {}, [], []
    previous_hashes = {'bounds': sha(bounds_path), 'colors': sha(color_path)}
    for path in paths:
        digest = sha(path)
        key = (path.parent.name, path.name)
        old = previous_bounds.get(key)
        if old and old['pdf_sha256'] == digest:
            new_bounds[key] = old
            records.append({'kind':'bounds','pdf':str(path.relative_to(ROOT)), 'method':'unchanged exact PDF hash'})
        else:
            jobs.append(('bounds',path))
        if path.stem.endswith(('_reading','_lecture')):
            old = previous_colors.get(digest)
            if old and old['pdf_sha256'] == digest:
                old = dict(old, group=path.parent.name)
                new_colors[key] = old
                records.append({'kind':'colors','pdf':str(path.relative_to(ROOT)), 'method':'unchanged exact PDF hash'})
            else:
                jobs.append(('colors',path))
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:
        for kind, path, result in pool.map(check, jobs):
            records.append({'kind':kind,'pdf':str(path.relative_to(ROOT)),'method':'fresh full-PDF audit','pass':result['pass']})
            if kind == 'bounds':
                result['group'] = path.parent.name
                new_bounds[(path.parent.name,path.name)] = result
                (bounds_path.parent/(path.parent.name+'__'+path.stem+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
            else:
                result['group'] = path.parent.name
                new_colors[(path.parent.name,path.name)] = result
            print(json.dumps({'kind':kind,'pdf':path.name,'pass':result['pass']}),flush=True)
    bounds_result = [new_bounds[(p.parent.name,p.name)] for p in paths]
    color_result = [new_colors[(p.parent.name,p.name)] for p in paths if p.stem.endswith(('_reading','_lecture'))]
    assert len(bounds_result)==32 and len(color_result)==16
    passed = all(r['pass'] for r in bounds_result+color_result)
    bounds_path.write_text(json.dumps(bounds_result,ensure_ascii=False,indent=2)+'\n')
    color_path.write_text(json.dumps(color_result,ensure_ascii=False,indent=2)+'\n')
    (ROOT/'reports/FINAL_PDF_BOUNDS_COLOR_REFRESH.json').write_text(json.dumps({
        'pass':passed, 'previous_summary_sha256':previous_hashes,
        'audit_code_sha256':{name:sha(ROOT/'scripts'/name) for name in ['audit_pdf_bounds.py','audit_reading_colors.py']},
        'bounds_pdfs':32,'reading_color_pdfs':16,'fresh_audits':len(jobs),'records':records},indent=2)+'\n')
    print(json.dumps({'pass':passed,'fresh_audits':len(jobs)}))
    if not passed:raise SystemExit(1)


if __name__=='__main__':main()
