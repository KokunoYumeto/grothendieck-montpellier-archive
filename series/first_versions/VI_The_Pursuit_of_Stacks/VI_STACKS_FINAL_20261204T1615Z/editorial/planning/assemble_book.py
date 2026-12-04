"""Build the single source from the reader-authored units, in the edition order."""
from pathlib import Path
import csv,re,sys,collections
from copy import deepcopy
work=Path('work')
ed=work/'editorial'
dest=Path(sys.argv[1]) if len(sys.argv)>1 else work
dest.mkdir(exist_ok=True)
def recs(p):
 with p.open() as f: return list(csv.DictReader(f,delimiter='\t'))
def table(p,names,rs):
 with p.open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(names);w.writerows(rs)
def texts(path):return path.read_text() if path.exists() else ''
def optional(key):return texts(ed/'planning'/key)
outline=(ed/'planning/outline.py').read_text()
env={}
exec(outline[:outline.index('ordered_sections=')],env)
items=env['material']
chapters=env['chapter']
sections=collections.defaultdict(list)
seen=set()
grouped=collections.defaultdict(list)
for cn,ordinal,scan,id,who,r in items:
 lab=r[2]
 if lab not in seen:
  seen.add(lab);sections[cn].append(lab)
 grouped[lab].append((id,who,r))
vols=list(csv.DictReader((ed/'planning/volume_topics.tsv').open(),delimiter='\t'))
def source_section(path):
 if not path.exists():
  if dest==work:raise ValueError('Missing chapter: '+str(path))
  return ''
 return path.read_text()
body=[]
allids=[]
for cn in range(1,8):
 body.append(r'\chapter{'+chapters[f'VI.{cn}']+'}\n')
 for lab in sections[cn]:
  arcs=grouped[lab]
  # Begin each mathematical section with the source unit that bears its heading.
  subs=[]
  for id,who,r in arcs:
   p=ed/'chapters'/(id+'.tex')
   x=source_section(p)
   subs.append((id,x))
  subs.sort(key=lambda it:0 if re.search(r'\\section\{[^\n]+?\\label\{'+re.escape(lab)+r'\}',it[1]) else 1)
  for id,x in subs:body.append('% '+id+'\n'+x);allids.append(id)
  if lab=='sec:filteredindices':
   for v in vols:
    if v['section']!='sec:filteredindices':body.append(source_section(ed/'chapters'/(v['section'][4:]+'.tex')))
    sr=ed/'volume-supplements/rows.tsv'
    for rr in (recs(sr) if sr.exists() else []):
     if rr['section']==v['section']:body.append(source_section(ed/'volume-supplements'/(rr['id']+'.tex')))
body='\n\n'.join(body)
passages=[]
for f in (ed/'records-by-author/R-passages.tsv',ed/'HIS_algebra.tsv',ed/'HIS_descent.tsv'):passages+=recs(f)
for f in sorted((ed/'records-by-author').glob('T[0-9][0-9].tsv')):
 for r in recs(f):
  if r['kind']!='PASSAGE':continue
  m=re.search(r'(\d+(?:-\d+)?)/(\d+), lines (\d+)[–-](\d+)',r['source_or_locator']);cot,n,a,b=m.groups()
  passages.append(dict(id=r['id'],cote=cot,page_file=f'{cot}_scan{n}.tex',first_line=a,last_line=b,why=r['checked_statement']))
porder={v:i for i,v in enumerate(re.findall(r'\\hispassage\{([^}]+)\}',body))}
passages.sort(key=lambda r:porder.get(r['id'],1e9))
fields='id cote page_file first_line last_line why'.split()
table(dest/'HIS_PASSAGES.tsv',fields,[[r[c] for c in fields] for r in passages])
preamble=optional('preamble.tex')
preface=optional('preface.tex') or r'\frontmatter\chapter*{The Pursuit of Stacks}'
findings=optional('findings.tex') or ''
back=optional('field-context.tex')+'\n'+optional('back-intro.tex')
bib=texts(dest/'bibliography.tex') or texts(work/'bibliography.tex')
post=preamble+'\n'+r'\begin{document}'+'\n'+preface+'\n'+findings+'\n'+optional('reader-guide.tex')+'\n'+r'\mainmatter'+'\n'+body+'\n'+r'\backmatter'+'\n'+back+'\n'+bib+'\n'+r'\end{document}'+'\n'
(dest/'POST.tex').write_text(post)
(dest/'POST_WITH_HIS_TEXT.tex').write_text('\\PassOptionsToPackage{on}{hislayer}\n\\input{POST}\n')
if dest!=work:
 import shutil
 for p in work.glob('*.sty'):shutil.copy(p,dest/p.name)
print(len(allids),'units,',len(porder),'passage calls,',len(passages),'passage rows;',len(post.split()),'source words')
