#!/usr/bin/env python3
"""Independent coverage, protected-English, line and diplomatic-marker audit.
This supplements rather than replaces the supplied unchanged check_pages.py.
"""
from pathlib import Path
import csv,json,re,hashlib,collections,argparse
ROOT=Path(__file__).resolve().parents[1]
MARKS=['scanpage','mspage','unsure','illegible','deleted','inserted','margin','uline','uuline','diagram','figure']
def source_text(s):
 return '\n'.join(re.split(r'(?<!\\)%',l)[0] for l in s.splitlines())
def write(path,head,rows):
 with open(path,'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def run(source):
 pages=list(csv.DictReader((source/'records/PAGES.tsv').open(),delimiter='\t'));rows=[];bad=[];state=collections.Counter();bytes_changed=0
 for r in pages:
  page=r['page'];rel=Path(r['cote'])/(page+'.tex');fr=(source/'french'/rel).read_bytes();ep=ROOT/'english_new'/rel
  if not ep.exists():bad.append([page,'missing English','']);continue
  en=ep.read_bytes();a=fr.decode().splitlines();b=en.decode().splitlines();state[r['state of the English']]+=1
  if len(a)!=len(b):bad.append([page,'line count',str((len(a),len(b)))])
  old=source/'english'/rel;protected='already English'==r['state of the English']
  unchanged=old.exists() and old.read_bytes()==en
  if protected and not unchanged:bad.append([page,'protected English changed',''])
  if old.exists() and not unchanged:bytes_changed+=1
  sa=source_text(fr.decode());sb=source_text(en.decode());counts=[]
  for mark in MARKS:
   x=len(re.findall(r'\\'+mark+r'\b',sa));y=len(re.findall(r'\\'+mark+r'\b',sb));counts.append(str(x)+':'+str(y))
   if x!=y:bad.append([page,'marker count '+mark,str((x,y))])
  rows.append([page,r['state of the English'],len(a),len(b),protected,unchanged,hashlib.sha256(fr).hexdigest(),hashlib.sha256(en).hexdigest(),*counts])
 expected={Path(r['cote'])/(r['page']+'.tex') for r in pages};actual={p.relative_to(ROOT/'english_new') for p in (ROOT/'english_new').rglob('*.tex')}
 for p in actual-expected:bad.append([str(p),'unexpected English file',''])
 write(ROOT/'validation/PAGE_FIDELITY.tsv',['page','state','French lines','English lines','protected English','original English unchanged','French sha256','English sha256',*MARKS],rows)
 write(ROOT/'validation/PAGE_FIDELITY_ISSUES.tsv',['page','issue','detail'],bad)
 result={'registered_pages':len(pages),'English_files':len(actual),'checked':len(rows),'issues':len(bad),'changed_existing_English_pages':bytes_changed,'states':dict(state)}
 (ROOT/'validation/PAGE_FIDELITY.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--source',default=str(ROOT.parent/'source'));a=ap.parse_args();run(Path(a.source))
