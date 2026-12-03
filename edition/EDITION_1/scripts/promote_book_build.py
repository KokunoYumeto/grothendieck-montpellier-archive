#!/usr/bin/env python3
"""Copy a settled build into the delivery while merging per-form ledgers."""
from pathlib import Path
import argparse,csv,shutil

def rows(path):
    if not path.exists():return []
    with path.open(encoding='utf-8',newline='') as h:return list(csv.DictReader(h,delimiter='\t'))

def merge(source,dest,keys,books=None):
    incoming=rows(source)
    if books:
        incoming=[r for r in incoming if r['book'].split('_')[0] in books]
    if not incoming:return
    data={tuple(row[k] for k in keys):row for row in rows(dest)}
    data.update({tuple(row[k] for k in keys):row for row in incoming})
    with dest.open('w',encoding='utf-8',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(incoming[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data[k] for k in sorted(data))

p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('destination',type=Path);p.add_argument('--book',action='append');a=p.parse_args()
all_compile_rows=rows(a.source/'reports/COMPILE.tsv')
compile_rows=[r for r in all_compile_rows if not a.book or r['book'].split('_')[0] in a.book]
assert compile_rows and all(r['ok']=='True' and r['references_settled']=='True' for r in compile_rows),'Unsettled build'
all_stems={r['book'] for r in all_compile_rows}; selected_stems={r['book'] for r in compile_rows}
def selected(name):
    owners=[stem for stem in all_stems if name.startswith(stem+'.') or name.startswith(stem+'_')]
    return not owners or any(stem in selected_stems for stem in owners)
a.destination.mkdir(parents=True,exist_ok=True);(a.destination/'reports').mkdir(exist_ok=True)
for f in a.source.iterdir():
    if f.is_file() and selected(f.name):shutil.copyfile(f,a.destination/f.name)
for f in (a.source/'reports').iterdir():
    if not f.is_file() or not selected(f.name) or f.name in ['COMPILE.tsv','PAGE_COVERAGE.tsv']:continue
    shutil.copyfile(f,a.destination/'reports'/f.name)
merge(a.source/'reports/COMPILE.tsv',a.destination/'reports/COMPILE.tsv',['book'],a.book)
merge(a.source/'reports/PAGE_COVERAGE.tsv',a.destination/'reports/PAGE_COVERAGE.tsv',['book','edition','page'],a.book)
print('Promoted '+str(len(compile_rows))+' settled forms')
