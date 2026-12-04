#!/usr/bin/env python3
"""Join human/model-authored page records without generating semantic content."""
import csv,pathlib,json
root=pathlib.Path(__file__).resolve().parents[1];package=root.parent/'HEXAGON_SERIES_W_CAMP'
with (package/'map/MAP_BOOK_W.tsv').open() as f:
 order=list(dict.fromkeys(r['cote'] for r in csv.DictReader(f,delimiter='\t')))
rank={c:i for i,c in enumerate(order)}
reading=[];flags=[]
for p in (root/'records').glob('READING_*.tsv'):
 with p.open() as f:reading.extend(csv.DictReader(f,delimiter='\t'))
for p in (root/'records').glob('FLAGS_*.tsv'):
 with p.open() as f:
  for r in csv.DictReader(f,delimiter='\t'):
   if 'certainty' in r:r['confidence']=r.pop('certainty')
   flags.append(r)
reading.sort(key=lambda r:(rank.get(r['cote'],999),r['page_file']))
flags.sort(key=lambda r:(rank.get(r['cote'],999),r['page_file'],r['line']))
for name,rows,head in [('READING.tsv',reading,['cote','page_file','what_the_page_does','main_statement','section_or_why']),('READING_FLAGS.tsv',flags,['cote','page_file','line','transcription','likely_reading','why','confidence'])]:
 with (root/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=head,delimiter='\t');w.writeheader();w.writerows(rows)
expected={(p.parent.name,p.name) for p in (package/'his_french').glob('*/*.tex')}
keys=[(r['cote'],r['page_file']) for r in reading]
assert len(keys)==len(set(keys)), 'Duplicate page rows'
assert set(keys)<=expected,'Rows without supplied page'
assert all(all(r[k].strip() for k in ['cote','page_file','what_the_page_does','main_statement','section_or_why']) for r in reading),'Empty page field'
report={'supplied_pages':len(expected),'authored_page_rows':len(reading),'cotes_with_rows':len(set(r['cote'] for r in reading)),'flags':len(flags),'missing':sorted(expected-set(keys))}
(root/'audit/PAGE_COVERAGE.json').write_text(json.dumps(report,indent=2))
print({k:v for k,v in report.items() if k!='missing'})
