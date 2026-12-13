from c2_stage import *
import subprocess
D=s/'replay'
def jl(name):return list(map(json.loads,(D/(name+'.out')).read_text().splitlines()))
def get(a,k):return [x for x in a if x['test']==k]
q=jl('quadratic')
raw=[json.loads(x)for x in next(Path('d').glob('04*')).read_text().splitlines()[480:497] if x.strip()]
def normal(a):return [{'wrong_filler':'wrong','ranks':'rank'}.get(k,k) for k in a if k!='test']
for x,y in zip(q,raw,strict=True):
 assert {k:v for k,v in x.items() if k!='test'}==dict(zip(normal(y),[v for k,v in y.items()if k!='test']))
print('9 early unary results matched by value, allowing changes of test names and ranks/rank, wrong_filler/wrong.')
t=jl('controls');u=jl('local')
def rows(t,k,*args):return sorted([tuple(a[i] for i in args) for a in get(t,k)])
for a,b in [('ordinary two cones and variants|cones missing betti_mod2','two cones mod two|n miss result'),('rectangle overcomma|source target objects first last','overcomma|A t c first last'),('grid towards closure|length missed','boundary sieve and generated closure|side missed'),('literal cone cubes|dimension intersection union','ordinal cone cubes|n intersection union'),('nontrivial perfect quotient witness|a b det','perfect nontrivial witness|a b det'),('antidiagonal orbit quotient|order orbits','antidiagonal quotient|m orbits'),('additive monoid actions|hom','monoid homomorphisms|H')]:
 k,l=a.split('|');h,m=b.split('|');v=rows(t,k,*l.split());w=rows(u,h,*m.split())
 assert len(v)>0 and v==w[:len(v)]
 print(k,len(v))
assert [x['count']for x in get(t,'grid undercomma')]==get(u,'grid comma')[0]['counts']
z=get(u,'free diamond')[0]
assert (len(z['paths4']),z['reduced4'])==rows(t,'free diamond and its augmented quotient','before','after')[0]
print('All',len(t),'Python output lines matched to JavaScript controls. JS also tests two further dimensions and fixed points.')
a=next(Path('d').glob('19*')).read_text().splitlines()
p=D/'second_grid.js'
p.write_text('const text=o=>console.log(JSON.stringify(o));\n'+'\n'.join(v for v in a[3452:3497]if v.strip()))
bad=subprocess.run(['node',str(p)],capture_output=True)
assert bad.returncode!=0 and b'Error: corner' in bad.stderr
print('Negative control. Three vertices and an initial object failed with Error: corner as expected. Five vertices, neither endpoint distinguished, give 196 corners in grid.out.')
