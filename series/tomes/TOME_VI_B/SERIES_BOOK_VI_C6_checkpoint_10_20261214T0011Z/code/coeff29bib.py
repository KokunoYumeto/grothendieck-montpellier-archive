from pathlib import Path
import re
s=(Path('/tmp/SERIES_BOOK_VI')/'coefficients28/sources.bib').read_text()
out=[]
for old,key in [('EH5CGT2006','CGTCoeff28'),('EH5Przezdziecki2002','PrzezdzieckiCoeff28'),('FGHChristensen2024','ChristensenCoeff28')]:
 a=re.search(r'@\w+\{'+old+r',.*?\n\}',s,re.S)[0].replace(old,key)
 a=re.sub(r'^\s*note\s*=.*$', '',a,flags=re.M).replace('\n\n','\n')
 a=a[:-1].strip().rstrip(',')+',\n keywords={verified}\n}'
 out.append(a)
Path('records/coefficients28/addition.bib').write_text('\n\n'.join(out)+'\n')
