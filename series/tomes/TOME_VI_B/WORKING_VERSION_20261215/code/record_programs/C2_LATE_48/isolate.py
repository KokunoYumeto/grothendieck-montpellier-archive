from pathlib import Path
from datetime import datetime,timezone
import re,hashlib
d=Path(__file__).resolve().parent
source,=(d.parents[3]/'input/new/txt').glob('03*tex.txt')
body=source.read_text()
selection=('ce:rc48-mathew','thm:rc48-orbits','cor:rc48-covers','cor:rc48-unit')
matches=[m for m in re.finditer(r'\\begin\{(theorem|counterexample|corollary)\}.*?\\end\{\1\}',body,flags=re.S) if any('\\label{'+lab+'}' in m[0] for lab in selection)]
assert len(matches)==4
print(datetime.now(timezone.utc).isoformat(),source.name,hashlib.sha256(source.read_bytes()).hexdigest())
for m in matches:
    assert '\\begin{proof}' not in m[0]
    print('\nLines',body.count('\n',0,m.start())+1,'to',body.count('\n',0,m.end())+1)
    print('\n'.join(line for line in m[0].splitlines() if line.strip()))
