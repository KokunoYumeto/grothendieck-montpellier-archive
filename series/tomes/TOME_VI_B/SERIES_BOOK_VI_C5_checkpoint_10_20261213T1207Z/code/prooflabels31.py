from pathlib import Path
B=Path(__file__).resolve().parents[1]
for f in ['F_ORDINARY','space_recovery']:
 p=B/'chapters'/(f+'.tex')
 t=p.read_text()
 for k in (['thm:re31-ordinary'] if f=='F_ORDINARY' else ['thm:galf31-space-over','thm:galf31-rigidity']):
  mark='We prove the assertions separately.' if f=='F_ORDINARY' else r'\begin{proof}[Proof of Theorem~\ref{'+k+'}]'
  assert t.count(mark)==1
  t=t.replace(mark, (r'\label{'+k+':proof}\n'+mark) if f=='F_ORDINARY' else (mark+'\n'+r'\label{'+k+':proof}'))
 p.write_text(t)
