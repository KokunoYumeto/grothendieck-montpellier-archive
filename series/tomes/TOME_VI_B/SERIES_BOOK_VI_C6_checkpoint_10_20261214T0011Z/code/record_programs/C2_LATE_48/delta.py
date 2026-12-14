"""Report the *live* comparison without saving either input. D01 "-" C2 "+"."""
import sys,hashlib,re,difflib
from pathlib import Path
d=Path(__file__).resolve().parent
s,=(d.parents[3]/'input/new/txt').glob('03*tex.txt')
c=d.parents[1]/'chapters/33_slices.tex'
def parse(p):
    t=p.read_text().replace('\xa0',' ')
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
    def line(i): return t.count('\n',0,i)+1
    blocks={}
    pattern=r'\\begin\{(?:theorem|corollary|counterexample|proposition)\}|\\(?:sub)?section\{'
    starts=[m.start() for m in re.finditer(pattern,t)]+[len(t)]
    for x,y in zip(starts,starts[1:]):
        a=t[x:y].rstrip()
        m=re.search(r'\\label\{([^}]*:rc42-[^}]+)\}',a)
        if not m or m[1].startswith("eq:"): continue
        i=m[1].split('-')[1]
        if not m[1].startswith('sec:'):
            cut=a.rindex('\\end{proof}')+len('\\end{proof}')
            blocks[i]=(line(x),line(x+cut),a[:cut].split())
            if a[cut:].strip():
                blocks[i+'-tail']=(line(x+cut+a[cut:].index(a[cut:].strip())),line(x+len(a)),a[cut:].split())
        else:
            blocks['intro-'+i]=(line(x),line(x+len(a)),a.split())
    return blocks
a,b=parse(s),parse(c)
for k in sorted(set(a)|set(b),key=lambda k: a.get(k,b.get(k))[0]):
    u,v,o=a.get(k,(0,0,[]))
    x,y,n=b.get(k,(0,0,[]))
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    print(f'\n{k:20} {u}-{v} D01 {len(o)} words   {x}-{y} C2 {len(n)} words')
    if len(sys.argv)==1: continue
    sm=difflib.SequenceMatcher(None,o,n,autojunk=False)
    for code,i,j,l,r in sm.get_opcodes():
        if code=='equal': continue
        print('...',*o[max(i-4,0):i],'[-',*o[i:j],'] [+',*n[l:r],']',*o[j:j+4])
