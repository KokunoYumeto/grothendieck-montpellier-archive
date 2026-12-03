#!/usr/bin/env python3
"""Carry only the seven supplied French revision hunks into five English pages.
Requires the original ARCHIVE_EDITION_1 input; writes only changed page files.
No mathematical statement is re-proved by this operation.
"""
from pathlib import Path
import argparse,csv,difflib,hashlib,json

def carry(source:Path,output:Path,work:Path|None=None):
 h=list(csv.DictReader((source/'records/HUNKS.tsv').open(),delimiter='\t',quoting=csv.QUOTE_NONE))
 assert len(h)==7
 records=[];proof=[]
 replacements={
 ('156-5_scan045','1'):[(r'\inserted{\unsure{Let us make explicit} in fact}',r'\inserted{Let us make a fact explicit}')],
 ('156-5_scan045','2'):[(r'\unsure{same}','same')],
 ('156-5_scan045','3'):[(r'J\unsure{\mathbin{\text{---}}|\longrightarrow}I',r'J\longrightarrow I')],
 ('156-5_scan046','1'):[(r'X\cap\unsure{U|u|n}',r'X\cap U'),(r'X_{\unsure{u|n|U}}',r'X_u'),(r'\unsure{\subset|=}',r'\subset')],
 ('156-5_scan047','1'):[(r"\setminus{\unsure{U|u|n}}'",r"\setminus U'"),(r'\unsure{same}','same')],
 ('156-5_scan048','1'):[(r'\mid\unsure{U|u|n}',r'\mid U'),(r'U=\unsure{T|\mathcal{T}}\setminus S',r'U=T\setminus S')],
 ('156-5_scan049','1'):[(r'A\subset \unsure{U|u|n}',r'A\subset U')]
 }
 kinds={
 ('156-5_scan045','1'):'Resolved inserted prose; remove resolved doubt and translate un fait as a fact.',
 ('156-5_scan045','2'):'Resolved verbal sign: overlined m means same under TRANSLATION_RULES; remove the now-resolved English doubt.',
 ('156-5_scan045','3'):'Resolved arrow alternative: preserve the now-unqualified long right arrow.',
 ('156-5_scan046','1'):'Resolved three mathematical alternatives (U, subscript u, subset sign) inside retained deletion.',
 ('156-5_scan047','1'):'Resolved U and verbal same; remove only their obsolete doubt wrappers.',
 ('156-5_scan048','1'):'Resolved U and T; merge eight source lines to one as in the current French, retaining every display row and English word.',
 ('156-5_scan049','1'):'Resolved U; French change from equality shorthand to overlined m still translates as same, so the existing English word is retained.'
 }
 bypage={}
 for r in h:bypage.setdefault(r['page'],[]).append(r)
 for page,rs in bypage.items():
  c=page.split('_')[0];p=source/'pages/en'/c/(page+'.tex');old=p.read_text();lines=old.splitlines(keepends=True)
  for r in reversed(rs):
   a,b=map(int,r['English lines'].split('-'));before=''.join(lines[a-1:b]).rstrip('\n')
   # HUNKS.tsv encodes source line boundaries with literal ' / '.
   expected=r['the English now standing there'].replace(' / ','\n')
   assert before==expected,(page,r['hunk'],'hunk/source mismatch')
   now=before
   for x,y in replacements[(page,r['hunk'])]:
    assert now.count(x)==1,(page,r['hunk'],x,now.count(x));now=now.replace(x,y,1)
   if page=='156-5_scan048':now=' '.join(now.splitlines())
   lines[a-1:b]=[now+'\n']
   records.append([page,r['hunk'],before,now,kinds[(page,r['hunk'])]])
  new=''.join(lines)
  fr=(source/'pages/fr'/c/(page+'.tex')).read_text()
  assert len(new.splitlines())==len(fr.splitlines()),(page,'line mismatch')
  # Check the only changed original English line intervals are listed hunks.
  allowed=set()
  for r in rs:
   a,b=map(int,r['English lines'].split('-'));allowed.update(range(a-1,b))
  for tag,a,b,c1,d in difflib.SequenceMatcher(a=old.splitlines(),b=new.splitlines(),autojunk=False).get_opcodes():
   if tag!='equal':assert set(range(a,b))<=allowed,(page,tag,a,b)
  for dest in [output/'pages_changed/en'/page.split('_')[0]]+([work/'en'/page.split('_')[0]] if work else []):
   dest.mkdir(parents=True,exist_ok=True);(dest/(page+'.tex')).write_text(new)
  proof.append({'page':page,'before_sha256':hashlib.sha256(old.encode()).hexdigest(),'after_sha256':hashlib.sha256(new.encode()).hexdigest(),'french_lines':len(fr.splitlines()),'english_lines':len(new.splitlines()),'only_supplied_hunks_changed':True})
 records.sort(key=lambda r:(r[0],int(r[1])))
 output.mkdir(parents=True,exist_ok=True)
 with (output/'CHANGES_EN.tsv').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['page','hunk','the English before','the English now','the kind of change']);w.writerows(records)
 (output/'reports').mkdir(exist_ok=True)
 (output/'reports/ENGLISH_CARRY_VALIDATION.json').write_text(json.dumps(proof,indent=2)+'\n')
 print('Changed pages:',len(proof),'recorded hunks:',len(records),'all line-aligned; untouched lines preserved')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--work-pages',type=Path);a=ap.parse_args();carry(a.source,a.output,a.work_pages)
