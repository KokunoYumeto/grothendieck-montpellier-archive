#!/usr/bin/env python3
"""Root reader's zeta/GRH source records and independently checked duality flag."""
from pathlib import Path
import csv,re
P=Path(__file__).resolve().parents[1];R=P/'records'
def read(name):
 with (R/name).open() as f:return list(csv.reader(f,delimiter='\t'))
def write(name,rows):
 with (R/name).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(rows)
def add(name,rows):
 z=read(name);keys={r[0] for r in rows}
 write(name,[z[0]]+[r for r in z[1:] if r[0] not in keys]+rows)
z=read('LITERATURE_ROOT.tsv')
for r in z[1:]:
 if r[0].startswith('Alpöge, L., & Claude.'):
  r[0]='Alpöge,L.,Claude,Sernau,L.,and Anthropic collaborators. (2026). Shorter Lean proof of RH and Dirichlet GRH.'
  r[1]='Five formal statements; full TheoremsA/B/C assembly, main inequality, one-sided estimate and zero criterion; selected local, archimedean, spanning, twisting and determinant-height proof ranges.'
  r[3]='https://github.com/lsernau/grh-lean; Statements,GUIDE,MainInequality,OneSidedBound,ShortAndEnough,LongForms,ZeroCriterion complete. Selected upstream exact line ranges and hashes in audit/ROOT_LITERATURE_READINGS.md and FETCHED_SOURCES.tsv. No local full build.'
write('LITERATURE_ROOT.tsv',z)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
 ['Milne,J.S. (2013). Lectures on étale cohomology. Version2.21.',
  'Sections27–30,33: trace/rationality, duality/functional equation, coefficient L-functions and complete explanatory Weil-proof chain.',
  'sec:zeta-current','https://www.jmilne.org/math/CourseNotes/LEC.pdf; pp154–183,193–196 read; SHAac4f122f371d38a44c58c296b7dbf88081d89d2de2334070bff3606771c01077. Title dateMarch22,2013 verified. Main rationality input separately read in Deligne.'],
 ['Deligne,P. (1974). La conjecture de Weil.I. Publications Mathématiques IHES43,273–307.',
  'Theorem1.6,Lemma1.7; proof architecture of3.2 and5.10 from Milne; original6.1–6.13 and7.1–7.3 full rationality and final amplification proofs.',
  'sec:zeta-current','https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf; originalpp273–277 and294–301 used ranges read, not wholepaper. SHA8392b345d4854e6dc55fb42cfc0b616d941935983723627237239a87348f42e5.'],
 ['Lean FRO and Mathlib Initiative. (2026,November21). Lean verification of the Riemann hypothesis.',
  'Joint certificate: correct Mathlib statement, compilation, statement comparison and independent proof-kernel verification.',
  'sec:zeta-current','https://leanprover-community.github.io/blog/posts/riemann-hypothesis/; entire primary statement read.'],
 ['Sutherland,A. (2026,November27). Verification files for the shorter Lean proof of RH and GRH for Dirichlet L-functions.',
  'Readable/compact commit72fead10 checks; five statements; Schoenfeld consequence and equivalent formal theorem.',
  'sec:zeta-current','https://math.mit.edu/~drew/shortgrh/; summary,complete verification table,statement definitions and Schoenfeld section read. No local build represented.']
])
z=read('FIELD_ROOT.tsv')
z=[z[0]]+[r for r in z[1:] if not r[0].startswith('GRH Lean FRO')]
write('FIELD_ROOT.tsv',z)
add('FIELD_ROOT_ADDITIONS.tsv',[
 ['Alpöge–Claude;shorterGRH;lsernau/grh-lean','2026-11-25','Formalized theorem; independent public statement and proof checks completed',
  'Include RH and all Dirichlet GRH, full principal A/B/C mechanism and zero exclusion; no broader automorphic GRH claim',
  'sec:zeta-current','Complete primary assembly modules and selected upstream proofs read; all exact scopes recorded. Public LeanFRO/Mathlib/Sutherland/Rubinstein reports inspected; no local whole-project rebuild.'],
 ['LeanFRO–Mathlib;RHcertificate','2026-11-21','Primary formal-proof certification',
  'Include as standing evidence for the original theorem','sec:zeta-current',
  'Entire joint statement read. Its four criteria and exact Mathlib comparison recorded; proof understanding distinguished from certificate.'],
 ['Sutherland;shortGRHverification','2026-11-27','Independent public computation/formal certificate',
  'Include shorter-proof verification and formal Schoenfeld consequence','sec:zeta-current',
  'Full summary/table and Schoenfeld section read. Smaller-machine readable run was interrupted for memory, not a proof rejection; completed larger-machine and compact runs passed.'],
 ['Rubinstein;shortGRHoutlinev1.5','2026-11-27','Author-hosted explanatory guide; main A/B/C proofs explicitly outlined only',
  'Considered; rely on primary Lean proof for the principal arguments, not on this guide as their full proof',
  'sec:zeta-current','Primary author webpage read completely; PDF not used as a proof-read source. https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/.'],
 ['ClayMath;Millenniumupdate','2026-12-04','Primary institutional news lead',
  'Exclude prize-status discussion from mathematical exposition','sec:zeta-current',
  'Primary search result considered; direct open failed. No prize decision or proof claim inferred from the inaccessible page.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
 ['GRH2026:A-B-C-main-zero','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
  'Complete A/B/C assembly and final zero reduction read; selected upstream derivative-size, local-index, second-moment, Selmer-twist and compressed-operator arguments inspected. Factor2 on denominator index, positivity D, almost-basis deficit, place-dependent twists and all large-H cancellations checked. Formal theorem standing relies on independently published certificates, not a local rerun.'],
 ['Deligne1974:weights-and-trace','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','carried as background without fault found',
  'Milne complete selected trace/purity proof ranges plus original Deligne rationality/final sections read. Arbitrary invariant-subquotient rationality not assumed. Geometric Frobenius, compact support, Tate twists and tensor-power exponent sharpening checked.'],
 ['sec:zeta-current:examples','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','computation or formal certificate',
  'A1/P1/Gm determinants checked; E/F5 point count8,trace-2,reciprocal roots-1±2i,extension counts32/104 computed. Psi100=94.0453112293574 versus bound8.43823292052217 calculated from all prime powers. Numerical illustration is not proof of the bound.'],
 ['MondalBalaji2026:Theorem5.4:untwisted-duality','2026-12-04','GPT-6 Astra Pro;/root;non-author of quadratic-algebra section','independent re-proof',
  'PASS independent diagnosis: depositedarXiv2602.16815v1pp30–31read and originalp31imageviewed. OnP1,E=O(-1)^2,L=O,classicalforms haveH0(O2)^3=k9 while forms onEdual haveH0(O(-2))^3=0. Canonical rank2adjugate targetsL⊗det(E)^(-2),so local formulas do not glue withLfixed. Only inspectedv1Theorem5.4refuted; no claim about unavailable subscription finaltext or mainClifford-pairclassification.']
])
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R38':r[1]='119/203–204,225–226'
 if r[0]=='W-R34':r[1]='119/200–202,220–222'
write('IDEAS_ROOT.tsv',z)
p=P/'sections/r29_zeta_functions.tex'
s=p.read_text();s=re.sub(r'\\texttt\{(New/[^}]+)\}',r'\\path{\1}',s);p.write_text(s)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Zeta/GRH completed reading,4December2026\nMilneEtaleversion2.21March22,2013(titleverified),pp154–183,193–196read. OriginalDeligne1974pp273–277,294–301read at full used ranges; sections6and7complete, including rationality and tensor amplification. MainInequality,OneSidedBound,Statements,GUIDE,ShortAndEnough,LongForms,ZeroCriterioncomplete. UpstreamLocalDivisibility1–80,190–528; ArchimedeanSize1–74,74–190,290–460,497–565; SpanningTheoremheader,93–190,244–368; FitTwistsExistheader,232–264,326–535; LiftVolumeHeight1–90,207–289,390–443,485–781. Omitted line intervals are not counted read. These give the complete principal assembly with selected upstream full proof units; no claim of reading or rebuilding the entire803module dependencyclosure. Sutherlandsummary/table/statements/Schoenfeldsection,LeanFROjointstatement,andRubinsteinprimaryauthorpage read. NoRubinsteinPDFproofreadingclaimed. Publicreports certify theorem;thisreadingexplainsthemechanism. MondalBalajidepositedpp30–31andp31image independentlychecked; see separateaudit.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,zeta functions and currentRH\nQueries:GRH November2026 shorter proof verification; site:math.mit.edu/~drew/shortgrh; site:leanprover-community.github.io Riemannhypothesis2026; MichaelRubinsteinshortGRHNovember27; DeligneWeilI1974original; MilneEtalecohomologytraceWeilproof. IncludedformalDirichletGRHwithprimarycodeandindependentcertificates. TodayClayupdate consideredbutdirectopenfailed;prizeadministrationnotused. Other conventional accounts surfaced but not read/relianceexcluded. ExactprimaryURLs/hashes inFETCHED_SOURCES. No claim searchesexhaustallzeta literature.\n')
