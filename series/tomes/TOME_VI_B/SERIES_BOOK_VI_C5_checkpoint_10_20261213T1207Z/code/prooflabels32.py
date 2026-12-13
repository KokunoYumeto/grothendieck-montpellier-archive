from pathlib import Path
p=Path(__file__).resolve().parents[1]/'chapters/link.tex'
t=p.read_text()
if r'\label{ex:link32-flag:proof}' not in t:
 assert 'already see the issue among nerves. Use three successive' in t
 p.write_text(t.replace('already see the issue among nerves. Use three successive',r'already see the issue among nerves. \label{ex:link32-flag:proof}Use three successive'))

