"""Reader review of the frozen Tome VI B production packet.
Run from the production directory. Use --check to compare existing PNGs with fresh renders. 
Use --table to print the Markdown digest tables after those checks.
"""
import sys,fitz,hashlib,csv,json,re
from pathlib import Path
root=Path(__file__).resolve().parent
stem='TOME_WITH_HIS_TEXT'
def sha(p):
 with p.open("rb")as f:return hashlib.file_digest(f,'sha256').hexdigest()
book=root/(stem+'.pdf')
manifest=root/(stem+'.json')
q=json.loads(manifest.read_text())
assert sha(book)==q['sha256']
doc=fitz.open(book)
assert len(doc)==q['pages']
assert not any(q[k]for k in ['no_text','violations','missing_labels','bad_log','overfull'])
assert q['maximum_end']<=q['edge']+4
thumb=[];detail=[];rows=[]
for x in q['images']:
 im=root/x['file']
 assert sha(im)==x['sha256']
 if 'sample'in x:
  detail.extend(x['sample']);pos=', '.join(map(str,x['sample']))
 else:
  thumb.extend(range(x['start'],x['end']+1));pos=str(x['start'])+'–'+str(x['end'])
 rows.append((im.name,pos,x['sha256']))
assert set(z[0]for z in rows)==set(p.name for p in root.glob(stem+'-*.jpg'))
assert thumb==list(range(1,len(doc)+1))
aux=(root/(stem+'.aux')).read_text()
labels={k:(n,p)for k,n,p in re.findall(r'^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}',aux,re.M)}
outline={title:n for level,title,n in doc.get_toc()if level==1}
chap12=outline['Universal tests over a base']
chap13=outline['When strict diagrams compute coherent diagrams']
chap43=outline['Test categories and change of base']
chap44=outline['Which equivalences do constant diagrams detect?']
chap45=outline['What the axioms of XVI determine']
end=outline['Notation']
method=outline['Methods']
delta=chap12-int(labels['chap:bisite34'][1])
def pos(label):return delta+int(labels[label][1])
for k,p in [('chap:xv-tests',chap43),('chap:xv-constants',chap44),('chap:xvi-descent',chap45)]:
 assert pos(k)==p
roman=re.search(r'^\\newlabel\{chap:methods\}\{\{\}\{([^}]+)\}',aux,re.M).group(1)
assert roman in doc[method-1].get_text()
numbers={};statementPages={}
for k,(n,p) in labels.items():
 if re.fullmatch('(?:44|45)\\.[0-9]+|12\\.[456]',n)and k.startswith(('lem:','ce:','prop:','cor:','thm:')):
  if n not in doc[pos(k)-1].get_text():
   print('Cross-page statement label',k,p,n,file=sys.stderr)
   assert n in doc[pos(k)].get_text(),(k,p,n)
  numbers[k]=n;statementPages[n]=pos(k)
for chap in [44,45]:
 ns=sorted(int(x.split('.')[1])for x in statementPages if x.startswith(str(chap)+'.'))
 assert ns==list(range(1,1+len(ns)))
early=[1,2,3,4,5,44,66,67,68,69,70,74,*range(method-4,method+4)]
earlier=[delta+k for k in [9,338,468,469,587,588]]
new12=[*range(chap12,pos('par:biloc33-read')+3),chap13-1]
other=[pos(k) for k in ['lem:po35-access','thm:dlc37-realization','thm:xiii-countable','prop:xiv-paste','prop:xv-retracts','thm:xv-selection','prop:xv-least-images','ce:xvmono-graph','ce:xvmono-catintersection','cor:xv-intrinsic-inclusion','ce:xv-proper-vertical','thm:xv-reverse-right','thm:xv-local-test','ce:xv-cylinder-fail']]
edges=list(csv.DictReader((root/(stem+'.edges.tsv')).open(),delimiter='\t'))
assert all(int(a['pdf_page'])==i and a['lines_beyond_4pt']=='0' for i,a in enumerate(edges,1))and len(edges)==len(doc)
sparse=[int(x['pdf_page']) for x in edges if int(x['lines'])<6]
wide=[int(x['pdf_page']) for x in edges if float(x['max_line_end'])>=518.49]
bibliography=[end,end+1,end+2,len(doc)]
for p in range(end+2,len(doc)+1):
 if any(k in doc[p-1].get_text() for k in ['Rezk,','McNulty,','Milne,','Schaefer,','Morris,','Ore,','Galois connexions','Rezk. A model','Sidney A. Morris','McNulty. Algebra','Milne. Fields','Schaefer and Manfred','Galois Connexions']):bibliography.append(p)
selected=sorted(set(early+earlier+new12+other+wide+sparse+bibliography+list(range(chap44,end))))
frozen=[]
for line in ((root/'FROZEN.sha256').read_text().splitlines() if (root/'FROZEN.sha256').exists() else []):
 digest,path=line.split(None,1)
 if sha(root.parent.parent/path)!=digest:print('Current source differs from capture',path,file=sys.stderr)
 else:frozen.append(path)
if '--table' not in sys.argv:
 print('sha256',q['sha256'],'json',sha(manifest),'pages',len(doc),'max',q['maximum_end'],'lines',q['lines'],'labels',q['num_labels'],'frozen',frozen)
 print('chap12,13,43,44,45,end,methods,offset',chap12,chap13,chap43,chap44,chap45,end,method,roman,delta)
 print(numbers,statementPages)
 print('Sparse, wide, bibliography',sparse,wide,bibliography)
 print('Counts: thumbnail sheets, detail sheets and positions, PNG, overlap, union',sum('sample'not in r for r in q['images']),sum('sample'in r for r in q['images']),len(set(detail)),len(selected),len(set(detail)&set(selected)),len(set(detail+selected)))
 for n in selected:
  page=doc[n-1]
  refs=[l.get('uri','') for l in page.get_links() if l.get('uri','').startswith('https://grothendieck.umontpellier.fr/')]
  if refs: print('Archive',n,refs)
 print(selected,flush=True)
views=[]
for n in selected:
 page=doc[n-1]
 scale=(1040 if (chap44<=n<end or chap12<=n<=new12[-2]or n in [68,69,method-2,method-1]) else 795)/page.rect.height
 pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False)
 data=pix.tobytes('png')
 file=root/(stem+f'-view-{n:04d}.png')
 if '--check'in sys.argv or '--table'in sys.argv:
  assert file.read_bytes()==data
 else:
  file.write_bytes(data)
 views.append((file.name,str(n),page.get_label(),str(pix.height),hashlib.sha256(data).hexdigest()))
assert set(p.name for p in root.glob(stem+'-view-*.png'))==set(row[0] for row in views)
if '--table'in sys.argv:
 for title,cols,table in [('Overview and detail sheets',['Image','File positions','SHA-256'],rows),('Individual pages',['Image','File position','Page label','Height in pixels','SHA-256'],views)]:
  print('### '+title+'\n')
  print('| '+' | '.join(cols)+' |');print('|'+'---|'*len(cols))
  for row in table:print('| '+' | '.join(row)+' |')
  print()

