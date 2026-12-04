"""Render complete paired witnesses with insertion/deletion and alternate readings distinguished."""
import re,sys
from pathlib import Path
code=Path('work/editorial/witness.py').read_text()
exec(code[:code.index('for n in range(first,last+1):')])
def view(s):
    def group(m):
        leaves=m.group(2)
        if m.group(1)=='[ins]': return leaves
        if m.group(1)=='[del]': return '⟦'+leaves+'⟧'
        return '‹'+'/'.join(dict.fromkeys(leaves.split('|'))) +'›'
    s=clean(s)
    for i in range(12): s=re.sub(r'(\[ins\]|\[del\]|\[\?\])\{([^{}]*)\}',group,s)
    s=s.replace('\\bar m','même').replace('\\pi_','π_').replace('\\alpha','α').replace('\\varinjlim','colim').replace('\\varprojlim','lim').replace('\\bigl','').replace('\\bigr','')
    s=re.sub(r'\\tikz\[[^]]*\]\{\\node\[[^]]*\](?: \([a-z]+\))? \{(\\scriptstyle)?([^{}]*)\};\}',r'\2',s)
    s=re.sub(r'\{([^{}]{0,100})\}',r'\1',s)
    return s
for n in range(first,last+1):
    name=f'{c}_scan{n:03}.tex'; p=Path('source/his_french',c,name)
    if not p.exists():continue
    q=Path('source/his_english',c,name)
    f=view(p.read_text());e=view(q.read_text()) if q.exists() else 'English absent'
    print(n,'F',f)
    a=re.findall(r"\w+|[^\w\s]",f);b=re.findall(r"\w+|[^\w\s]",e)
    i=0;w=[]
    for z in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        if 0<z.size<4:continue
        if i<z.b:w.append(' '.join(b[i:z.b]))
        if z.size:w.append('◇')
        i=z.b+z.size
    print('E',' '.join(w))
