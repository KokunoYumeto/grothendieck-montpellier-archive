"""Extract computational kernels from post-checkpoint working documents, normalize Docs whitespace and compare values."""
import subprocess,json,sys,glob,hashlib,re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
base=Path('b/records/C2_32/replay');base.mkdir(exist_ok=True)
def lines(n,a,b):
 s=Path(glob.glob('d/%02d_*'%n)[0]).read_text().splitlines()
 return '\n'.join(u.replace('\xa0',' ') for u in s[a-1:b] if u.strip())+'\n'
def parse(s):
 try:return json.loads(s)
 except ValueError:
  try:return list(map(json.loads,s.splitlines()))
  except ValueError:return s.strip().splitlines()
jobs=[]
def task(n,a,b,name,start=0,end=0,prefix='',suffix='',expected=None):
 k=lines(n,a,b)
 if name=='bary':k=k.replace('runBarycentresChecks();','process.stdout.write(runBarycentresChecks());')
 if name=='selections':k='console.log(JSON.stringify('+k.strip()+'));'
 if name in ['tower','least']:k=re.sub('console.log\\((.*)\\)','console.log(JSON.stringify(\\1))',k)
 if name in ['grid','tails']:k='const text=x=>console.log(JSON.stringify(x));\n'+k
 if name=='chains':
  inp=json.loads(lines(19,2097,2097))
  k+='\nconsole.log(JSON.stringify('+json.dumps([x['dims']for x in inp])+'.map(z=>chainTest(z))))\n'
  k+='let bad; try{('+k.split('console.log')[0].replace('add(p+j,','add(j,')+')([1,2]);}catch(e){bad=String(e)}; console.log(JSON.stringify({bad,a:chainTest([3],7,[2,3])}))'
 if name=='orders':k='const enumerate='+k+';\nconsole.log(JSON.stringify(enumerate(6)));'
 ext='py' if name=='controls' else 'js'
 k=prefix+k+suffix
 assert not any(x in k for x in ['child_process','eval(','exec(','fetch(','require("fs','process.env'])
 j=base/(name+'.'+ext);j.write_text(k)
 if expected is None and start:expected=lines(n,start,end or start)
 jobs.append((n,a,b,name,j,expected))
task(3,5025,5193,'bary',5197,5731)
task(3,6431,6515,'selections',6525,6769)
task(4,291,449,'controls')
task(4,2673,3037,'quadratic',3041,3057)
task(4,3699,3921,'local',3925,3993)
task(4,4937,5143,'split',5147,5153)
task(5,2769,3049,'residue',3055,3151)
task(5,5135,5291,'smash',5297,5317)
task(8,1077,1139,'tails',1143)
task(19,229,267,'orders',225)
task(19,1589,1601,'fence',1605,prefix='const fence=',suffix='; console.log(JSON.stringify([1,2,3,4,5,6].map(fence)))')
task(19,2043,2095,'chains',2097,2099)
task(19,3399,3443,'grid',3447)
task(19,3527,3633,'sieve',3637)
task(19,3713,3779,'smith',3783)
task(19,3787,3863,'projector',3867)
task(19,3925,3979,'powers',3983)
task(19,4281,4317,'least',4319)
task(19,4323,4465,'tower',4467)
task(19,4493,4555,'parameters',4557,suffix='console.log(JSON.stringify(parameterTests()))')
task(19,4559,4593,'boolean',4595,suffix='console.log(JSON.stringify(booleanTest()))')
task(19,4731,4803,'late',4805,suffix='console.log(JSON.stringify(lateCheck()))')
def run(job):
 n,a,b,name,j,exp=job
 p=subprocess.run(['node' if j.suffix=='.js' else sys.executable,str(j)],capture_output=True,text=True,timeout=300)
 x=p.stdout
 (base/(name+'.out')).write_text(x)
 if p.returncode:print(name,p.stderr[:300]);return [name,n,a,b,'execution failed']
 status='executed' if exp is None else 'equal' if parse(x)==parse(exp) else 'difference'
 if status=='difference':print(name,repr(x[:68]),repr(x[-65:]),repr(exp[:60]),repr(exp[-65:]))
 print(name,status,flush=True)
 return [name,n,a,b,status,hashlib.sha256(x.encode()).hexdigest()]
with ThreadPoolExecutor(3)as ex:report=list(ex.map(run,[q for q in jobs if not sys.argv[1:] or q[3] in sys.argv[1:]]))
if len(report)==len(jobs):(base/'results.json').write_text(json.dumps(report,indent=2))
