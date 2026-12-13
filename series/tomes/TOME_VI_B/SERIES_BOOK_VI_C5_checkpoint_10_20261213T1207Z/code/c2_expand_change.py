from c2_31 import *
D=B/'records/C2_RESTRICTION';D.mkdir(exist_ok=True)
inv=read(B/'INVENTORY.tsv')
a=read('input/B/index/ENTRIES_TOME.tsv')
pending={r['source_id']:r['row_id']for r in inv if r['source']=='index' and not r['status']}
for v in a:
 if v['source']!='SA32' or v['eid']not in pending:continue
 try:q=json.loads(v['text'].strip().rstrip(','))
 except ValueError:continue
 if q.get('cote')!='157-2': continue
 if any(j in range(178,195) for j in q.get('scans',[])):
  print(pending[v['eid']],v['eid'],q['scans'][:2],q['statement'][:390])
