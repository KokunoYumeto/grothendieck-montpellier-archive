from pathlib import Path
import re,json,hashlib
A=Path('SERIES_BOOK_III_C6/TOME_III_A');p=A/'chapters/01ag_normalized_cubic_rotation.tex';s=p.read_text();seen=[]
def fix(m):
 label,body=m.group(1),m.group(2)
 restored=r'\['+body+r'\]'
 at=restored.rfind(r'\[')
 bodylast=restored[at+2:-2]
 seen.append((label,bodylast.strip()[:110]))
 return restored[:at]+r'\begin{equation}'+'\n'+r'\label{'+label+'}'+bodylast+r'\end{equation}'
s=re.sub(r'\\begin\{equation\}\s*\\label\{(eq:aq-ncw-alt-[^}]+)\}(.*?)\\end\{equation\}',fix,s,flags=re.S)
s=s.replace('GPT-6 Astra (OpenAI), ChatGPT Pro mode, worker\n\\texttt{normalized\\_cubic\\_fresh}, derived this proof from the statement','A separate GPT-6 Astra (OpenAI), ChatGPT Pro mode, worker derived\nthis proof from the statement')
s=s.replace('The pure conjugator in \\eqref{eq:aq-ncw-alt-f} is unique.  This is\nProposition~\\texttt{prop:aq-cubic-pure-frame} in the permitted\n\\texttt{01aa\\_cubic\\_comparison.tex}.','The pure conjugator in \\eqref{eq:aq-ncw-alt-f} is unique by\nProposition~\\ref{prop:aq-cubic-pure-frame}.')
s=s.replace('These controls are retained in\n\\texttt{code/C6\\_normalized\\_HF1\\_fresh\\_controls.py}; they check the\nfinite and linear parts, while the topological steps are proved above.','These exact controls check the finite and linear parts;\nthe topological steps are proved above.')
s=s.replace('All group completions in this note','All group completions in this proof')
p.write_text(s)
p=A/'chapters/01ae_normalized_cubic_word.tex';s=p.read_text();s=s.replace('were checked exactly in\n\\texttt{code/C6\\_cubic\\_branch\\_filling\\_controls.py}.','were checked by exact symbolic computation.')
p.write_text(s)
for p in (A/'chapters').glob('01a[efgh]*.tex'):
 st=[];t=p.read_text()
 for m in re.finditer(r'\\begin\{([^}]+)\}|\\end\{([^}]+)\}|\\\[|\\\]',t):
  tok=m.group();n=t[:m.start()].count('\n')+1
  if m.group(1) or tok==r'\[': st.append((m.group(1) or 'DISPLAY',n))
  else:
   want=m.group(2) or 'DISPLAY';got=st.pop() if st else ('NONE',0)
   assert got[0]==want,(p.name,n,want,got)
 assert not st,(p.name,st)
print('Corrected display-boundary conversion; all new-section environment stacks balance. Label targets:')
for x in seen:print(x)
O=Path('build_C6_checkpoint_03')
hashes={str(p.relative_to(A)):hashlib.sha256(p.read_bytes()).hexdigest() for p in A.rglob('*') if p.is_file() and p.suffix in ['.tex','.bib','.cls','.sty'] and 'records' not in p.parts}
(O/'final_source_hashes.json').write_text(json.dumps(hashes,indent=2)+'\n')
