import re,json,csv
from pathlib import Path
from motives_patchlib import ROOT,OUT,SRC,P,data,save
PROTECTED={f'13_scan{n:03}' for n in range(14,21)}|{f'12_scan{n:03}' for n in [100,102,119,160,162,164,166,168]}
LEDGER=OUT/'reports/motives_term_edits.json'
rows=json.loads(LEDGER.read_text()) if LEDGER.exists() else []
def change(pg,n,new,rule):
 c=pg.split('_')[0];p=OUT/'reports/motives_drafts'/c/(pg+'.tex')
 ls=p.read_text().splitlines();old=ls[n-1]
 if pg in data.get('pages',{}):old=data['pages'][pg].splitlines()[n-1]
 else:old=data.get('lines',{}).get(f'{pg}:{n}',old)
 if old==new:return
 assert pg not in PROTECTED,pg
 fr=(SRC/'french'/c/(pg+'.tex')).read_text().splitlines()[n-1]
 rows.append({'page':pg,'line':n,'French':fr,'English before':old,'English now':new,'rule':rule})
 if pg in data.get('pages',{}):
  txt=data['pages'][pg];ls=txt.splitlines();ls[n-1]=new;data['pages'][pg]='\n'.join(ls)+('\n' if txt.endswith('\n') else '')
 else:data['lines'][f'{pg}:{n}']=new
 save();LEDGER.write_text(json.dumps(rows,ensure_ascii=False,indent=2))

def textcase(m,word):return word.capitalize() if m.group()[0].isupper() else word
RULES=[
 (r'\bfibres\b','fibers','GLOSSARY_EN_ARCHIVE row 1; American spelling'),
 (r'\bfibre\b','fiber','GLOSSARY_EN_ARCHIVE rows 1,43; American spelling'),
 (r'\bfibred\b','fibered','GLOSSARY_EN_ARCHIVE row 2'),
 (r'\bneighbourhoods\b','neighborhoods','GLOSSARY_EN_ARCHIVE row 3'),
 (r'\bneighbourhood\b','neighborhood','GLOSSARY_EN_ARCHIVE row 3'),
 (r'\bnormalisation\b','normalization','GLOSSARY_EN_ARCHIVE row 5'),
 (r'\brealisation\b','realization','GLOSSARY_EN_ARCHIVE row 53'),
 (r'\bfiltering\b','filtered','GLOSSARY_EN_ARCHIVE row 42; family B'),
 (r'\btoposes\b','topoi','GLOSSARY_EN_ARCHIVE row 34'),
 (r'\bsemi-simple\b','semisimple','Chosen term: semi-simple -> semisimple'),
 (r'\bsemi-simplicity\b','semisimplicity','Chosen term: semi-simplicité -> semisimplicity'),
 (r'\bnon-degenerate\b','nondegenerate','Chosen term: non dégénéré -> nondegenerate'),
 (r'\bnon-degeneracy\b','nondegeneracy','Chosen term: non dégénérescence -> nondegeneracy'),
 (r'\bif and only if\b','iff','GLOSSARY_EN_ARCHIVE row 8; one edition form iff'),
 (r'\bHodge pre-structures\b','pre-Hodge structures','Chosen term: préstructure de Hodge -> pre-Hodge structure'),
 (r'\bHodge pre-structure\b','pre-Hodge structure','Chosen term: préstructure de Hodge -> pre-Hodge structure'),
 (r'\bHodge prestructures\b','pre-Hodge structures','Chosen term: préstructure de Hodge -> pre-Hodge structure'),
 (r'\bHodge prestructure\b','pre-Hodge structure','Chosen term: préstructure de Hodge -> pre-Hodge structure'),
 (r'\bExposé\b','Exposition','Chosen term: Exposé -> Exposition'),
 (r'\bExp\.','Exposition','Chosen term: Exposé / Exp. -> Exposition'),
 (r'\bWhich was to be proved\.','q.e.d.','GLOSSARY_EN_ARCHIVE row 20; C.Q.F.D. -> q.e.d.'),
 (r'\bN\.B\.','NB','GLOSSARY_EN_ARCHIVE row 21'),
]
if __name__=='__main__':
 for p in sorted((OUT/'reports/motives_drafts').rglob('*.tex')):
  pg=p.stem
  if pg in PROTECTED:continue
  for n,old in enumerate(p.read_text().splitlines(),1):
   new=old;rr=[]
   for pat,rep,rule in RULES:
    t=re.sub(pat,lambda m:textcase(m,rep) if rep not in ('q.e.d.','NB','pre-Hodge structure','pre-Hodge structures') else rep,new,flags=re.I)
    if t!=new:rr.append(rule);new=t
   if r'\uline{semi}-\uline{simple}' in new:
    new=new.replace(r'\uline{semi}-\uline{simple}',r'\uline{semi}\uline{simple}');rr.append('Chosen term semisimple; underline containers retained')
   if pg.startswith('10_') and r'\deleted{Lecture}' in new:
    new=new.replace(r'\deleted{Lecture}',r'\deleted{Exposition}');rr.append('Chosen term: Exposé -> Exposition')
   if new!=old:change(pg,n,new,'; '.join(dict.fromkeys(rr)))
 print('term edit rows',len(rows))
