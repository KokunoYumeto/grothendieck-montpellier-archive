"""Scope of the local literature comparisons for the dimensional and poset tests."""
from pathlib import Path
import csv,re
B=Path(__file__).resolve().parents[1]
S=B.parents[2]/'source_b'
terms={'relation':r'first relation|tensor presentation|indecomposables of (?:the )?homology',
'ordinary':r'ordinary (?:derived|homotopy) categor|graded endomorphism algebra|Massey.*(?:matrix|matric)|Massey.*Toda',
'bifib':r'bifibration|strongly proper|fortement propre|comma replacement|fibration replacement',
'alternation':r'alternating (?:comma|replacement)|strict bifibration|filtered colimit[^.\n]{0,100}fibration',
'lift':r'(?:proper|smooth|propre|lisse)[^.\n]{0,65}(?:smooth|proper|lisse|propre)',
'coefficient':r'(?:exodromy|constructible sheaf|presentable coefficient|constructible coefficient)',
'strate':r'Alexandrov (?:space|topolog)|homotopy link|holink|exit.path categor'}
queries={k:re.compile(p,re.I) for k,p in terms.items()}
with (B/'records/strataDE32/corpus.tsv').open('w') as f:
 writer=csv.writer(f,delimiter='\t',lineterminator='\n')
 writer.writerow(['file','term','hits','line'])
 for root in ('field','our_papers','library','ours','draft'):
  n=0
  for p in sorted((S/root).rglob('*')):
   if not p.is_file() or p.suffix not in ('.txt','.md','.tex','.tsv','.bib'):continue
   n+=1
   txt=p.read_text(errors='replace')
   for k,pat in queries.items():
    m=pat.search(txt)
    if m:writer.writerow([p.relative_to(S),k,sum(1 for x in pat.finditer(txt)),1+txt.count('\n',0,m.start())])
  print(root,n,flush=True)
