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


V=R.parent/'categorical19'
def add(p,s):
 p=B/p
 with p.open('a') as f:f.write('\n\n## §§2.13, 4.32–33 and consequences · 10 December 2026 · '+NOW+'\n\n'+s.strip()+'\n')

lit=rows(B/'LITERATURE.tsv')
for r in lit:
 if r['key']=='CharneyRAAG':
  r.update(access_tier='a',source='https://arxiv.org/pdf/math/0610668v1',reading_record='records/independent_cat_colimit/PRIMARY.tsv',scope='Preprint pp.9–10 §§2.6–2.7 Theorem 2.6. Finite graphs only. Infinite unions and naturality are proved here.')
 if r['key']=='GrothendieckDerivateursIIEdition':
  r['reading_record']+='; records/kan19/COMPARISON.md';r['scope']+=' Edition p.26 including notes 51 and 52, ms.39–40; 157-1 scans 183–184 inspected separately.'
save(B/'LITERATURE.tsv',lit)
add('TOME_PLAN.md','''Ordinary coefficients now finish Chapter 2. The triangle, endpoint maps and colimits finish the current comparison part of Chapter 4. The relation to strict diagrams is explicit: finite CW tests extend along filtered colimits whereas nerves of finite categories need not. See records/overlaps19/DECISIONS.tsv for the 38 matched originals, with added proofs. There are 66 new source decisions since 18. Neither chapter is asserted complete.''')
add('DECISIVE_STEPS.md','''Restriction on finite sets sees a finite quotient diagram which has lost the base-change property. In the first proof the group and a point stabilizer both have trivial finite images, while a regular subgroup retains a quotient of order two. In the second proof the multiplicative torus over a union of odd finite-field degrees retains a quotient of order four. For the colimit criterion an integral cocycle detects a commuting torus killed by the comparison. The three-object method instead deletes a kernel in degree one from normalized chains and creates a class in degree two.''')

add('REFEREE.md','''Records/independent_kan_blind and independent_cat_colimit_blind document two separate re-proofs from the questions alone by the same model. The second uses different test categories, and is not a blind re-proof of the stronger free monoid statement. Exact endpoint methods, finite inputs, variants of proof, and the corrected 456 count are in records/independent_paths_second. Scope of prior readings is explicit in each comparison record. The transfer of ordinary base change to arbitrary coefficients was checked against both images as well as the edition. Instructions for reproducing the other proofs and tests are in the new record folders. No human expert adjudication is recorded.''')
add('NOTATION.md',r'''In Chapter 2 use \(P\) for finite sets only in the final counterexample, \(U\) for the underlying set, and \(\Delta\) for trivial action. Inversion identifies presheaf and covariant actions of groupoids. In Chapter 4 the diagrams \(M(Z)\) use free commutative monoids with finite support. Brackets in the normalized chains list arrows in order of traversal.''')
add('OPEN_DECISIONS.md','''Archival order incident. For the Tome B claim E:PATHS:A.8 a worker followed the source pointer in B integration line 285 and prematurely opened the Tome A archive three times read-only, checking names, an excerpt and index coordinates. Full scope and chronology: records/independent_cat_colimit/POST_FREEZE_SCOPE.md. The temporary extraction was removed and the worker stopped the access. No A edits, book work or admissions. Root only read the supplied B integration. The independent first working proof was frozen before that access. B provenance, citations and result links use B materials and the human sources. No separate A numbering is used. The order instruction remains active.''')
add('records/HOW_THE_RUN_WORKED.md','''The canonical comparison was attacked by two workers independently, producing cycles on free monoids and chains of categories with three fixed objects. Checking the integration index after those derivations showed an earlier proof of the general classification. That result is credited to the earlier AI work. The archive access deviation and response are recorded in OPEN_DECISIONS.md. Later packets in records/independent_* are not additional decisions.''')

