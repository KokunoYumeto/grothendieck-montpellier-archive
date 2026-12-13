from pathlib import Path
import re,collections
rows=['folder\tcandidate\tfile\tnumber_of_hits']
keywords={'countable':r'non.?(?:closed|clos[eé]e?|ferm[eé]e?) (?:Quillen |de )?(?:model|modèle)|(?:retrac|saturat).{0,120}(?:Quillen|countable (?:co)?products?|dénombrable)|(?:Quillen|countable (?:co)?products?).{0,110}(?:saturat|retrac)','cart':r'quadrangul|cart\s*\(?5\)?|(?:pullbacks?|cartesian squares?).{0,60}(?:phase|ordinary homotopy category|binary products|quotient categor)|(?:phase[ds]? |binary products?.{0,85}|derived mapping spaces?.{0,50})(?:pullback|cartesian square)|(?:rigidi|cancell).{0,80}homotopy cartesian|weak kernels?','loop':r'diagonal.{0,60}(?:free loop|self.pullback)|loop (?:space|object).{0,80}diagonal|(?:pullbacks?|cartesian squares?).{0,65}(?:0.truncated|0.types?|homotopically discrete)'}
for folder in ['library','our_papers','ours','field','draft','notes']:
 for p in Path('input/B',folder).rglob('*'):
  if p.suffix not in ['.tex','.tsv','.md','.txt','.csv']:continue
  if p.stat().st_size>5000000:continue
  t=' '.join(p.read_text(errors='ignore').split())
  for k,v in keywords.items():
   n=len(re.findall(v,t,re.I))
   if n: rows.append(f'{folder}\t{k}\t{p}\t{n}')
Path('b/records/C2_Q_MORE/LOCAL.tsv').write_text('\n'.join(rows)+'\n')
print(collections.Counter(tuple(x.split('\t')[:2])for x in rows))
