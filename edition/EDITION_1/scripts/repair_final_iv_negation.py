#!/usr/bin/env python3
"""Box one proven disappearing inline negation without changing its reading."""
from pathlib import Path
import argparse,csv,hashlib,json
BASE=Path(__file__).resolve().parents[2];ED=BASE/'edition'
p=argparse.ArgumentParser();p.add_argument('--commit',action='store_true');a=p.parse_args();trial=BASE/'work/final_iv_negation_pages';records=[];hunks=[]
old=r'\deleted{\unsure{$\smallsetminus 2A$|$\notin2A$}}'
new=r'\deleted{\unsure{$\smallsetminus 2A$|$\mathrel{\hbox{$\textstyle\notin$}}2A$}}'
for lang in ('fr','en'):
 rel=Path(lang)/'77/77_scan086.tex';src=BASE/'work/pages'/rel;before=src.read_text();assert before.count(old)==1
 after=before.replace(old,new);assert after.replace(new,old)==before
 dest=trial/rel;dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.is_symlink():dest.unlink()
 dest.write_text(after)
 line=before[:before.index(old)].count('\n')+1;before_line=before.splitlines(True)[line-1];after_line=after.splitlines(True)[line-1]
 why='Protect the exact canceled second uncertainty alternative’s negated-membership relation in one natural-size text-style relation box. The final French full-book exact-master no-strike control exposed missing slash and membership glyphs at physical228. Both alternatives, the doubt and deletion scopes, inline math size and relation spacing are retained; no new reading or source sign is introduced.'
 hunks.append(['pages/'+str(rel),line,before_line,after_line,why]);records.append({'file':str(rel),'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':hashlib.sha256(after.encode()).hexdigest(),'exact_inverse':True})
 if a.commit:
  src.write_text(after);mirror=ED/'pages_changed'/rel;mirror.parent.mkdir(parents=True,exist_ok=True);mirror.write_text(after)
for src in (BASE/'work/pages').rglob('*.tex'):
 dest=trial/src.relative_to(BASE/'work/pages')
 if not dest.exists():dest.parent.mkdir(parents=True,exist_ok=True);dest.symlink_to(src)
if a.commit:
 with (ED/'FIXES.tsv').open('a',newline='')as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(hunks)
(ED/'reports/IV_NEGATION_ATOMIZATION.json').write_text(json.dumps({'committed':a.commit,'files':records,'hunks':hunks},ensure_ascii=False,indent=2)+'\n');print(json.dumps({'committed':a.commit,'files':len(records),'hunks':len(hunks)}))
