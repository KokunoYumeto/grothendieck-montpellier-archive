from pathlib import Path
import sys,csv
wd=Path(__file__).resolve().parent
with open('b/INVENTORY.tsv') as f:
 ix={r['source_id']:int(r['row_id'][2:]) for r in csv.DictReader(f,delimiter='\t') if r['source']=='index' and r['source_id'].startswith('E:FINMON:') and not r['status']}
selection={694,709,737,770,796,802,807,844,880,904,907,942,958,961,1000,1004,1005,1016,1033,1034,1204}
rows=[]
with open('input/B/index/ENTRIES_TOME.tsv') as f:
 for r in csv.DictReader(f,delimiter='\t'):
  n=ix.get(r['eid'])
  if n in selection:
   s=r['text']
   assert s.startswith(r'\begin') and r'\begin{proof}' not in s
   rows.append('B-%05d\t%s\n%s'%(n,r['eid'],s))
assert len(rows)==len(selection)
(wd/'STATEMENTS.txt').write_text('\n\n'.join(rows)+'\n')
