from pathlib import Path
import re,hashlib,csv
qs={
 'constants':r'constant (?:diagrams?|objects?|presheaves?)|diagrammes? constants?|objets? constants?|constant functor',
 'fibration':r'weak (?:fundamental )?locali[sz]ers?|localiseurs? (?:faibles?|fondamentaux)|contractible (?:bases?|categories)',
 'size':r'bounded (?:stages?|members?|objects?)|adapted (?:systems?|presentations?)|systèmes?.{0,14}adaptés?',
 'transfer':r'intrinsic (?:co)?fibrations?|universally weak|universellement faibles?|fibrations? faibles?',
 'labels':r'prime divisibility|torsion.free quotient|divisibilité|loop of diagrams|torus evaluation',
 'polar':r'Galois connection|bipolar theorem|théorème (?:du |des )?bipolair|polarit[éy]'}
q={k:re.compile(v,re.I)for k,v in qs.items()}
base=Path('input/B')
seen=[]
for dn in ['field','our_papers','library','ours','notes']:
 for p in sorted((base/dn).rglob('*')):
  if not p.is_file()or p.suffix.lower()not in ['.tsv','.tex','.txt','.md','.csv']:continue
  b=p.read_bytes();s=' '.join(b.decode(errors='replace').split())
  a=[sum(1 for m in x.finditer(s))for x in q.values()]
  seen.append([str(p.relative_to(base)),hashlib.sha256(b).hexdigest(),*a])
with open(Path(__file__).with_name('CANDIDATES.tsv'),'w')as out:
 w=csv.writer(out,delimiter='\t')
 w.writerow(['path','sha256',*qs]);w.writerows(seen)
print('Files',len(seen))
for k in ['field','our_papers','library','ours','notes']:
 a=[x for x in seen if x[0].startswith(k+'/')]
 print(k,len(a),[sum(r[j]>0 for r in a) for j in range(2,8)])
 print([x[0]for x in sorted(a,key=lambda r:-sum(r[2:7]))[:4]])
