"""Manually authored after reading all 34 selected raw GIT leaves; execute once."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def ap(n,rows):
    with (R/'records'/n).open('a') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
ap('SOURCES_READ_DOCUMENTS.tsv', [[
 'sec:git',
 'Cote36 scans053,055; cote34 scans204,206,210,208,202; cote11 scans032,028,030,026,024,022,020,018,016,014,012,010,008,006,004,049,047,045,043,039,037,035,041,058,056,054,052. All34 leaves reread in full French beside English immediately before drafting. Reused Mumford GIT typescripts, not attributed to Grothendieck. Missing internal pages remain distinguished from supplied joins; no His passage selected.',
 'Maithani arXiv2412.18841v2 all19pp read, main algorithm and Theorems7.1/7.5 with AppendicesA/B checked. Alper2014 Lemmas4.1.7–8, Proposition4.2.1, Theorem4.3.1 pp501–506, Theorem9.1.4 p520, section9.7 pp526–528 and Proposition9.7.8 p528 read; standard Seshadri/Haboush inputs identified, not represented as a new independent full proof. Alper2023 full §§6.6.4–6.6.6 pp315–318, Proposition6.7.14 pp349–350 and6.7.48 pp365–366 read. MumfordFogarty1982 actual book OCR pp35–36,44–45,65–66 read via web snapshot; supplied raw leaves provide selected Chapter2–3 proof text, not a claim that every absent printed page was fetched. RamosCuevas2013 exact theorem and proof reductions pp1–5,14–15,19–20,44–48 read, plus visible exceptional arguments21–24; long full E8 case and tables not independently certified. Used as published classical scope/architecture, not as proof input to numerical minimization. Shared Kempf/Haboush results cross-referenced to middle section.'
]])
ap('LITERATURE_READ_DOCUMENTS.tsv',[
 ['Maithani, A. (2026). Splitting the difference: Computations of the Reynolds operator in classical invariant theory. Bulletin LMS58(1),e70175.','Theorem5.6 p7, Propositions6.2–6.4 pp8–9, algorithms6.2–6.3 pp9–10, Theorems7.1 and7.5 pp10–12 with AppendixB pp15–18; exact two-column SL2 formula and characteristic-zero field transfer.','sec:git','https://arxiv.org/pdf/2412.18841v2; all19pp read. Official DOI10.1112/blms.70175 verifies first-online11September2025 and2026volume. Theorem8.1 external purity classification not relied on.'],
 ['Alper, J. (2014). Adequate moduli spaces and geometrically reductive group schemes. Algebraic Geometry1(4),489–531.','Theorem4.3.1 pp505–506, Theorem9.1.4 p520, Proposition9.7.8 p528: adequately affine algebraic spaces are affine; reductive torsor with affine total space has affine base.','sec:git','https://content.algebraicgeometry.nl/2014-4/2014-4-022.pdf; full used proofs and Lemmas4.1.7–8, Proposition4.2.1, section9.7 read. Reduced-group geometric reductivity retains its explicitly cited Seshadri/Haboush input.'],
 ['Alper, J. (2023). Stacks and Moduli. Working draft23February2023.','Theorem6.6.15 p315 and Proposition6.7.48 pp365–366 Cartan decomposition; Theorem6.6.20 pp316–317 degeneration; Theorem6.6.23 pp317–318 Hilbert–Mumford proof, with finite stabilizer hypothesis kept explicit.','sec:git','https://sites.math.washington.edu/~jarod/moduli-versions/moduli-2-23-23.pdf; full stated proof portions and Proposition6.7.14 pp349–350 read. Unqualified exercise6.6.18(a) is not used.'],
 ['Mumford, D., & Fogarty, J. (1982). Geometric Invariant Theory. Second edition, Springer.','Amplification1.8 pp35–36 compatible projective embedding, Proposition1.18 pp44–45 quasiaffine pullback, Proposition2.18 pp65–66 relative stable twisting; supplied Chapter2–3 typescripts support numerical and determinant constructions.','sec:git','Primary book OCR retrieved at https://dokumen.pub/geometric-invariant-theory-2nbsped-3540112901-9783540112907.html; exact portions read and saved as hashed web snapshot outside deliverables. University1994PDF proved to be cover/contents only and is not a proof source.']
])
ap('FIELD_READ_DOCUMENTS.tsv',[
 ['Maithani2026; DOI10.1112/blms.70175; arXiv2412.18841v2','2025-09-11 online;2026 volume','Published after refereeing; complete article read; relied proofs checked','Included','sec:git; eq:git-maithani','Haar averaging, rational density/field transfer, SU2 phase and beta integrations, binomial identity and invariant-linearity proof read. Worked n=1,m=0 and n=m=1. Conjectures7.3/7.8 not relied upon. Conjecture7.4 observation reserved in NEW_FINDINGS with root independent check.'],
 ['Alper2014Adequate; DOI10.14231/AG-2014-022','2014','Published after refereeing; exact used proof portions read','Included','sec:git','Proposition9.7.8 and Theorem4.3.1 give the actual affineness step for the PGL torsor over Z. Distinguished adequate power lifting from linear reductivity; no generic affine-cover descent.'],
 ['AlperModuli2023; working draft23February2023','2023-02-23','Author working draft; relied proof portions read','Included for classical proof exposition','sec:git','Cartan torsor-extension argument and Hilbert–Mumford coordinate reduction checked with hypotheses; no blanket certification of all exercises or unrelated statements.'],
 ['MumfordFogarty1982GIT','1982','Published classical monograph; selected actual proof portions read','Included','sec:git','Compatible completion and relative twist proof recovered from primary book OCR; exact supplied raw numerical/configuration proofs reread. No full-book reading claimed.']
])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
checks=[
 ('W:GIT:Reynolds','raw reading and independent examples','Functorial isotypic projection gives invariant-module linearity, not multiplicativity. Sign action E(x)=0,E(x²)=x². Characteristic2 SL2 Sym² exact sequence has no invariant lift of xy; geometric reductivity separated from exact invariants.'),
 ('MAITHANI2026:7.1','complete primary paper and targeted proof check','All19pp read. SU2 phase cancellation and beta integral produce (-1)^m n!m!/(n+m+1)! Delta^(n+m). Rational-density/uniqueness field transfer read. Tested E(a1b2)=Delta/2,E(a2b1)=-Delta/2,E(product)=-Delta²/6; denominator p for n=p−1.'),
 ('W:GIT:HM','raw and primary proof reading','mu=-min active weights; invariant separation gives cone criterion. F=a→D+(F) finite flat mu_d torsor, not always etale. Stability includes finite scheme stabilizer; nontrivial cocharacters only in strict test. Gm/P1 example weights±1 and mu2 verified also in char2.'),
 ('W:GIT:Cartan','primary proof reading and raw coordinate argument','Alper365–366 actual Cartan proof and349–350 extension argument read. DVR elementary divisors prove GL case; general reductive proof uses torsor extension/coherent completeness. Integral right factor reduces to b and conjugates lambda; nonzero constant coordinates force weights≥0 or>0.'),
 ('W:GIT:proper-action','raw argument and independent valuation completion','Failed action lifting reduces to one cocharacter. For stable endpoints, first endpoint active weights of both signs imply normalization exponent c<0; every second endpoint active weight≤c, so inverse cocharacter destabilizes it. Finite stabilizers alone not used as sufficient for properness.'),
 ('W:GIT:parabolics','raw and exact matrix computation','P_lambda consists of permitted weight-filtration entries, limit gives Levi retraction; SL2 upper triangular example. P conjugacy preserves minimum active weight. Opposite-ray character argument repaired using positive proportionality rather than invalid independence.'),
 ('W:GIT:attainment','raw and independent convex calculation','Finite active sets and rational polyhedral cones; minimum on unit sphere face has rational direction q_face^-1 ell or a rational zero face. NonemptyS and existence of cocharacters required; emptyS exception explicit.'),
 ('RAMOSCUEVAS2013:scope','targeted primary proof architecture; classical background','Exact no-H4 convex-subcomplex theorem and thick-building consequence read. Antipode criterion, radius lemma, terminal E8 argument and E6/E7 join reductions read. Full long exceptional E8 case not independently certified. Not applied to arbitrary open convex sets or substituted for optimal-cocharacter theorem.'),
 ('W:GIT:relative','raw and primary compatible-completion proof reading','Read Mumford1.8/1.18/2.18 actual proof. Stable invariant affine opens and cleared coordinate generators give completion preserving stable locus; graph reduction and power invariance. Bound -K+(n−n0)epsilon; P1xP1 weights±1,±3 gives n≥4 and equality failure n=3.'),
 ('W:GIT:linearization','raw and direct group-scheme calculation','mu_d acts on product O(ri) by total exponent minus sumri; PGL descent iff d divides total. Each multiple d sufficient. Determinant sections have basis-incidence multidegrees and SL invariance.'),
 ('W:GIT:chart','raw and explicit scheme-level inverse','R-partition tree fixes relative units; dnu−(n+nu)=nnu−n free variables. For five plane points diag(B/A,1,E/F) gives a=CE/(BF),b=BD/(AE); replacement-determinant ratios cancel all scale factors and have invertible chart denominators.'),
 ('W:GIT:regular','raw and independent orbit/stabilizer test','Connected coordinate-support graph forces equal diagonal ratios scheme-theoretically, hence trivial stabilizer; disconnected graph gives torus and two disjoint subspaces. Charts glue possibly nonseparated quotient. FourP1 trait families related by (z−1)/t have different collision limits.'),
 ('W:GIT:density','raw and independent weight/greedy proof','Sorted SLd gaps give mu=sum g_l(N(d−l)/d−N_l). Determinant cone interior via common greedy minimum basis and step weight kd−Nr(I_k). Separator nonzero. Rational denominators yield all q1−q0ei; matrix eigenvalues Nq−q0 and−q0 prove reverse interiority.'),
 ('W:GIT:stable-quotient','raw and primary affineness check','Product determinant monomials has total multidegree M=Nq−q0, affine stable nonzero locus. PGL descent of dth powers and Alper9.7.8/4.3.1 make downstairs principal sections affine; ample descended bundle gives quasiprojectivity overZ. Three-point minors and four-point cross ratio z computed; boundary0,1,infinity excluded.')
]
ap('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o] for i,t,o in checks])
ap('RESULTS_READ_DOCUMENTS.tsv',[
 ['MAITHANI2026:7.1','Explicit SL2 Reynolds projection of every two-column monomial; balanced mixed powers have factorial coefficient times determinant power.','proved in refereed article; full source proof read and checked at classical inputs','Splitting the difference: Computations of the Reynolds operator in classical invariant theory','DOI10.1112/blms.70175; arXiv2412.18841v2','Theorems7.1 and7.5,pp10–12; AppendixB','sec:git','Haar phase integrals select balanced exponents; beta integral and invariant linearity yield factorial coefficient.']
])
ap('SEARCH_DOCUMENTS.tsv',[
 ['2026-12-04','RD44;RD45;RD46;RD47;RD48;RD49;RD50;RD51','primary follow-up; newest arXiv/web family queries already recorded','Maithani Splitting the difference Reynolds; Mumford Iwahori Proposition2.18; Alper adequate affine torsor','Retrieved complete Maithani article and exact classical proof portions. Official Maithani first-online date11September2025 and2026volume confirmed.','Include formula and algorithm; classical source proofs complete at the stated inputs; relative/nonreductive current candidates excluded as previously recorded.'],
 ['2026-12-04','RD44','current web verification; system1; recency365days','Maithani Conjecture7.3 Reynolds; Reynolds operator Conjecture7.8','Found original article and author version; no retrieved resolution of these named conjectures. Negative search is not a priority or openness certification.','Do not rely on conjectural formulas. Separate elementary odd-monomial calculation in NEW_FINDINGS only, independently checked by root.']
])
# Resolve earlier candidate decisions without changing the historical search record.
p=R/'records'/'FIELD_READ_DOCUMENTS.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    if row[0].startswith('Maithani, Splitting'):
        row[1]='2025-09-11 online;2026 volume'
        row[2]='published journal article; complete19-page final arXiv version read'
        row[3]='included: exact classical-group algorithm and two-column SL2 formula'
        row[4]='sec:git'
        row[5]='Final detailed FIELD row and CHECK_EVENTS MAITHANI2026:7.1 record the actual proof reading. Official publication page/date verified.'
    if row[0].startswith('Busch2026;'):
        row[3]='not included'
        row[4]='Alternative proof of known nonexistence of thick H3/H4 buildings is outside the chosen numerical and quotient constructions; not a new weak-H4 center theorem.'
        row[5]='Primary publisher abstract/introduction and standing checked; proof not read and no theorem reliance.'
    if row[0].startswith('Ramos-Cuevas2013;'):
        row[3]='included as published classical scope and proof architecture'
        row[5]='Read exact theorem, antipode/radius criteria, terminal E8 argument and E6/E7 reductions; some local E8 lemmas also read. No claim of independent complete exceptional-case certification; not used to deduce optimal destabilization.'
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
p=R/'records'/'READING_11.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    if row[1]=='11_scan052.tex':
        row[3]='The invariant affine nonvanishing locus is a reductive PGL torsor; its downstairs section neighborhood is affine, proving ampleness of the descended polarization. This uses reductive affine-torsor affineness, not arbitrary affine-cover descent.'
    if row[1]=='11_scan054.tex':
        row[3]='P=product P_i has multidegree ((m+1)N−N0) times1; the stable configuration locus is a locally trivial PGL_{n+1}-torsor over a quasi-projective quotient.'
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
for cote,txt in [
 ('36','Scans053/055 reread. Reynolds projection and exact invariant-module linearity are explained with sign and characteristic-two SL2 examples. Full Maithani2026 article now read, with actual SU2/beta proof and explicit determinant formula.'),
 ('34','All five supplied GIT leaves reread beside English. Cone level is a finite flat mu_d torsor, including inseparable cases. Right-factor conjugation and full-action valuative argument are explicit; stable endpoint weight calculation proves properness.'),
 ('11','All27 supplied leaves reread beside English. Compatible completion proof recovered at Mumford1.8/1.18/2.18. Empty-set and opposite-ray qualifications retained. Full determinant normalization, nonseparated four-point regular quotient, sorted-gap numerical test and greedy incidence-cone proof supplied. The affineness step is corrected to Alper2014 Proposition9.7.8 and Theorem4.3.1. Ramos-Cuevas is presented with exact convex-subcomplex scope and proof architecture, not as a theorem about arbitrary destabilizing open sets.')]:
    with (R/'READING'/f'{cote}.md').open('a') as f:
        f.write('\n\n### Writing-stage verification: geometric invariant theory\n\n'+txt+'\n')
print('Saved GIT source, literature, field, result, check and reading records.')
