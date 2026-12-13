from pathlib import Path
import re, hashlib
folder = Path(__file__).resolve().parent
for f in ('bp','bp2','bp3'):
 x = (folder.parent/'C2_F14_NEXT'/(f+'.tex')).read_text()
 if f=='bp':
  lines=x.splitlines(True)[:103]
  x=''.join(lines)
 x=re.sub(r'\\begin\{proof\}.*?\\end\{proof\}','',x,flags=re.S)
 pieces=[m[0] for m in re.finditer(r'\\begin\{(lemma|corollary|proposition|definition)\}.*?\\end\{\1\}',x,re.S)]
 if f=='bp':
  pieces=[''.join(lines[15:26]),pieces[0],''.join(lines[54:86]),pieces[1]]
 y='\n\n'.join(pieces)+'\n'
 assert r'\begin{proof}' not in y
 (folder/(f+'.statements.tex')).write_text(y)
 print(f, hashlib.sha256(y.encode()).hexdigest())
 print(y)
