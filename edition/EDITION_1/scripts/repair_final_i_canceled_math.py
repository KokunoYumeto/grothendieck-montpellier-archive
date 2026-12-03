#!/usr/bin/env python3
"""Prepare/commit narrowly boxed full-content repairs, retaining every payload byte."""
from pathlib import Path
import argparse,csv,difflib,hashlib,json,re
BASE=Path(__file__).resolve().parents[2];ED=BASE/'edition'
p=argparse.ArgumentParser();p.add_argument('--commit',action='store_true');a=p.parse_args()
trial=BASE/'work/final_i_atomized_pages';changes=[];records=[]
for lang in ('fr','en'):
 for page in ('36_scan081','34_scan154'):
  rel=Path(lang)/page.split('_')[0]/(page+'.tex');src=BASE/'work/pages'/rel;before=src.read_text();after=before
  if page=='36_scan081':
   cases=re.findall(r'\\begin\{cases\}.*?\\end\{cases\}',after,re.S);assert len(cases)==1
   lims=[x for x in re.findall(r'\\begin\{aligned\}.*?\\end\{aligned\}',after,re.S)if r'\varinjlim' in x];assert len(lims)==1
   targets=cases+lims
   why='Atomize the existing canceled cases system and two-row limit system into single natural-size math boxes. Exact-current full-book no-strike controls exposed state-dependent Lua underline traversal loss (24 English system glyphs, 5 French limit glyphs); retain all original tokens, alternatives, cancellation scopes, inner strokes, and math styles. No resize occurs for these short systems.'
  else:
   targets=[r'\notin'];assert after.count(r'\deleted{i\notin[n-d+1,n+1]')==1
   old=r'\deleted{i\notin[n-d+1,n+1]';new=r'\deleted{i\mathrel{\hbox{$\displaystyle\notin$}}[n-d+1,n+1]';after=after.replace(old,new)
   why='Protect this exact canceled negated-membership relation in a single natural-size relation box after the settled English full-book control proved both slash and membership glyphs missing. Math relation spacing, display style, source payload, and the surrounding cancellation remain unchanged.'
  if page=='36_scan081':
   for target in targets:after=after.replace(target,r'\ArchiveFitMath{'+target+'}',1)
   inverse=after
   for target in targets:inverse=inverse.replace(r'\ArchiveFitMath{'+target+'}',target,1)
  else:inverse=after.replace(new,old,1)
  assert inverse==before
  dest=trial/rel;dest.parent.mkdir(parents=True,exist_ok=True)
  if dest.is_symlink():dest.unlink()
  dest.write_text(after)
  oldlines,newlines=before.splitlines(True),after.splitlines(True)
  for tag,i,j,k,l in difflib.SequenceMatcher(a=oldlines,b=newlines,autojunk=False).get_opcodes():
   if tag!='equal':changes.append(['pages/'+str(rel),i+1,''.join(oldlines[i:j]),''.join(newlines[k:l]),why])
  records.append({'file':str(rel),'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':hashlib.sha256(after.encode()).hexdigest(),'exact_inverse':True,'reason':why})
  if a.commit:
   src.write_text(after);mirror=ED/'pages_changed'/rel;mirror.parent.mkdir(parents=True,exist_ok=True);mirror.write_text(after)
for src in (BASE/'work/pages').rglob('*.tex'):
 dest=trial/src.relative_to(BASE/'work/pages')
 if not dest.exists():dest.parent.mkdir(parents=True,exist_ok=True);dest.symlink_to(src)
if a.commit:
 with (ED/'FIXES.tsv').open('a',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(changes)
report=ED/'reports/I_CANCELED_MATH_ATOMIZATION.json';report.write_text(json.dumps({'committed':a.commit,'source_records':records,'hunks':changes},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'committed':a.commit,'files':len(records),'hunks':len(changes)}))
