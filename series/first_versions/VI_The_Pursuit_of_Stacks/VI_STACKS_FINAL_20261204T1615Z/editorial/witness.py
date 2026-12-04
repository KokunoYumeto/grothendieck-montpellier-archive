"""Read aligned witnesses, marking shared spans of normalized notation once.

On a line with different translations, English tokens repeated from French are
referenced in place when long enough. Preserve alternative readings and
deletions. Paired rows may vary in the number of lines.
"""
from pathlib import Path
import sys,re,difflib
code=Path('work/editorial/plain.py').read_text()
exec(code[:code.index('for scan in range(')])
def clean(s):
    s=plain(s)
    for k in range(2):
        s=re.sub(r'\[\?\]\{([^{}|]+)\|\1\}',r'\1',s)
        s=re.sub(r'\[\?\]\{([^{}|]+)\}',r'‹\1›',s)
    # Remove line-drawing styles from arrows while retaining endpoints and labels.
    def arr(m):
        directions=m[1].split(',')[0]
        labels=' '.join(re.findall(r'"([^"]*)"',m[1]))
        return ' '+directions+'→'+labels+' '
    s=re.sub(r'\\arrow\[([^\]]*)\]',arr,s)
    s=s.replace(r'\underrightarrow{\lim}','colim').replace(r'\underleftarrow{\lim}','lim')
    s=s.replace(r'\bullet','•').replace(r'\smallsetminus','∖').replace(r'\setminus','∖').replace(r'\ne ','≠ ').replace(r'\widetilde','~').replace(r'\underset','sub').replace(r'\overset','sup').replace(r'\to ','→')
    s=re.sub(r'\\(?:hspace|vspace)\{[^{}]+\}', ' ',s)
    return s
for n in range(first,last+1):
    stem=f'{c}_scan{n:03}.tex'
    fr=Path('source/his_french',c,stem)
    en=Path('source/his_english',c,stem)
    if not fr.exists(): continue
    raw=fr.read_text().splitlines()
    trans=en.read_text().splitlines() if en.exists() else []
    # Some translations wrap TeX at different positions. Compare the entire page.
    f=clean('\n'.join(raw))
    e=clean('\n'.join(trans))
    print(str(n)+' FR '+f)
    if not trans:
        print('EN absent');continue
    a=re.findall(r"\w+|[^\w\s]",f);b=re.findall(r"\w+|[^\w\s]",e)
    parts=[];i=0
    for z in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        if z.size<5 and z.size:continue
        if i<z.b:parts.append(' '.join(b[i:z.b]))
        if z.size:
            parts.append('◊')
        i=z.b+z.size
    print('EN '+' '.join(parts))
