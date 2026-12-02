import sys,json,csv,collections
from pathlib import Path
sys.path.insert(0,str(Path('/workspace/scratch/11746215f628/archive_work/tools')))
import check_pages as c
R=Path('/workspace/scratch/11746215f628/archive_work');O=R.parent/'final_work'
cotes=set('15 16 53 45 46 48 26 35 97 63 136 120 104 66 71 75 141 143 145 147 150 156-6 162-1 32 36 129'.split())
rows=[];fails={}
for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t'):
 if p['cote'] not in cotes:continue
 f=R/'french'/p['cote']/(p['page']+'.tex');e=O/'english_new'/p['cote']/(p['page']+'.tex')
 fr,en=f.read_text(),e.read_text();b=c.compare(fr,en)
 nl=len(fr.split('\n'))!=len(en.split('\n'))
 ctrl=[ord(x) for x in en if ord(x)<32 and x not in '\n\t']
 if nl:b.append(('lines',str((len(fr.split('\n')),len(en.split('\n'))))))
 if ctrl:b.append(('control characters',str(ctrl)))
 if b:fails[p['page']]=b
 rows.append([p['page'],'OK' if not b else '; '.join(x[0] for x in b),' | '.join(x[1] for x in b),str(len(fr.split('\n'))),str(len(en.split('\n')))])
with (O/'reports/other_checks.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['page','result','detail','fr_lines','en_lines']);w.writerows(rows)
(O/'reports/other_check_fails.json').write_text(json.dumps(fails,ensure_ascii=False,indent=2))
print('Checked',len(rows),'Failed',len(fails),collections.Counter(x for b in fails.values() for x,d in b))
for p,b in fails.items(): print(p,'; '.join(x+': '+d for x,d in b))
