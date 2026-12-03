#!/usr/bin/env python3
"""Join the cote-level before/after compiler evidence without conflating layout."""
from pathlib import Path
import csv,collections
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    rows=list(csv.DictReader((ROOT/'reports'/name).open(),delimiter='\t'))
    return {(r['cote'],r['language'],r['form']):r for r in rows}
before=read('standard_before.tsv');after=read('standard_after.tsv')
if set(before)!=set(after) or len(before)!=128:
    raise RuntimeError('Expected the same complete32cotes×2languages×2forms before and after')
rows=[]
for key in sorted(before,key=lambda k:([int(v) for v in k[0].split('-')],k[1],k[2])):
    b,a=before[key],after[key]
    rows.append({'cote':key[0],'language':key[1],'form':key[2],'source_pages':a['pages'],
        'before_compile':b['result'],'after_compile':a['result'],
        'before_first_failure':b['last_source'] if b['result']!='pass' else '',
        'after_first_failure':a['last_source'] if a['result']!='pass' else '',
        'before_errors':b['errors'],'after_errors':a['errors'],
        'before_overfull_gt2':b['overfull_gt2'],'after_overfull_gt2':a['overfull_gt2'],
        'before_missing_characters':b['missing_characters'],'after_missing_characters':a['missing_characters'],
        'after_source_sha256':a['source_hash'],'after_style_sha256':a['style_hash'],
        'before_log':b['log'],'after_log':a['log']})
with (ROOT/'STANDARD_TESTS.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print('128 cote tests:',dict(collections.Counter(r['before_compile'] for r in rows)),'before;',dict(collections.Counter(r['after_compile'] for r in rows)),'after')
