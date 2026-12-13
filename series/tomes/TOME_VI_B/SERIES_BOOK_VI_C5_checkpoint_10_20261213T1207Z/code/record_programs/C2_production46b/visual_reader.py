"""Reader delta of pass 80 against this packet. Run with --table to verify renders and print digest tables."""
import sys,json,hashlib,fitz,re,csv
from pathlib import Path
root=Path(__file__).resolve().parent
base=root.parent/'C2_production46'
stem='TOME_WITH_HIS_TEXT'
def sha(path):
 with path.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(folder):
 mf=folder/(stem+'.json')
 q=json.loads(mf.read_text())
 doc=fitz.open(folder/q['file'])
 assert sha(folder/q['file'])==q['sha256']
 assert len(doc)==q['pages']
 assert not any(q[k]for k in ['no_text','violations','missing_labels','bad_log','overfull'])
 assert q['maximum_end']<=q['edge']+4
 overview=[];details=[];images={}
 for x in q['images']:
  name=x['file']
  assert sha(folder/name)==x['sha256']
  if 'sample'in x:
   details.extend(x['sample']);pos=', '.join(map(str,x['sample']))
  else:
   overview.extend(range(x['start'],x['end']+1));pos=str(x['start'])+'–'+str(x['end'])
  images[name]=(pos,x['sha256'])
 assert overview==list(range(1,len(doc)+1))
 assert set(images)==set(p.name for p in folder.glob(stem+'-*.jpg'))
 return doc,q,images
a,s,m=read(base)
b,t,n=read(root)
assert len(a)==len(b)==1973
assert s['sha256']=='d48913a226707f3a00f4fb57a7884f28e936e82814c3cb5276936baff19dff7f'
changed=[i for i in range(1,len(b)+1) if a[i-1].read_contents()!=b[i-1].read_contents()]
aux=(root/(stem+'.aux')).read_text()
labels={k:(n,int(p))for k,n,p in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}',aux,re.M)}
num,p=labels['ce:xv-constant-posets']
assert num=='44.7' and p==1827
offset=82
assert 'Counterexample 44.7' in b[p+offset-1].get_text()
assert '44.7, p. 1827' in b[67].get_text()
assert len([x for x in b[67].get_links() if x.get('page',-1)+1==p+offset])>=2
for k,(num,p) in labels.items():
 if k.startswith(('lem:','ce:','prop:','cor:','thm:'))and re.fullmatch(r'(?:44|45)\.\d+|12\.[456]',num):
  assert num in b[p+offset-1].get_text(),(k,p,num)

assert sha(base/'VISUAL_READER.md')=='c670fe97912af6346b5c5dc6b83e48b122f5713ac345a0ff363eb9aca93ed350'
for i,id,ref in [(1920,'300307','573.11'),(1922,'300309','573.13'),(1927,'300320','573.14')]:
 uri='https://kokunoyumeto.github.io/results-library/c/0573/index.html#e-sa32-c-sa32-'+id
 assert ref in b[i-1].get_text()
 assert any(l.get('uri')==uri for l in b[i-1].get_links())
 assert 'E:SA32:C-SA32-'+id in (root/'DECISIONS.tsv').read_text()
passing=0
for file in base.glob(stem+'-view-*.png'):
 i=int(file.stem[-4:])
 if i in changed:continue
 page=b[i-1]
 z=(1040 if (1899<=i<1928 or 1091<=i<=1097 or i in [68,69,79,80]) else 795)/page.rect.height
 assert page.get_pixmap(matrix=fitz.Matrix(z,z),alpha=False).tobytes('png')==file.read_bytes(),i
 passing+=1
assert passing==95,passing

def links(page):return sorted([(tuple(x['from']),x.get('page',-1)+1,str(x.get('to','')),str(x.get('uri','')))for x in page.get_links()])
linkChanges={}
for i in [68,*range(1899,1928)]:
 before,after=links(a[i-1]),links(b[i-1])
 if before!=after:
  linkChanges[i]=[x for x in after if x not in before]
selected=sorted(set(changed+[68,1908,1909]+list(linkChanges)))
if '--table' not in sys.argv:
 print('PDF',t['sha256'],'JSON',sha(root/(stem+'.json')),'receipt80',sha(base/'VISUAL_READER.md'))
 print('Pages, labels, lines, maximum end',t['pages'],t['num_labels'],t['lines'],t['maximum_end'])
 print('Overview/detail changes', [k for k in n if m.get(k)!=n[k]])
 print('Page content changes',len(changed),changed[:50])
 print('Pages with link changes',list(linkChanges))
 for i,l in linkChanges.items():print(i,len(l),[(x[1],b[i-1].get_textbox(fitz.Rect(x[0]))[:60])for x in l[:20]])
 print('Review positions', len(selected),selected[:100])
 print('44.7',labels['ce:xv-constant-posets'])
 print('FROZEN.sha256 present',(root/'FROZEN.sha256').exists())
 if (root/'FROZEN.sha256').exists():
  for line in (root/'FROZEN.sha256').read_text().splitlines():
   h,path=line.split(None,1)
   print(path,sha(root.parent.parent/path)==h)
assert len(selected)<75,'Unexpectedly widespread content differences'
images=[]
for i in selected:
 page=b[i-1];z=1120/page.rect.height
 data=page.get_pixmap(matrix=fitz.Matrix(z,z),alpha=False).tobytes('png')
 f=root/(stem+f'-view-{i:04d}.png')
 if '--table'in sys.argv:assert f.read_bytes()==data
 else:f.write_bytes(data)
 images.append((f.name,str(i),str(page.get_label()),hashlib.sha256(data).hexdigest()))
assert set(p.name for p in root.glob(stem+'-view-*.png'))==set(q[0]for q in images)
if '--table' in sys.argv:
 rows=[(k,n[k][0],('same' if n[k]==m.get(k) else 'changed'), n[k][1])for k in n]
 for title,cols,tbl in [('Overview and detail sheets',['Image','File positions','vs. 80','SHA-256'],rows),('Individual pages',['Image','File position','Page label','SHA-256'],images)]:
  print('### '+title+'\n')
  print('| '+' | '.join(cols)+' |');print('|'+'---|'*len(cols))
  for row in tbl:print('| '+' | '.join(row)+' |')
  print()

