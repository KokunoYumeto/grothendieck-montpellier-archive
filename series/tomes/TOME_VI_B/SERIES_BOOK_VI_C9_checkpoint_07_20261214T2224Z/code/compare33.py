"""Scope of the local literature comparisons for the dimensional and poset tests."""
from pathlib import Path
import csv,re
B=Path(__file__).resolve().parents[1]
S=B.parents[2]/'source_b'
terms={
 'moduli':r'Charney.{0,9}Lee|multicurve|multicourbe|groupes? de Teichmüller',
 'forget':r'(?:forgetting|forgetful|oubli)[^\n.]{0,100}(?:mark|puncture|point|marqu)|point.pushing',
 'torus':r'outgoing lift|incoming lift|bridge obstruction|twist (?:kernel|difference)|Dehn twist',
 'linear':r'additive (?:presheav|functor|relative categor|locali[sz]ation|model categor)|Dold.{0,5}Kan|simplicial locali[sz]ation',
 'path':r'pointed (?:path|enrichment|composition)|smash (?:enrichment|composition)|zero.(?:path|leg|edge)|stabilized.path'
}
queries={k:re.compile(p,re.I) for k,p in terms.items()}
with (B/'records/moduli33/corpus.tsv').open('w') as f:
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

