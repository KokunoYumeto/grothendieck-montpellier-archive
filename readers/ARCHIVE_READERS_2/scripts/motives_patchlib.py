import json
from pathlib import Path
ROOT=Path('/workspace/scratch/11746215f628'); OUT=ROOT/'final_work'; SRC=ROOT/'archive_work'
P=OUT/'reports/motives_patches.json'
data=json.loads(P.read_text()) if P.exists() else {'lines':{},'blocks':{},'pages':{},'aligned':{}}
pending={x.get('key',x.get('page')):x for x in json.loads((OUT/'reports/motives_pending.json').read_text())}
def e(key,*pairs):
    s=data['lines'].get(key,pending[key]['en'])
    if not isinstance(s,str):raise ValueError(key)
    for a,b in pairs:
        if a not in s:raise ValueError((key,a))
        s=s.replace(a,b)
    data['lines'][key]=s
    return s
def line(key,s):data['lines'][key]=s
def block(key,ls):data['blocks'][key]=ls
def page(key,s):data['pages'][key]=s

def save():P.write_text(json.dumps(data,ensure_ascii=False,indent=2))
def fr(key,*pairs):
    s=pending[key]['fr'];isblock=isinstance(s,list)
    if isblock:s='\n'.join(s)
    for a,b in pairs:
        if a not in s:raise ValueError((key,a))
        s=s.replace(a,b)
    if isblock:block(key,s.split('\n'))
    else:line(key,s)

def flat(s):
    import re
    while r'\begin{tikzpicture}' in s:
        a=s.index(r'\begin{tikzpicture}');b=s.index(r'\end{tikzpicture}',a)+len(r'\end{tikzpicture}')
        q=s[a:b];ls=[]
        for m in re.finditer(r'\\node\b',q):
            c=q.find('{',m.end());d=c+1;depth=1
            while depth and d<len(q):
                if q[d]=='{' and q[d-1]!='\\':depth+=1
                if q[d]=='}' and q[d-1]!='\\':depth-=1
                d+=1
            ls.append(q[c+1:d-1])
        s=s[:a]+''.join(ls)+s[b:]
    return s
