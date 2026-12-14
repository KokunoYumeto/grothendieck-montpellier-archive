from c2_31 import *
late=B/'records/C2_LATE'
z=Path('input/new/txt')
def newdoc(i,k):
 p=next(z.glob('%02d_*%s*'%(i,k)))
 return p.read_text().replace('\n\n','\n').replace('\xa0'*8,'\t').replace('\xa0',' ').strip()
def flat(x):return ' '.join(x.split())
def readreg(q):
 import io
 return list(csv.DictReader(io.StringIO(q),delimiter='\t'))
def locations(s):
 return [(u.start(),u[1])for u in re.finditer(r'\\label\{([^}]+)\}',s)]
def pieces(s):
 a=locations(s);return {l:s[o:a[i+1][0] if i+1<len(a) else None]for i,(o,l)in enumerate(a)}
if __name__=='__main__':
 src=(B/'chapters/32_cocones.tex').read_text()+'\n'+(B/'chapters/33_slices.tex').read_text()
 for i,j,k in [(1,3,'PROVENANCE'),(2,4,'CHECK_EVENTS'),(3,6,'cocones'),(4,5,'INVENTORY'),(5,7,'registre')]:
  x=newdoc(i,k);y=newdoc(j,k)
  print(k,len(x),len(y),len(set(x.splitlines())-set(y.splitlines())),len(set(y.splitlines())-set(x.splitlines())))
  if i in (1,2,4):
   data=readreg(x)
   print(len(data),[v for v in data[0].keys()])
   print([j[:132] for j in set(x.splitlines())-set(y.splitlines())][:3])
   continue
  if i==5:continue
  a=pieces(x);b1=pieces(y);c=pieces(src)
  print('D01 changed', [n for n,w in a.items() if flat(w)!=flat(b1.get(n,''))])
  print('chapter deltas',collections.Counter('new' if n not in c else 'same' if flat(w)==flat(c[n])else'changed'for n,w in a.items()))
  s0=[]
  for n,w in a.items():
   d0=flat(c.get(n,''));w0=flat(w)
   if d0==w0: continue
   m=difflib.SequenceMatcher(None,d0.split(),w0.split(),autojunk=False)
   blocks=[(op,x2-x1,y2-y1)for op,x1,x2,y1,y2 in m.get_opcodes()if op!='equal']
   s0.append(dict(label=n,chapter_tokens=len(d0.split()),source_tokens=len(w0.split()),changes=len(blocks),longest=max(max(p,q) for op,p,q in blocks),removed=sum(p for op,p,q in blocks),added=sum(q for op,p,q in blocks)))
  write(late/'D01_DELTA.tsv',s0)
  print('top additions',[(q['label'],q['added']) for q in sorted(s0,key=lambda q:-q['added'])[:18]])
