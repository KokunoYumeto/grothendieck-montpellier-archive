"""Canonical section anchors and locator evidence for independent page review."""
from pathlib import Path
import csv,re,collections
w=Path('work');e=w/'editorial'
def rows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
aliases={r['leaf_label']:r['planned_section'] for k in ['topos','algebra'] for r in rows(e/f'aliases_{k}.tsv')}
plans=[r for name in ['topos','descent','root','algebra'] for r in rows(e/f'PLAN_{name}.tsv')]
groups=collections.defaultdict(list)
for r in plans:groups[r['section']].append(r['id'])
chapters={}
for f in (e/'chapters').glob('*.tex'):
 for l in re.findall(r'\\label\{(sec:[^}]+)\}',f.read_text()):chapters.setdefault(l,[]).append(f.stem)
rout=[]
for r in rows(w/'READING.tsv'):
 labs=re.findall(r'sec:[a-zA-Z0-9_-]+',r['section_or_why'])
 dest=sorted({k for l in labs for k in [*chapters.get(l,[]),*groups.get(aliases.get(l,l),[])]})
 rout.append((r['cote'],r['page_file'],r['section_or_why'],' '.join(dest),r['what_the_page_does'],r['main_statement']))
with open(e/'audit/PAGE_CROSSWALK.tsv','w') as f:
 t=csv.writer(f,delimiter='\t',lineterminator='\n');t.writerow(['cote','physical_page','published_placement','source_units','reading','statement']);t.writerows(rout)
print('Physical leaf rows',len(rout),'of which with no mapping or explained by textual reason',sum(not r[3] for r in rout))
