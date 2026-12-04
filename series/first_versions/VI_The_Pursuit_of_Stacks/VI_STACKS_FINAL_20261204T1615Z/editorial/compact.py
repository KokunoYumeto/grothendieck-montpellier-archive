"""Read both witnesses. Exact repeated English substrings reuse nearby French notation."""
import difflib, re, sys
from pathlib import Path
src=Path('work/editorial/plain.py').read_text()
exec(src[:src.index('for scan in range(')])
def clean(s):
    s=plain(s)
    s=re.sub(r'\[\?\]\{([^{}|]+)\|\1\}',r'\1',s)
    s=s.replace('[?]{\\relbar\\relbar|→}','→').replace('[?]{ D| D}','D')
    return re.sub(r'\[\?\]\{([^{}|]+)\}',r'‹\1›',s)
for n in range(first,last+1):
    name=f'{c}_scan{n:03}.tex'
    fr=Path('source/his_french',c,name)
    if not fr.is_file(): continue
    fp=clean(fr.read_text()).split()
    en=Path('source/his_english',c,name)
    if not en.is_file():
        print(n,'FR',' '.join(fp),'EN absent')
        continue
    ep=clean(en.read_text()).split()
    chunks=[];last_f=last_e=0
    for idx,block in enumerate(difflib.SequenceMatcher(None,fp,ep,autojunk=False).get_matching_blocks()):
        a,b,size=block
        if size<4 and size!=0: continue
        fs=' '.join(fp[last_f:a]); es=' '.join(ep[last_e:b])
        if fs or es: chunks.append(f'{fs} ║ {es}')
        if size: chunks.append(' '.join(fp[a:a+size]))
        last_f,last_e=a+size,b+size
    print(n,'\n'+' '.join(chunks))
