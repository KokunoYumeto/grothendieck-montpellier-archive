#!/usr/bin/env python3
"""Recover existing source-medium headings with exact reader-master provenance.
Headings are metadata. They are not inserted into diplomatic page files.
"""
from pathlib import Path
import re,csv,argparse

def end_group(s,i):
 d=1;j=i+1
 while j<len(s):
  if s[j]=='\\':j+=2;continue
  if s[j]=='{':d+=1
  elif s[j]=='}':
   d-=1
   if d==0:return j
  j+=1
 raise ValueError('Unbalanced heading')

def recover(source,output):
 heads={}
 for lang in ['FR','EN']:
  for p in sorted((source/'readers_so_far').glob(f'*/*_{lang}_master.tex')):
   page=''
   for n,line in enumerate(p.read_text().splitlines(),1):
    z=re.search(r'\\AR(?:scan|at)\{([^}]+)\}\{(\d+)\}',line)
    if z:page=f'{z[1]}_scan{int(z[2]):03}'
    z=re.search(r'\\ARscanbegin\{([^}]+)\}',line)
    if z:page=z[1]
    z=re.search(r'\\ARpageheading\{',line)
    if z:
     q=z.end()-1;e=end_group(line,q);d=heads.setdefault(page,{'page':page})
     # Prefer the descriptive medium heading to the preceding generic 'retained annotations'.
     d['heading_'+lang.lower()]=line[q+1:e]
     d['evidence_'+lang.lower()]=str(p.relative_to(source))+':'+str(n)
 # Grothendieck's own 1 Nov1965 letter is identified by its supplied transcript date.
 for n in range(14,21):
  page=f'13_scan{n:03}'
  if (source/'pages/fr/13'/(page+'.tex')).exists():
   heads.setdefault(page,{'page':page}).update(heading_fr='Lettre à David Mumford — Alger, 1er novembre 1965',heading_en='Letter to David Mumford — Algiers, 1 November 1965',evidence_fr='readers_so_far/ARCHIVE_READERS_2/AR13_FR_master.tex',evidence_en='readers_so_far/ARCHIVE_READERS_2/AR13_EN_master.tex')
 output.parent.mkdir(parents=True,exist_ok=True)
 with output.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['page','heading_fr','heading_en','evidence_fr','evidence_en'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(heads[k] for k in sorted(heads))
 print(len(heads),'headings')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();recover(a.source,a.output)
