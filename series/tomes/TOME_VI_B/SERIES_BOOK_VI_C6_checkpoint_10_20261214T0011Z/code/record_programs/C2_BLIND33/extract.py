from pathlib import Path
import re,collections
root=Path('b/records/C2_BLIND33')
sources=[('05',1,3603),('03',7,227)]
for name,a,b in sources:
 text='\n'.join(next(Path('d').glob(name+'*')).read_text().splitlines()[a-1:b])
 env=collections.Counter(re.findall(r'\\begin\{([^}]+)\}',text))
 print(name,env)
 for i,line in enumerate(text.splitlines(),a):
  if re.match(r'^\\(chapter|section|subsection|begin\{(theorem|lemma|proposition|corollary|counterexample|definition))',line):print(i,line)
 statements=[]
 for m in re.finditer(r'\\begin\{(theorem|proposition|corollary|counterexample)\}.*?\\end\{\1\}',text,re.S):
    assert '\\begin{proof}' not in m[0]
    n=a+text[:m.start()].count('\n')
    statements.append(str(n)+'\n'+m[0].replace('\n\n','\n'))
 if statements:(root/(name+'_statements.txt')).write_text('\n\n'.join(statements)+'\n')
