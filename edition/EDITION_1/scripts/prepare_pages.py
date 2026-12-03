#!/usr/bin/env python3
"""Prepare marked-up pages without changing their readings.
Replays reviewed historical layout repairs; then runs the idempotent normalizer.
Input files stay immutable. Exactly changed page files are emitted for delivery.
"""
from pathlib import Path
import sys,json,csv,collections,argparse
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));import normalize

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True,type=Path);p.add_argument('--work',required=True,type=Path);p.add_argument('--candidates',required=True,type=Path);a=p.parse_args()
 candidates=json.loads(a.candidates.read_text());by=collections.defaultdict(list)
 for r in candidates:by[r['file']].append(r)
 fixes=[];normal=[];rejected=[];summary=[]
 for lang in ['fr','en']:
  for f in sorted((a.input/'pages'/lang).glob('*/*.tex')):
   rel=f.relative_to(a.input);dest=a.work/Path(*rel.parts[1:]);dest.parent.mkdir(parents=True,exist_ok=True)
   original=f.read_text();t=original
   # English corrections were authored independently against exact seven source hunks.
   stale=(lang=='en' and f.parent.name=='156-5' and int(f.stem[-3:]) in range(45,50))
   if stale and dest.exists():t=dest.read_text()
   for h in by[str(rel)]:
    before,after=h['before'],h['after'];reason=h['reason'] or 'Historical reader4 source_repairs: preserve coordinates/labels while bracing TikZ options, protecting nested alignment, and making register allocation idempotent.'
    # Before/after hunks are replayed in their recorded stage order. Ambiguous
    # repeated substrings use recorded line position only when still matching.
    count=t.count(before)
    if count==1:
     at=t.index(before);line=t.count('\n',0,at)+1;t=t[:at]+after+t[at+len(before):]
     fixes.append((str(rel),line,before,after,reason+' Evidence: '+h['source']+'; '+h['stage']))
    elif before==after:continue
    elif count>1:
     lines=t.splitlines(keepends=True);at=sum(map(len,lines[:h['line_before']-1]))
     if t[at:at+len(before)]==before:
      t=t[:at]+after+t[at+len(before):];fixes.append((str(rel),h['line_before'],before,after,reason+' Evidence: '+h['source']+'; '+h['stage']))
     else:rejected.append((str(rel),h['stage'],'ambiguous repeated before',before,after))
    else:rejected.append((str(rel),h['stage'],'before does not match; not guessed',before,after))
   if f.stem=='10_scan034':
    old=r'$\unsure{H}$\unsure{)}}';new=r'$\unsure{H}$\unsure{)}'
    if old in t:
     line=t.count('\n',0,t.index(old))+1;t=t.replace(old,new,1);fixes.append((str(rel),line,old,new,'Remove sole unmatched closing brace, preserving every word/mark and deletion scope; verified against supplied AR10 full master restored markup.'))
   t,logs=normalize.normalize(t)
   for rule,line,before,after in logs:normal.append((str(rel),line,before,after,rule))
   check,logs2=normalize.normalize(t)
   if check!=t or logs2:raise ValueError('Non-idempotent '+str(f))
   dest.write_text(t)
   if t!=original:
    out=ROOT/'pages_changed'/lang/f.parent.name/f.name;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(t)
   summary.append((str(rel),len(original),len(t),int(original!=t),'pass'))
 def save(path,header,rows):
  path.parent.mkdir(parents=True,exist_ok=True)
  with path.open('w',newline='') as f:w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
 save(ROOT/'FIXES.tsv',['file','line','before','after','why'],fixes)
 save(ROOT/'NORMALIZED.tsv',['file','line','before','after','rule'],normal)
 save(ROOT/'reports/historical_repairs_not_applied.tsv',['file','stage','why','before','after'],rejected)
 save(ROOT/'reports/page_preparation.tsv',['file','source_characters','prepared_characters','changed','idempotence'],summary)
 print('pages',len(summary),'changed',sum(x[3] for x in summary),'fixes',len(fixes),'normalizations',len(normal),'not applied',len(rejected))
if __name__=='__main__':main()
