#!/usr/bin/env python3
"""Audit and render independent PDF jobs in separate processes."""
from pathlib import Path
import argparse,concurrent.futures,json
from audit_pdfs import audit
from render_review import render

def run(job):
    pdf,output,review,before,sources=job
    result=audit(pdf,output,'final')
    rendered=render(pdf,output,review,before,repaired_sources=sources)
    return {'pdf':pdf.name,'pages':result['pages'],'over2':result['over_2pt'],
            'missing':result['missing_characters'],'unlinked':len(result['unlinked_expected_marks']),
            'review_pages':rendered['review_pages'],'sha256':result['pdf_sha256']}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--pdf-dir',type=Path,required=True);p.add_argument('--audit',type=Path,required=True)
    p.add_argument('--review',type=Path,required=True);p.add_argument('--before',type=Path)
    p.add_argument('--book',action='append');p.add_argument('--source',action='append',default=[])
    p.add_argument('--jobs',type=int,default=3);a=p.parse_args()
    files=[f for f in sorted(a.pdf_dir.glob('*.pdf')) if not a.book or f.stem.split('_')[0] in a.book]
    jobs=[(f,a.audit,a.review,a.before,a.source) for f in files]
    with concurrent.futures.ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for result in pool.map(run,jobs):print(json.dumps(result),flush=True)

if __name__=='__main__':main()
