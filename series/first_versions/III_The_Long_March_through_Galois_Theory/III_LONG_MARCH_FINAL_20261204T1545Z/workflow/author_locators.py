"""Replace local assembly filenames in book prose with the section titles of the articles."""
from pathlib import Path
import re
vol=Path('source/volumes/VOL_I_A_TOWER/papers')
arithmetic=Path('working/source-recovery/original-arithmetic')
def braced(s,i):
 depth=1
 for j in range(i,len(s)):
  if s[j]=='{':depth+=1
  if s[j]=='}':
   depth-=1
   if not depth:return s[i:j]
 raise ValueError(s[i:i+80])
def head(n):
 paths=list(arithmetic.rglob(n))+list(vol.glob('*_v2/'+n))+list(vol.glob('*/'+n))
 if n=='integral.tex':paths=[vol/'integral_modular'/n]
 contents=paths[0].read_text()
 m=re.search(r'\\(?:section|subsection)\*?\{',contents)
 out=braced(contents,m.end())
 return re.sub(r'\\texorpdfstring\{([^{}]+)\}\{[^{}]+\}',r'\1',out)
for p in Path('deliver/book/galois').glob('*.tex'):
 s=p.read_text()
 s=re.sub(r'\\texttt\{([^}]*\.tex)\}',lambda m:'“'+head(m[1].replace('\\_','_'))+'”',s)
 s=re.sub(r', (?:proof in )?lines \d+[–-](?:\d+|end)(?: of the supplied source)?','',s)
 s=s.replace('supplied Tower paper','volume I-A manuscript in preparation').replace('supplied Tower volume','volume I-A manuscript in preparation').replace('supplied expanded Tower paper','expanded volume I-A manuscript in preparation').replace('enlarged Tower paper','enlarged volume I-A manuscript in preparation')
 s=s.replace('}, Tower, expanded version','}, volume I-A manuscript in preparation, expanded version').replace('}, Tower,','}, volume I-A manuscript in preparation,')
 p.write_text(s)
