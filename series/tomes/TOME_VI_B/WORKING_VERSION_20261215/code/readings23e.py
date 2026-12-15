from pathlib import Path
import csv,json
B=Path(__file__).resolve().parents[1];P=B/'LITERATURE.tsv'
def rows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
lit=rows(P);t={x['key']:x for x in lit}
for k,l in {'Stacks08ZU':'Theorem 5.14.4, Tag 08ZU; compactness of the product in 1.211–212.','Stacks086J':'Lemma 4.21.7, Tag 086J; cofiltered inverse system of finite sets in 1.213.','PursuingStacks134Limits':'Proposition 1(iii), typescript p. 214, scan 28; Proposition 3, typescript p. 227, scan 41. Diagonal test in §1.22.'}.items():
 x=t[k];x.update(access_tier='a',scope=l,reading_record='records/limits23/COMPARISON.md; records/independent_limits23/source_hashes.tsv')
save(P,lit)
f=B/'READING_FLAGS.tsv';r=rows(f)
if not any(x['page_file']=='157-3_scan139.tex' and x['line']=='40' for x in r):
 r.append(dict(cote='157-3',page_file='157-3_scan139.tex',line='40',transcription_has=r'W_{/p_!H}',likely_reading=r"U'_{/p_!H}",why="XII, ms. 88, Definition 1(a). The tall U and the short mark following it agree with the base in the preceding line, and the edition p. 63 gives U prime. The English reading already lists the alternative. The class of equivalences W cannot be the base of this presheaf. Distinguish the separate unprimed U at line 19.",how_sure='likely'))
save(f,r)
print(len(lit),len(r))
