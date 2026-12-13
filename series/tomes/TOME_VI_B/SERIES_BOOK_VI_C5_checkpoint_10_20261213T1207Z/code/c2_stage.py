"""Run from workspace root with restored cp41, original packages and symlinks b,d."""
from pathlib import Path
import csv,re,hashlib,collections,difflib,json
P=Path('b/records/independent_POG41')
r=Path('b/records/C2_31');s=Path('b/records/C2_32')
def doc(n):return next(Path('d').glob('%02d_*'%n)).read_text().replace('\n\n','\n').strip()+'\n'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return list(csv.DictReader(open(p),delimiter='\t'))
def write(p,a):
 with p.open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def flat(t):return ' '.join(t.split()).replace('~','~')
if __name__=='__main__':
 a=doc(3);new=a[a.index(r'\chapter{What can'):a.index('POG41 · recovery record')];new=re.sub('POG41 · recovered .*?tex\n','',new)
 cp=(P/'chapter.tex').read_text()
 assert digest(P/'chapter.tex')=='4996b2c11bd2a4ee92071d17168f8946c7b711648e36ec7490f78fbfbd719961'
 assert cp=='\n'.join((P/(k+'.tex')).read_text() for k in 'finite pull sieves obstructions xvi register'.split())
 diff=list(difflib.unified_diff(flat(cp).split(),flat(new).split(),fromfile='cp41',tofile='Docs03',n=4,lineterm=''))
 (r/'token_changes.diff').write_text('\n'.join(diff))
 print('cp41/Doc03',len(cp),len(new),len(diff))
 print('scope',flat((P/'scope.txt').read_text())==flat(a.split('POG41 · scope.txt')[1].split('POG41 · recovered finite')[0]))
 for v in read(P/'ARCHIVE.tsv'):assert digest(Path('input/B/his_french')/v['cote']/(v['cote']+'_scan'+v['scan']+'.tex'))==v['sha256']
 print('scans verified',len(read(P/'ARCHIVE.tsv')))
 for n,k in [(20,'INVENTORY'),(21,'PROVENANCE'),(22,'CHECK_EVENTS')]:
  data=doc(n).replace('\xa0'*8,'\t').replace('\xa0',' ')
  f=s/(k+'_candidate.tsv');f.write_text(data)
  t=read(f)
  assert all(None not in l and None not in l.values() for l in t)
  print(k,len(t),collections.Counter(x.get('source',x.get('type',x.get('role'))) for x in t))
  print('unique',len(set(x.get('row_id',x.get('original_statement_id',x.get('statement'))) for x in t)))
  if n==20:
   old={x['row_id']:x for x in read('b/INVENTORY.tsv')}
   print('new ids',[(x['row_id'],x['source_id']) for x in t if x['row_id'] not in old or x['source_id']!=old[x['row_id']]['source_id']][:12])
   print('status deltas',collections.Counter((old[x['row_id']]['status'],x['status']) for x in t if x['row_id'] in old))
 tex=doc(23).replace('\xa0',' ')
 print('tex 32',len(tex),tex.count(r'\section{'),tex.count(r'\label{'),collections.Counter(re.findall(r'\\begin\{([a-zA-Z]+)\}',tex)))
 (s/'32_cocones.tex').write_text(tex)
 (r/'31_pushout.tex').write_text(cp)
