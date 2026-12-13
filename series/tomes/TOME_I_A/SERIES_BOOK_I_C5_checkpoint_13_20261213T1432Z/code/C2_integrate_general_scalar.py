"""Bind the complete two-occurrence theorem, retaining every checked method."""
from pathlib import Path
import csv,json,re,hashlib,datetime,shutil
R=Path(__file__).resolve().parents[1];REC=R/'records/C2_INTEGRATION'
S=Path('/tmp/series_book_i_c2/fresh_integer_coefficient_recovery')
D=REC/'INTEGER_COEFFICIENT_FULL';D.mkdir(exist_ok=True)
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2; /root/integrate_tome_a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:
  rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
copied={}
for p in S.iterdir():
 if p.is_file() and p.suffix in ['.md','.json','.tex']:
  q=D/p.name
  if q.exists():assert q.read_bytes()==p.read_bytes(),p
  else:shutil.copyfile(p,q)
  copied[p.name]={'bytes':p.stat().st_size,'sha256':sha(p)}
assert sha(D/'FINAL.md')=='51a53fa9b3eb1d1f2d959f58ba4d11f5afeeec785990934cea223ed0a29a8373'
assert sha(D/'integer_coefficient_full.tex')=='8142d84153fc84fa92051f04be1a8b2ac8a523aa7d3d96d7a717e0489e7fdc13'
source=REC/'INTEGER_GENERAL_SOURCE_METHODS_RECONSTRUCTED.tex'
assert sha(source)=='6771af72447beecd94a96776750b6cbdd9fb2bdda01403bdc5f27e5be023fc28'
chapter=R/'chapters/10_integer_coefficient_full.tex'
chapter.write_text((D/'integer_coefficient_full.tex').read_text()+'\n'+source.read_text())
t=R/'TOME.tex';text=t.read_text()
if r'\input{chapters/10_integer_coefficient_full.tex}' not in text:
 text=text.replace(r'\input{chapters/10_integer_scalar_tensor.tex}',r'\input{chapters/10_integer_scalar_tensor.tex}'+'\n'+r'\input{chapters/10_integer_coefficient_full.tex}');t.write_text(text)
review=REC/'INTEGER_GENERAL_COMPLETE_DERIVATIVE_REVIEW.md'
review.write_text(f'''# Full relative tensor theorem: current distinct derivative review

Actual complete reading and finalization: {NOW}. Reader: {WHO}.
The independent18096-byte derivative, root's16364-byte source-method
supplement, the complete preceding conditional-tensor/plethory proofs, and
the exact current target statement with definitions at lines1192–1220 were
read. Verdict: PASS every clause, with the precise boundaries below.

## Full statement and independent scope

The printed main binding is c2scalar:full-relative-comparison. It includes
beta, every theta_n, the unique compatible biring and ordinary-substitution
plethory, and the Noetherian/projective sufficient cases. The beta-only
support theorem c2scalar:general-comparison is not silently substituted for
that full scope. Exactly the two already approved old full-theorem IDs join
this main label. The older E variant's Noetherian assertion is a specialization
of the current finite-evaluation formulation, as recorded in its immutable
historical adjudication; that old proof is not newly called checked.

The exact fresh scalar FINAL was sealed06:59:59.662457, before target access
07:02:04.248306. It supplies the missing arbitrary-ring coefficient gate
under both alternatives. Root's earlier immutable scalar/tensor FINAL had
already proved the explicitly conditional tensor and plethory arguments;
it remains PARTIAL for the then-missing general beta step. These distinct
executions and scopes are combined, not merged into a falsely enlarged old
FINAL. The original scalar INITIAL body was lost; its metadata survives,
and no actual old INITIAL–FINAL diff is fabricated. The exact final proof
body and its native seal are present. Incidental AI source-outline exposure
and all source limitations remain in the worker's recovery/comparison record.

## Independent coefficient methods

The complete earlier distinct FINAL review is preserved in
INTEGER_COEFFICIENT_FULL_DISTINCT_REVIEW.md. The derivative retains all its
arguments. Monic localization makes the coefficient algebra a summand through
an R-linear Laurent-coefficient retraction, not a ring retraction. The null-
coefficient ideal yields both I²L=0 and L=IL, with the product kernel or finite
evaluation rows supplying L⊂IF. All tensor injections use flat B, U or C;
none silently uses flatness of S. The finite-residue alternative retains
finite generation of the local maximal ideal and the explicit monomial
exponent producing a nonzero socle. Its scalar socle injectivity contradiction
is complete. The domain conductor proof remains a third method and really
allows nonflat product S. The worker read all three Call pages; this reviewer
does not claim a new reading of that paper.

## Distinct source annihilator method

K is an S-flat direct summand via the coefficient section. Under ML it is
also ML over S. For each z, the degree-bounded determinant ideal J kills z.
For u in Ann(J), the monic polynomial H makes multiplication by u on S
factor through flat B; tensoring the inclusion B→S[X] through that
factorization shows Ann(J)K=0. Flatness and the product injection identify
Ann_K(J) with Ann_S(J)K. Under finite E, determinant multilinearity gives
a finite generating family for J, so only a finite product is used. The
d=1 empty determinant equals1 and creates no exceptional gap. This is a
post-target source-aware alternative, retained in full, not credited to the
earlier independent coefficient reconstruction.

## Tensor powers, biring and composition

Both induction orientations were checked. The first tensors the one-variable
evaluation kernel by B^(n-1), using tensor stability of the flat ML condition
or finitely many rows at each degree. The second tensors the whole n-variable
kernel by B; finite Cartesian grids span all bounded multidegree evaluation
rows. Filtered unions then recover the full actual-polynomial module. Beta
identifies the ambient modules and makes all tensor powers inject into their
scalar extensions. Polynomial identities determine the co-operations and
check every biring diagram. The composition-product relations are respected
by substitution, including inner-addition/inner-multiplication relations.
The generator identities and scalar-extended polynomial algebra show the
unique compatible plethory structure. The represented comonad formula has
the correct order phi(g composed with f). The two-product refinement needs
only copies of S and S/R indexed by R; finite Cartesian powers have that
cardinality when infinite and give finite products otherwise.

## Both separating examples

For regular nonunit t with R/t a finite field, (0,X^q−X) supplies nonflatness.
The element ((X^q−X)^2/t,0) is in B and gives a nonzero beta kernel class:
divisibility by t would contradict the distinct residues of U(0)^2 and
U(t)^2. The mixed-difference obstruction to coaddition is −t modulo t².
The calculation uses q∈tR and regularity of t; it applies without silently
assuming R local. For infinite residue field, Vandermonde is invertible
modulo t^N, and denominator cancellation proves B=R[X].

For R=Z+xQ[x], S=Q(x)×Q, the mixed tensors vanish and the closed component
has nonzero (x−1)-torsion, excluding an embedding in a flat R-module. Newton
differences put the binomial coefficients in R. Evaluation at every integer
identifies the second polynomial component, giving the asserted free basis.
The leading coefficient1/2 proves strict containment of R[X]. Thus this
positive example is not the earlier flat-overring case. All example proofs
are retained without automatically admitting other inventory IDs.

Root's freshly executed Fraction/binomial and p=2,3,5,7 controls have their
actual07:11 timestamps in the reconstructed control receipt. They test the
stated finite identities and negative controls, not universal theorem scope.
No final central PDF or visual PASS is asserted in this proof receipt.
''')
ids=['E:VOL_III_D_SCHEMES_papers:thm-epi-integer-valued','PAPER:6ba9f71f11ac:thm-epi-integer-valued'];label='c2scalar:full-relative-comparison'
save(REC/'UNIT_MANIFEST_INTEGER_GENERAL_FULL.json',[[label,chapter.name,['relative integer polynomials: thm-epi-integer-valued'],ids]])
save(REC/'INTEGER_GENERAL_COMPLETE_INTEGRATION_RECEIPT.json',{'at':NOW,'reader':WHO,'exact_ids':ids,'primary_printed_label':label,'beta_support_label':'c2scalar:general-comparison','chapter_sha256':sha(chapter),'review_sha256':sha(review),'copied_authored_evidence':copied,'historical_adjudications_unchanged':True,'initial_body_missing_disclosed':True,'all_valid_methods_retained':['coefficient algebra/null ideal','finite-residue socle','domain conductor','source AnnJ','both tensor orientations','full categorical plethory','two-product refinement','negative closed-component example','free positive example'],'build':'pending central build'})
ef=['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids']
events=[]
def ev(date,who,typ,outcome,scope,evidence,indep):events.append(dict(statement_id=label,date=date,who=who,type=typ,outcome=outcome,scope=scope,evidence=evidence,independence=indep,linked_statement_ids=label+';c2scalar:general-comparison'))
ev('2026-12-11T06:59:59.662457+00:00','GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_q27_full','statement-only scalar FINAL','PASS beta under ML and finite E for arbitrary rings','Scalar coefficient clause only; full original theorem also needs separately checked tensor/plethory clauses.','records/C2_INTEGRATION/INTEGER_COEFFICIENT_FULL/FINAL.md; FINAL.seal.json','Actual pre-target FINAL. Original INITIAL body lost; exact chronology/metadata and incidental search exposure disclosed in POST_FINAL_COMPARISON.md.')
ev('2026-12-11T07:04:40.877807+00:00',WHO,'distinct complete FINAL review','PASS all three independent coefficient methods','Full arbitrary-ring beta, both alternatives; stronger domain specialization.','records/C2_INTEGRATION/INTEGER_COEFFICIENT_FULL_DISTINCT_REVIEW.md','Source-aware distinct reading; no new blind proof.')
ev(NOW,WHO,'full combined derivative and exact statement review','PASS full two-occurrence theorem','Beta, all theta_n, biring/plethory uniqueness and sufficient cases; all retained methods and examples.','records/C2_INTEGRATION/INTEGER_GENERAL_COMPLETE_DERIVATIVE_REVIEW.md; INTEGER_GENERAL_COMPLETE_INTEGRATION_RECEIPT.json','Source-aware. Full independent component coverage is described exactly; no enlargement of root’s old partial FINAL.')
write(REC/'INTEGER_GENERAL_FULL_CHECK_EVENTS.tsv',ef,events)
print(json.dumps({'at':NOW,'occurrences':2,'units':1,'chapter_bytes':chapter.stat().st_size,'chapter_sha256':sha(chapter)}))
