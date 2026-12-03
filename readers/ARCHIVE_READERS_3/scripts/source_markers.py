#!/usr/bin/env python3
"""Enumerate edition-visible source marks from the four-argument annotated master.
The recursive projection selects a variant before inspecting its children, so a
reading edition does not demand links for discarded alternatives or deletions.
"""
from pathlib import Path
import re,collections
from build import braced

def groups(s,i,n):
    out=[]
    for _ in range(n):
        g=braced(s,i)
        if g is None:raise ValueError('Malformed generated macro near '+s[max(0,i-50):i+100])
        out.append(g[2]);i=g[1]+1
    return out,i

def selected_markers(s,form):
    found={}
    def walk(t):
        i=0
        while i<len(t):
            if t[i]=='%':
                j=t.find('\n',i);i=len(t) if j<0 else j+1;continue
            if t[i]!='\\':i+=1;continue
            m=re.match(r'\\([A-Za-z]+)',t[i:])
            if not m:i+=2;continue
            name=m.group(1);j=i+len(m.group())
            if name=='var':
                args,j=groups(t,j,4);full,reading,kind,sid=args
                if kind in ('unsure','illegible'):found[sid]=kind
                walk(reading if form=='reading' else full)
                i=j;continue
            if name=='ARsourceMark':
                args,j=groups(t,j,2);sid,content=args
                m2=re.match(r'\s*\\(scanpage|mspage)\b',content)
                if m2:found[sid]={'scanpage':'scan','mspage':'manuscript-page'}[m2.group(1)]
                walk(content);i=j;continue
            i=j
    walk(s)
    return found

def from_pdf_name(path):
    p=Path(path);m=re.match(r'(.+)_(FR|EN)_(lecture|complet|reading|full)$',p.stem)
    if not m:raise ValueError('Not a reader name: '+p.name)
    key,lang,suffix=m.groups();form='reading' if suffix in ('lecture','reading') else 'full'
    master=p.parent/(key+'_'+lang+'_master.tex')
    content=master.read_text();chosen=selected_markers(content,form);allmarks=selected_markers(content,'full')
    return chosen,{k:v for k,v in allmarks.items() if k not in chosen}
if __name__=='__main__':
    import sys,json
    for n in sys.argv[1:]:
        chosen,suppressed=from_pdf_name(n)
        print(json.dumps({'book':Path(n).stem,'expected':len(chosen),'kinds':dict(collections.Counter(chosen.values())),'suppressed':len(suppressed)}))
