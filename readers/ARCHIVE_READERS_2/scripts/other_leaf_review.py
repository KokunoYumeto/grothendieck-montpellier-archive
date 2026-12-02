import re,csv,json
from pathlib import Path
R=Path('archive_work');O=Path('final_work');cs=set('15 16 53 45 46 48 26 35 97 63 136 120 104 66 71 75 141 143 145 147 150 156-6 162-1 32 36 129'.split());out=[]
leaf=re.compile(r'\\(unsure|deleted|inserted|text|uline|mathrm|operatorname)\{([^{}]*)\}')
for p in csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t'):
 if p['cote'] not in cs:continue
 f=(R/'french'/p['cote']/(p['page']+'.tex')).read_text().splitlines();e=(O/'english_new'/p['cote']/(p['page']+'.tex')).read_text().splitlines()
 for n,(a,b) in enumerate(zip(f,e),1):
  aa=list(leaf.finditer(a));bb=list(leaf.finditer(b))
  if len(aa)!=len(bb):continue
  for x,y in zip(aa,bb):
   if x[1]!=y[1] or x[2]==y[2]:continue
   if re.search(r'\b(has|target|now|Now|representation|Annihilator|first|the|space|spaces|isomorphism|sub)\b',y[2]) and re.search(r'\b(a|un|une|ou|or|Or|mais|but|rep|repr|Ann|prem|lisse|lisses|ss)\b',x[2]):
    out.append([p['page'],n,x[2],y[2],a,b])
(O/'reports/other_leaf_review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print('Candidates',len(out))
for i,r in enumerate(out):print(i,*r[:4],sep=' | ')
