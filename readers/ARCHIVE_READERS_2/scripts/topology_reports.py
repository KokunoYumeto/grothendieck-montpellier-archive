import csv,json,re,sys
from pathlib import Path
from topology_merge import SRC,OUT,PAGES,HUNKS,base_lines
D=OUT/'reports';done=set(json.loads((D/'topology_completed.json').read_text()))
def write(name,head,rows):
 with (D/('topology_'+name+'.tsv')).open('w') as f:w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(rows)
def lineslice(lines,r):
 if r=='-' or not r:return ''
 a,b=map(int,r.split('-'));return ' ⏎ '.join(lines[a-1:b])
rows=[]
for h in HUNKS:
 page=h['page'];cote=page.split('_scan')[0]
 if cote not in done:continue
 rel=Path(cote)/(page+'.tex');old=(SRC/'french_before'/rel).read_text();en=(SRC/'english'/rel).read_text();before=base_lines(old,en)+([''] if old.endswith('\n') else []);after=(OUT/'english_new'/rel).read_text().split('\n')
 b=lineslice(before,h['French before (line numbers)']);a=lineslice(after,h['French now (line numbers)'])
 f0=h['French before'];f1=h['French now'];k=[]
 for m in ['unsure','illegible']:
  if f1.count('\\'+m)>f0.count('\\'+m):k.append('doubt added')
  if f1.count('\\'+m)<f0.count('\\'+m):k.append('doubt taken out')
 if not k and ('\\unsure' in f0 or '\\unsure' in f1):k.append('reading settled')
 prose=re.compile(r'[A-Za-zÀ-ÿ]{3,}')
 if re.sub(r'\s+','',f0)==re.sub(r'\s+','',f1):k=['layout']
 elif not k and not prose.search(re.sub(r'\\[A-Za-z]+','',f0+f1)):k=['formula']
 elif not k:k=['words']
 note=f"Current French lines {h['French now (line numbers)']}; "
 note+=('existing English already conveys this change; current line placement retained.' if a==b else 'translated wording and transcription marks retained in the current French line positions.')
 if k==['layout']:note=f"French layout/spacing carried over; current lines {h['French now (line numbers)']}."
 rows.append([page,h['hunk'],b,a,'; '.join(dict.fromkeys(k)),note])
for p in PAGES:
 if p['cote'] not in done or 'not at hand' not in p['state of the English']:continue
 rel=Path(p['cote'])/(p['page']+'.tex');b=(SRC/'english'/rel).read_text().splitlines();a=(OUT/'english_new'/rel).read_text().splitlines()
 rows.append([p['page'],'0',' ⏎ '.join(b),' ⏎ '.join(a),'words; formula; layout','First French unavailable; whole page compared line by line with current French, with every current line retained.'])
write('CHANGES_EN',['page','hunk','English before','English now','kind of change','note'],rows)
written=[]
for p in PAGES:
 if p['cote'] in done and p['state of the English'].startswith('English missing'):
  ep=OUT/'english_new'/p['cote']/(p['page']+'.tex');written.append([p['page'],len(ep.read_text().splitlines())])
write('EN_WRITTEN_HERE',['page','lines'],written)
sys.path.insert(0,str(SRC/'tools'));import check_pages
r=[]
for p in PAGES:
 if p['cote'] not in done:continue
 rel=Path(p['cote'])/(p['page']+'.tex');f=(SRC/'french'/rel).read_text();e=(OUT/'english_new'/rel).read_text();bad=check_pages.compare(f,e);nf=len(f.split('\n'));ne=len(e.split('\n'))
 assert nf==ne,(p['page'],nf,ne)
 if p['state of the English']=='already English':assert f==e
 r.append([p['page'],'OK' if not bad else '; '.join(x[0] for x in bad),' | '.join(x[1] for x in bad),''])
write('REPORT',['page','result','detail','note'],r)
print('completed',done,'pages',len(r),'hunk rows',len(rows),'exceptions',sum(x[1]!='OK' for x in r))
