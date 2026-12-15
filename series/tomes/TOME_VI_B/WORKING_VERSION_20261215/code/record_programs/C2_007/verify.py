from pathlib import Path
import hashlib,subprocess,sys,json
D=Path(__file__).resolve().parent
p=Path('input/007')
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
for f,v in [(next(p.glob('*.zip')),'e795667f7d26e92f7f096530233be34335ce7825b42896ea9a27d8a9af0b1aad'),(next(p.glob('*.md')),'ba6bbb68242fbe9117f71996eacf87fe5e32223cb0b6a8ce0c5411d29084d184')]:
 assert sha(f)==v
 print(f, f.stat().st_size, v)
for line in (p/'SHA256SUMS.txt').read_text().splitlines():
 v,f=line.split()
 assert sha(p/f)==v
 print(f,(p/f).stat().st_size,v)
b=p/'parts/agent_b/code'
out=subprocess.check_output([sys.executable,str(b/'ninth_checks.py')])
assert out==(b/'ninth_checks_output.txt').read_bytes()
print('B18',len(out),'bytes equal. Four equations checked. Output SHA-256',hashlib.sha256(out).hexdigest())
def count(o):return sum(map(count,o.values() if isinstance(o,dict)else o))if isinstance(o,(list,dict))else 1
for stem in ['c2','c4']:
 c=p/'parts/agent_c'
 subprocess.run([sys.executable,str(c/('tools/'+stem+'_computations.py'))],check=True,stdout=subprocess.DEVNULL)
 f=stem+'_computations_output.json'
 old=Path('input/006/parts/agent_c')/f
 assert (c/f).read_bytes()==old.read_bytes()
 print(f,old.stat().st_size,'bytes equal.',count(json.loads(old.read_text())),'scalars. Output SHA-256',sha(old))
