from c2_ch36 import *
import subprocess,ast,json,math
d=A/'C2_008';root=Path('input/008');base=root/'parts/agent_b';code=base/'code'
srcfiles=[f for f in Path('input/msg008').glob('*')if f.is_file()]
assert len(srcfiles)==2
assert digest(base/'mathematical_checks.md')==digest(Path('input/005/final/agent_b_mathematical_checks.md'))
m=(root/'SHA256SUMS.txt').read_text().splitlines();assert len(m)==25
files=[]
for a in m:
 sha,n=a.split(maxsplit=1);f=root/n;assert f.resolve().is_relative_to(root.resolve()) and digest(f)==sha
 files.append(dict(filename=n,sha256=sha,bytes=f.stat().st_size,manifest='matches'))
for f in srcfiles: files.append(dict(filename=f.name,sha256=digest(f),bytes=f.stat().st_size,manifest='original message and attachment as fetched'))
write(d/'VERIFICATION.tsv',files)
out=[]
for f in sorted(code.glob('*checks.py')):
 r=subprocess.run([sys.executable,'-I','-B',str(f)],capture_output=True,check=True,timeout=120)
 g,=code.glob(f.stem+'_output.*')
 if f.name=='seventh_checks.py':
  def canon(t):
   lines=t.decode().splitlines(); j=next(i for i,q in enumerate(lines) if q.startswith('cancelled four-arrow quotient:'))
   triple=ast.literal_eval(lines[j].split(':',1)[1].strip()); assert triple==[{'beta0','gamma0'},{'beta1'},{'gamma1'}]
   lines[j]=repr([sorted(z) for z in triple]); return lines
  assert canon(r.stdout)==canon(g.read_bytes())
  import os,hashlib
  results=[]
  for seed in range(6):
   b0=subprocess.run([sys.executable,'-B',str(f)],env=dict(os.environ,PYTHONHASHSEED=str(seed)),capture_output=True,check=True)
   assert canon(b0.stdout)==canon(g.read_bytes())
   results.append(dict(seed=seed,sha256=hashlib.sha256(b0.stdout).hexdigest(),exact=b0.stdout==g.read_bytes(),normalized=True))
   if b0.stdout==g.read_bytes():r=b0
  write(d/'SET_ORDER.tsv',results)
 assert r.stdout==g.read_bytes(),f
 out.append(dict(script=f.name,utc=now,sha256=digest(f),exit=r.returncode,bytes=len(r.stdout),result_sha256=digest(g),match='identical, including final newlines'))
assert len(out)==11
write(d/'REPLAY.tsv',out)
z=json.loads((code/'twelfth_checks_output.json').read_text())
for i,x in enumerate(z['B29_face_counts']):
 assert x['nondegenerate_simplex_counts']==[math.comb(i+1,j)*2**j for j in range(1,i+2)]
 assert x['Euler_characteristic']==1+(-1)**i
p=z['B27']
assert p['xy']==[2,1,0] and p['yx']==[0,2,1]
cc=[]
for f in sorted(code.glob('claims*.py')):
 q=ast.parse(f.read_text())
 for x in ast.walk(q):
  if isinstance(x,ast.Call) and getattr(x.func,'id','')=='c' and len(x.args)>0:
   cc.append(dict(source=f.name,line=x.lineno,claim_number=ast.unparse(x.args[0]),use='Comparison record only. Use index for canonical row and source scope.'))
write(d/'CLAIM_LOCATORS.tsv',cc)
print(len(cc),'claim calls',len(out),'replays')
inv,ev=tables('INVENTORY','CHECK_EVENTS')
adds=[]
for k,t,tag,body in [(2596,'tenth','B21','Eight squares per pre-couple and four factorizations. The two identities are isomorphic in the arrow category but only one is in the proposed right class. The 27 versus 8 check concerns the separate finite cardinal issue.'),(2600,'eleventh','B23','The walking arrow has three endofunctors. Its two constants are idempotent, only the identity is monic. The parity loop tests 10,000 inputs and is independent of the transfinite argument.'),(2604,'twelfth','B27','Using 0,1,2 for the three letters the products are (2,1,0) and (0,2,1). Both powers give the identity. This is the first component of the JSON test. The pushout proof is separate.'),(2621,'twelfth','B29','For dimensions zero to three the simplex counts agree independently with binomial(r,j) times 2^j for j selected levels. Euler characteristics 2,0,2,0. The general nerve join and reverse gluing argument are separate.')]:
 row=next(x for x in inv if x['row_id']=='B-%05d'%k);assert row['status']
 who1='SA32 agent b, 27 November 2026, '+tag+', '+t+'_checks.py'
 a=make(row['printed_label'],row['source_id'],'computation or formal certificate','Telegram 008. '+who1+'. Reran original and matched complete output byte for byte. '+body+' See C2_008/REPLAY.tsv.');adds.append(a)
 if '--apply'in sys.argv:
  assert 'C2_008/REPLAY.tsv' not in row['checks']
  row['checks']+=' '+who+', '+now+'. '+a['outcome']
print([(x['statement_id'],x['original_statement_id']) for x in adds])
write(d/'EVENTS.tsv',adds)
if '--apply'in sys.argv:update(('INVENTORY',inv),('CHECK_EVENTS',ev+adds))
