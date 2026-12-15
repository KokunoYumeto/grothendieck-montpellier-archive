from pathlib import Path
import re
source=Path('../independent_POG41/chapter.tex').read_text()
lines=source.splitlines()
def section(a,b):
    return '\n'.join(f'{i+1}: {lines[i]}' for i in range(a-1,b))
for m in re.finditer(r'\\begin\{(theorem|definition)\}.*?\\end\{\1\}',source,re.S):
    n=source.count('\n',0,m.start())+1
    print(section(n,n+m.group(0).count('\n')))
