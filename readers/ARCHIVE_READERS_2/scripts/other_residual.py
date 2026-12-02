import re,json,csv
from pathlib import Path
R=Path('archive_work');O=Path('final_work');cs=set('15 16 53 45 46 48 26 35 97 63 136 120 104 66 71 75 141 143 145 147 150 156-6 162-1 32 36 129'.split())
strong=set('le la les une des du dans sur est soit sont cette ces cet avec pour dont tout tous toute toutes comme aussi alors mais donc notre nous leurs leur eux aux celle celui ceux entre vers lorsque puisque seulement ainsi être donne donné donnée donné mêmes quel quelle quelles quels telles tels lequel auquel soient serait auront pourrait peut faut on que qui de un si'.split())
ignore={'de','on','un','si','la','le','des','du','les','est','sur','vers','aux','celle','tels','que'}
rows=[]
for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t'):
 if p['cote'] not in cs:continue
 f=(R/'french'/p['cote']/(p['page']+'.tex')).read_text().splitlines();e=(O/'english_new'/p['cote']/(p['page']+'.tex')).read_text().splitlines()
 for n,(a,b) in enumerate(zip(f,e),1):
  # Names of LaTeX commands and their keys are not prose.
  s=re.sub(r'\\[A-Za-z]+',' ',b.split('%')[0]);words=re.findall('[A-Za-zÀ-ÖØ-öø-ÿ]+',s.lower())
  hits=[w for w in words if w in strong]
  if len(hits)>=3 or any(w not in ignore for w in hits):rows.append({'page':p['page'],'line':n,'hits':hits,'fr':a,'en':b})
(O/'reports/other_residual.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print('Candidates',len(rows))
for r in rows:print(f"{r['page']}:{r['line']} {' '.join(r['hits'])} | {r['en']}")
