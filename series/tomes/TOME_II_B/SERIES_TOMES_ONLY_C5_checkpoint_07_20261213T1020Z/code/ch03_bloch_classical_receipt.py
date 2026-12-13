"""Record actual bounded primary openings and their proposed citations.

Original PDFs, extracted text and rendered source pages remain outside the
deliverable.  This script reads their bytes only to identify the versions.
It does not retroactively classify a download as a proof audit.
"""
from pathlib import Path
import hashlib
import datetime
import json

R = Path(__file__).resolve().parents[1]
S = R.parent / 'tmp_sources'
sources = [
 ('CH03-BlochTV2007', 'ch03_bloch_tv2007_primary.pdf',
  'https://www.numdam.org/item/ASENS_2007_4_40_3_387_0.pdf',
  'Toën, Bertrand and Vaquié, Michel', 'Moduli of objects in dg-categories', '2007',
  'Published Theorem3.6 p422; Corollary3.17 and its complete local proof pp431--432; Definition3.18 and Corollary3.19 pp432--433; Corollary3.29 p440. The long proof of geometricity and the rest of Corollary3.19 were not read in full.'),
 ('CH03-BlochSTV2011', 'ch03_bloch_stv11021150_primary.pdf',
  'https://arxiv.org/pdf/1102.1150',
  'Schürg, Timo and Toën, Bertrand and Vezzosi, Gabriele',
  'Derived algebraic geometry, determinants of perfect complexes, and applications to obstruction theories for maps and complexes', '2011',
  'arXiv1102.1150v4,4November2011: Proposition1.2 and complete local proof, Corollary1.3 p7; determinant definition and Proposition3.2 pp14--15. Corollary1.4 in a different source version is not substituted for this version\'s Corollary1.3. The trace argument reduced to vector bundles there is supplemented by the project-owned family argument.'),
 ('CH03-BlochBF1996', 'ch03_bloch_bf9601010v1_primary.pdf',
  'https://arxiv.org/pdf/alg-geom/9601010v1',
  'Behrend, Kai and Fantechi, Barbara', 'The intrinsic normal cone', '1996',
  'arXivalg-geom/9601010v1: Definition4.4 p34, Definition5.1 p37, global-resolution construction, Definition5.2 and Proposition5.3 statement p38. No full proof of resolution independence or the entire intrinsic-cone construction was reread.'),
 ('CH03-BlochGP1997', 'ch03_bloch_gp9708001v2_primary.pdf',
  'https://arxiv.org/pdf/alg-geom/9708001v2',
  'Graber, Tom and Pandharipande, Rahul', 'Localization of virtual classes', '1997',
  'arXivalg-geom/9708001v2,4September1997: Section1 pp4--7, including Proposition1 and its full fixed-morphism proof and equation(8); Section3 pp9--13 complete localization proof at the global equivariant-embedding/two-term-presentation hypotheses. The moduli-of-maps applications and stack appendices are not used.'),
 ('CH03-BlochManolache2008', 'ch03_bloch_manolache08052065v2_primary.pdf',
  'https://arxiv.org/pdf/0805.2065v2',
  'Manolache, Cristina', 'Virtual pull-backs', '2008',
  'Version0805.2065v2: Definition4.5 p28, Remark4.6, Lemma4.7 and local proof, Theorem4.8 statement pp29--30 and end of proof pp31--32, Corollary4.9 statement and proof p32. The middle of Theorem4.8\'s proof was not read continuously. Used for actual compatible triples, not equality of K-classes.'),
 ('CH03-BlochKiemLi2010', 'ch03_bloch_kiem_li10073085v2_primary.pdf',
  'https://arxiv.org/pdf/1007.3085v2',
  'Kiem, Young-Hoon and Li, Jun', 'Localizing virtual cycles by cosections', '2010',
  'arXiv1007.3085v2,7August2010: Theorem1.1 and Proposition1.3 pp1--3; Definition2.3/basic construction equation(2.1), full Lemmas2.4--2.5 and local proofs pp4--5. In the rank-one local case the image line is O(-Z), giving the negative divisor sign. Not a full-paper proof audit.'),
 ('CH03-BlochChangKiem2013', 'ch03_bloch_chang_kiem2013_published_primary.pdf',
  'https://msp.org/gt/2013/17-2/gt-v17-n2-p09-s.pdf',
  'Chang, Huai-Liang and Kiem, Young-Hoon', 'Poincaré invariants are Seiberg--Witten invariants', '2013',
  'Published Section3.1/Theorem3.1 p1155, Section3.2 construction pp1156--1157, Lemma3.2 complete proof p1157, Proposition3.3 and Corollary3.4 p1158 opened. The virtual-dimension sentence on p1156 omits1/2; verified visually and corrected by Riemann--Roch. The main global Seiberg--Witten comparison theorem is not used.'),
 ('CH03-BlochEGL1999', 'ch03_bloch_egl9904095v1_primary.pdf',
  'https://arxiv.org/pdf/math/9904095v1',
  'Ellingsrud, Geir and Göttsche, Lothar and Lehn, Manfred',
  'On the cobordism class of the Hilbert scheme of a surface', '1999',
  'arXivmath/9904095v1,19April1999: pp1--8 opened; exact sequences(3)--(6), Lemma1.1 p5 and Lemma2.1 p6 with full local proofs; Proposition2.2 pp6--7; Proposition3.1 p8 and its displayed induction. The ideal recurrence after Using(5) on p8 has a plus sign where exact sequence(5)p5 gives a minus; visually verified. The published2001 version was not obtained. Proposition3.1 concerns numerical integrals; the two-output Chow-valued extension is proved separately.'),
 ('CH03-BlochCKY2014', 'ch03_bloch_cky14124137v1_primary.pdf',
  'https://arxiv.org/pdf/1412.4137v1',
  'Cartwright, Donald I. and Koziarz, Vincent and Yeung, Sai-Kee',
  'Some algebraic geometric facts about the Cartwright--Steger surface', '2014',
  'arXiv1412.4137v1: introduction pp1--3; Theorem2 and displayed computational proof p6; Lemma2 and full numerical-invariant proof p7. This version\'s Main Theorem(a) is an Albanese-genus assertion, not the numerical-invariants locator. Original Magma group computations are imported as a known source and were not rerun.'),
 ('CH03-BlochBKL1976', 'ch03_bloch_bkl1976_primary.pdf',
  'https://www.numdam.org/item/CM_1976__33_2_135_0.pdf',
  'Bloch, Spencer and Kas, Arnold and Lieberman, David', 'Zero cycles on surfaces with pg=0', '1976',
  'Published pp135--137 and the start of p138 opened: the unnumbered main theorem p135 states integral Albanese-kernel vanishing for pg0 and Kodaira dimension less than2. Proposition1 and its local divisibility proof were read; the entire surface-classification proof was not reread.'),
 ('CH03-BlochPedriniWeibel2013', 'ch03_bloch_pedrini_weibel13047523v1_primary.pdf',
  'https://arxiv.org/pdf/1304.7523v1',
  'Pedrini, Claudio and Weibel, Charles', 'Some surfaces of general type for which Bloch\'s conjecture holds', '2013',
  'arXiv1304.7523v1 metadata submitted28April2013; the delivered PDF prints26June2018. Exact locators follow these bytes: Lemma1.3 with proof and Remark1.3.1 p2; Lemma1.5 p3. Full pp2--3 opened. Used for the classical pg0 general-type reduction q0 and1<=K²<=9. The original BHPV antecedents were not separately opened.'),
 ('CH03-BlochKMP2005', 'ch03_bloch_kmp_surfaces4_primary.pdf',
  'https://webusers.imj-prg.fr/~bruno.kahn/preprints/surfaces4.pdf',
  'Kahn, Bruno and Murre, Jacob P. and Pedrini, Claudio',
  'On the transcendental part of the motive of a surface', '2005',
  'Author manuscript datedJuly2005, section numbering7.x: Proposition7.2.1 and its displayed proof p12, construction details p13; Proposition7.2.3 with full local proof pp13--15; Corollary7.4.9 and proof pp26--27; Theorem7.6.10 and Corollary7.6.11 with their local proofs pp39--40. The infinite-transcendence-degree hypothesis is retained and holds for C. Earlier endomorphism-ring antecedents were not all reread.'),
 ('CH03-BlochBorisovYeung2018', 'ch03_bloch_borisov_yeung_cs_primary.pdf',
  'https://sites.math.rutgers.edu/~borisov/pubs/pdf/CS-paper3-April2.pdf',
  'Borisov, Lev A. and Yeung, Sai-Kee', 'Explicit equations of the Cartwright--Steger surface', '2018',
  'Author16-page version: introduction p1 and complete Section6 pp14--15, including Remark6.1, opened. Its explicit embedding is by2K, so K is ample. The underlying Magma/Macaulay2 verification is an imported known result, not a computation rerun here.'),
]
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
rows = []
bib = []
for key, fn, url, author, title, year, scope in sources:
    p = S / fn
    b = p.read_bytes()
    rows.append({'key':key,'path_outside_deliverable':str(p.relative_to(R.parent)),
                 'url':url,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),
                 'opened_by':'/root','opened_scope':scope,'status':'verified at the bounded stated scope'})
    bib.append('@misc{'+key+',\n author={'+author+'},\n title={'+title+'},\n year={'+year+'},\n url={'+url+'},\n note={Verified: '+scope+'}\n}\n')
receipt = {'at_utc':now,'actor':'/root; TOME_II_B',
           'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
           'sources':rows,
           'additional_existing_key':'CH03-HuybrechtsK3Lectures2016: root opened complete author pp281--287; Theorem14.1.1 p284 and Corollary14.1.3 p285 replace an unopened original Serre-book classification citation.',
           'project_source_read_completion':'All derived, fixed, relation, reductions, nonrank, rankone and conclusion files now read continuously across the saved successive scopes; rankone206--411 and derived429--end completed after the prior receipt.',
           'candidate_admission':False,
           'boundary':'Primary source opening and exact applicability closure; not a new independent proof of these external theorems.',
           'corrections':[{'source':'EGLv1p8','printed':'plus graph term in the pullback of the ideal','correct':'minus graph term, by exact sequence(5)p5','test':'length0-to1 has I_Delta=O-O_Delta; the wrong plus reverses ch2','published_version':'not opened'},
                          {'source':'Chang--Kiem2013p1156; also1205.0848v1p5','printed':'virtual dimension gamma(gamma-K)','correct':'gamma(gamma-K)/2','test':'lines in P2 have Hilbert scheme dimension2, not4; conics give5, not10','published_version':'visually confirmed'}],
           'control_output':'records/CH03_BLOCH_CLASSICAL_ROOT_CHECKS.json',
           'unsuccessful_access':['EGL author-linked Mainz PDF404; no assertion about the published2001 sign','Serre Springer chapter metadata only; theorem text not used as opened evidence'],
           'originals_and_extractions_excluded_from_all_archives':True}
out=R/'records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json'
assert not out.exists(), 'Preserve the first recorded opening chronology.'
out.write_text(json.dumps(receipt,indent=2)+'\n')
(R/'records/CH03_BLOCH_CLASSICAL_REFERENCES_PROPOSED.bib').write_text('\n'.join(bib))
with (R/'REPORT.md').open('a') as f:
    f.write('\n## '+now+' — Surface-proof primary-source comparison\n\nThe thirteen exact primary scopes in records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json have been opened and matched. Two local printed formulas are corrected: EGL arXivmath/9904095v1p8 must use the minus ideal-graph term prescribed by its exact sequence(5)p5; Chang--Kiem published p1156 omits the factor1/2 from the divisor virtual dimension. The candidate uses the corrected formulas. The first is not attributed to the unexamined published2001 EGL version. Root visually inspected both source formulas, including the published Chang--Kiem page, and ran exact ideal-character and plane-line/conic controls. The global surface theorem is not admitted by this source receipt.\n')
print(json.dumps({'record':str(out.relative_to(R)),'sources':len(rows),'keys':[r['key'] for r in rows]},indent=2))
