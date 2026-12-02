import csv,re,json
from pathlib import Path
from topology_merge import SRC,OUT,PAGES
D=OUT/'reports';done=set(json.loads((D/'topology_completed.json').read_text()))|{'156-4'}
gloss=list(csv.DictReader((SRC/'terms/GLOSSARY_EN_ARCHIVE.tsv').open(),delimiter='\t'))
rows=[];summary=[]
for j,g in enumerate(gloss,2):
 french=g['french'];simple=re.sub(r'\([^)]*\)','',french);simple=simple.split(':')[0]
 forms=[x.strip() for x in re.split(r'[,;]',simple) if x.strip()]
 if french.startswith('$=$'):forms=['$=$',r'\={m}',r'\bar m',r'\overline{m}',r'\overline{\mathrm{m}}']
 n=0
 for p in PAGES:
  if p['cote'] not in done:continue
  rel=Path(p['cote'])/(p['page']+'.tex');fl=(SRC/'french'/rel).read_text().splitlines();el=(OUT/'english_new'/rel).read_text().splitlines()
  for i,l in enumerate(fl):
   if l.lstrip().startswith('%'):continue
   hits=[]
   for form in forms:
    if form.startswith('½'):pat=re.escape(form)
    else:pat=r'(?<![A-Za-zÀ-ÿ])'+re.escape(form)+r'(?:s|x|e|es)?(?![A-Za-zÀ-ÿ])'
    if re.search(pat,l,re.I):hits.append(form)
   if hits:rows.append([p['page'],i+1,j,french,g['english'],'; '.join(hits),l,el[i] if i<len(el) else '']);n+=1
 summary.append([j,french,g['english'],'; '.join(forms),n])
for name,head,data in [('GLOSSARY_SEARCH',['page','line','glossary row','French term','English term','forms found','French','English'],rows),('GLOSSARY_SEARCH_SUMMARY',['glossary row','French term','English term','forms searched','matched lines'],summary)]:
 with (D/f'topology_{name}.tsv').open('w') as f:w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(data)
print('searched',len(gloss),'glossary entries;',len(rows),'side-by-side occurrences in',done)
