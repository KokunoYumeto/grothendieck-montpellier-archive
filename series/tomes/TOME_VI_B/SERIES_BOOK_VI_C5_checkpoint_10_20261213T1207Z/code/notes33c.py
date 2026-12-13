from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')




D=B/'records/independent_linear33'
for k in ['DECISIVE_STEPS','NOTATION']:
 add(k,'Pointed and linear paths, Chapter 11',(D/(k+'.md')).read_text())
add('DECISIVE_STEPS','The resolution and the second calculation of the controls',r"""
The degeneracy of the third edge of the triangle in 11.3 is essential for identifying a relation between two homotopies. Without fixing the vertices one only compares the groupoids up to transport. For 11.5 the square-zero construction fails its test if the zero point is isolated from the Eilenberg–Mac Lane component. For 11.12 the third coordinate of a composite has sign determined by the degree of the later map. Resolving the truncated inputs lets a nontrivial first Tor group survive the test with coefficients over Z/4. For 11.13 the direct ordinal-cylinder argument transports all matrices, not just the operations on components. Tests in code/linear33tests.py used a transfer matrix for the two stages, normalized diagrams for the based square, and coefficient matrices with known reduction multiplicities for the rank-two actions. The 384 normalized commuting squares include 132 changes if the two difference conditions are discarded. Of 131,072 one-factor tests, 73,728 detect tensor reversal without the symmetry.
""")
add('NOTATION','XI in the book and IX in the manuscript',r"""
Here Chapter 11 denotes the modern book chapter. IX refers to the dossier in 157-3. A cohomological degree −i corresponds to homological degree i. Cohomological suspension is shift by +1. In the product of 11.12–11.14 the later arrow acts on the left. The sign of an interchange of degrees r,s is (−1)^(rs). Quillen's indexed arrows run from the first specified vertex to the second. The Cartesian unit is a point, the smash unit is the pointed two-element set. A.28 of BISITE and the finite-shape extensions will be treated with their own diagrams. For the labels of PATHS C.3–10 see records/linear33/PLACEMENT.tsv.
""")
add('REPORT','Pointed and linear paths',r"""
PATHS C.3–10, 11.1–14, including 617.2 and 617.3 and integration rows 282 and 283. The new chapter gives the actual comparisons, the direct and projective-generator arguments and a categorical obstruction with strictly based transformations. Source proofs, separation of variants, primary locators, historical events, and same-model evidence are in records/linear33 and records/independent_linear33. In particular the count of settled original questions is not increased for any alternate proof or variant.
""")
add('TOME_PLAN','The comparison chapters',r"""
Chapter 11 now connects IX with the paths in Chapter 4. Integrate rectification next to the diagram comparisons, and the slice and cofiber tests with the earlier intrinsic exactness results. The separate working proofs of the group resolutions are under comparison. Keep A unopened in the continuing work.
""")
add('OPEN_DECISIONS','The two pointed conventions in IX',r"""
Using strictly based functors on the actual stages gives ind-objects. Under that convention even the left unit and zero absorption can be incompatible. A second construction keeps a class of paths at the base and gives product operations in the categorical variant. Pointed spaces admit the stronger smash pairing. We state all of these separately so that the integration entry for full realization and the final-padding sequence is identifiable. Similarly the subcategory clause for marked arrows is used exactly where substitutions compose them. For Walde's Example 2.3.4 we restrict the correction to the version of the actual text seen.
""")
add('GATES','The pointed and linear chapter',r"""
The fourteen chapter labels match the two auxiliary files. The volumes now have 1,057 and 1,075 pages. I inspected all eight contact sheets of the page sets including all of the new chapter, 37 physical pages of each edition. The 396 active annotations have exactly 393 distinct destinations and there are 362 integration labels in each PDF. See records/linear33/PRODUCTION.json and the complete build audit. The completion command still reports six inventory-field problems.
""")
add('REFEREE','Pointed and linear methods',r"""
The actual comparison at the joint is supported on both vertices incident with the prescribed backward identity. It must agree with the path choice in the quotient spaces. An identity component at the second of the two vertices fails the square test. This affects neither the existence of the pointed ind-objects nor the corrected smash comparison. The negative categorical variant uses strictly based transformations, including identity at the base of a comparison. I checked the invariant from the proposed example independently of its proof. The appendix of tests distinguishes the removal of either difference condition from the stated criterion. For complexes I checked the signs in the dg category of arrow triples, the source of the derived tensor comparison and both orders of the enrichment argument. See records/linear33/COMPARISON.md.
""")
add('records/HOW_THE_RUN_WORKED','Pointed and linear paths',r"""
The two workers were instances of GPT-6 Astra (OpenAI), ChatGPT Pro mode. The timestamps and previous exposure of the root and linear33 are recorded in records/linear33 and records/independent_linear33. Both supplied integration proofs were compared after the own derivations. Author and provenance details for those inherited checks remain in CHECK_EVENTS.tsv. The separate readings of IX include the images for manuscript pages 19 and 23. This work inspected selected pages. The two published-source numbering conventions of Groth are kept distinct.
""")

