"""Append manually authored records after reading and writing section 44.

Run once.  The prose rows below were authored by the section reader; this
program only writes those literal records and does not infer them from sources.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def append(name, rows):
    with (ROOT / 'records' / name).open('a') as stream:
        csv.writer(stream, delimiter='\t', lineterminator='\n').writerows(rows)

append('SOURCES_READ_DOCUMENTS.tsv', [[
    'sec:ramification',
    'Cote33 scans121,119,117,115,113,111,109,107,105,103,101, then143 and141. All supplied French/English lines reread before drafting; identical English-source pairs displayed once with both labels. The preceding introduction and transporter proposition are absent.',
    'Stacks0AZU complete section and proofs;04GE Definition10.153.1, Lemma10.153.3 finite-factor equivalences and proof paths1→8→10, full04GH;07QL Lemmas15.46.1–7 complete displayed proofs;0BST/0BSU complete proofs;0EXQ and09E3 complete sections. Auslander–Rim1963 located by DOI but not obtained/read, so no textual attribution is made.'
]])

append('LITERATURE_READ_DOCUMENTS.tsv', [
 ['The Stacks Project Authors. (2026). Algebraic multiplicities, Tag0AZU.', 'Definition43.15.1 and Lemmas43.15.2–3: intrinsic versus ambient-degree multiplicity, exact-sequence and generic-component additivity. Full displayed proofs read; Theorem43.15.5 also read but not restated.', 'sec:ramification', 'https://stacks.math.columbia.edu/tag/0AZU'],
 ['The Stacks Project Authors. (2026). Henselian local rings, Tags04GE/04GH.', 'Lemma10.153.3, finite-factor equivalence and proof1→8→10; complete Lemma10.153.4: finite algebra over a henselian ring is a product of finite local factors.', 'sec:ramification', 'https://stacks.math.columbia.edu/tag/04GE and https://stacks.math.columbia.edu/tag/04GH; selected exact proof paths read, not claimed to have read every equivalence proof.'],
 ['The Stacks Project Authors. (2026). Permanence of properties under henselization, Tag07QL.', 'Lemmas15.46.1,3,6,7: flatness, maximal-ideal extension, Noetherianity, normality and dimension. Complete displayed proofs1–7 read; used to explain the missing transporter construction.', 'sec:ramification', 'https://stacks.math.columbia.edu/tag/07QL'],
 ['The Stacks Project Authors. (2026). Group actions and integral closure, Tags0BST/0BSU.', 'Lemmas58.12.4–5: inertial fixed algebra is étale at the selected point, or its localization is ind-étale. Full idempotent refinement, group-permuted factors and invariant-ring argument read.', 'sec:ramification', 'https://stacks.math.columbia.edu/tag/0BST and https://stacks.math.columbia.edu/tag/0BSU'],
 ['The Stacks Project Authors. (2026). Extensions of discrete valuation rings, Tag0EXQ.', 'Definition15.113.1, Lemmas15.113.2–4 and Remark15.113.6: valuation index, residue degree and sum e_i f_i. Complete section read, including the unramified permanence proofs.', 'sec:ramification', 'https://stacks.math.columbia.edu/tag/0EXQ'],
 ['The Stacks Project Authors. (2026). Galois extensions and ramification, Tag09E3.', 'Lemmas15.114.2,4,5,9,11: decomposition/inertia orders, tangent character, wild p-group, inertial fixed ring and tower power maps. Complete section and all displayed proofs read.', 'sec:ramification', 'https://stacks.math.columbia.edu/tag/09E3']
])

append('FIELD_READ_DOCUMENTS.tsv', [
 ['The Stacks Project, Tags0AZU,04GE/04GH,07QL,0BST/0BSU,0EXQ,09E3', '2026-12-04', 'Maintained primary mathematical reference; exact stated proofs read and checked here; no claim of formal certification', 'Included', 'sec:ramification', 'Read exact proof portions recorded in SOURCES_READ_DOCUMENTS; reconstructed the multiplicity and diagonal arguments and tested the same-dimension, node, tame and inseparable examples.'],
 ['Auslander, M., & Rim, D. S. (1963). Ramification index and multiplicity. Illinois Journal of Mathematics,7,566–581. DOI10.1215/ijm/1255645095', '1963', 'Published journal article; metadata located, paper unavailable to this reading', 'Not relied on and not used to attribute the unidentified Camp typescript', 'sec:ramification: bibliographic lead only; supplied source remains unattributed', 'Crossref title and DOI retrieved. Publisher full/PDF/download endpoints returned access-challenge HTML; alternate suggested academic mirror404. No theorem or proof of this unavailable original is claimed read.'],
 ['Cote33 supplied ramification typescript, Proposition3.2 on scans111–109', 'undated; checked2026-12-04', 'Primary archive transcription with incomplete introduction; scope qualification checked independently', 'Included with equal-dimension hypothesis or explicit ambient-degree convention', 'sec:ramification', 'Reader and root independently resolved k over k[[t]] and found Tor Euler0 versus intrinsic ratio1. This is a convention/hypothesis qualification of the supplied wording, not a claim that the unavailable published original is erroneous.']
])

who = 'GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
checks = [
 ('W:RAM:flat-length', 'raw proof reconstruction', 'Scan119 Lemma2.3 composition-series tensoring gives exact Hilbert-function multiplication under flatness, equal dimensions, and ratio equal to closed-fibre S-length. Separable residue is still required for unramifiedness.'),
 ('W:RAM:rank', 'raw proof reconstruction and primary comparison', 'Read115 Lemma2.6 and0AZU. A generic-rank comparison discards lower-dimensional torsion; changing R-length to S-length introduces residue degree f. For finite local same-dimension algebra e=n/f; semilocal formula sums all branches.'),
 ('W:RAM:node-half', 'independent exact computation', 'For the irreducible node y²=x²(1+x), grR=k[X,Y]/(Y²−X²) gives lengthR/m^h=2h−1. On S=k[u]_(u−1), x=(u−1)(u+1),y=ux and2 invertible give mS=(u−1), lengthh. Thus selected-branch ratio1/2, outside normal-base hypotheses.'),
 ('W:RAM:Tor-qualified', 'targeted proof check with repaired statement', 'Read111–109. For finite flat dimension and dimS=dimR, completion gives finite free resolution; fixed-degree multiplicity additivity and Euler characteristic yield e=sum(−1)^i lengthS Tor_i. Without equal dimensions it computes the ambient coefficient.'),
 ('W:RAM:Tor-dimension', 'counterexample to unqualified intrinsic reading', 'R=k[[t]]→S=k: resolution0→R--t→R→k→0 gives Tor0=Tor1=k, Euler0; intrinsic multiplicities both1. The ambient degree-one coefficient for S is0. Missing introductory convention prevents attribution of an error to an unavailable published source.'),
 ('W:RAM:Tor-nonflat', 'independent exact computation', 'S=R[epsilon]/(epsilon²,t epsilon),R=k[[t]], has resolution0→R→R²→S→0 via c↦(0,tc). Tor lengths2,1 give1. Direct lengthS/t^h=h+1 has leading coefficient1. This distinguishes closed-fibre length from multiplicity without flatness.'),
 ('W:RAM:diagonal', 'raw full proof reading', 'Read121,119,117 Lemmas2.1–2.2 and Prop2.4. Unramified diagonal idempotents disappear at the distinguished local factor; flat unramified upper change and completion preserve r. Completion comparison is by every infinitesimal quotient.'),
 ('W:RAM:transporter', 'raw proof reconstruction with modern missing-input source', 'Read115–113 Theorem2.7 and modern04GH,07QL. Strict henselization separates finite local factors, leaves purely inseparable residue extension and preserves normality. Finite equations/idempotents descend to an étale neighbourhood. Generic degree then computes r=e*f_i; degree1 forces equality of normal integral birational rings; common transporter gives towers.'),
 ('W:RAM:simple-residue', 'raw full proof reading', 'Read109,107,105 Lemmas3.4–3.6 and Prop3.7. Lift a simple residue generator; normality puts its minimal polynomial in R[T], making R[a] finite free. Generic degree factors through it. Unramified reduction plus prime-filtration additivity handles essentially finite case. Simple residue is not silently replaced by arbitrary purely inseparable residue.'),
 ('W:RAM:generic-components', 'raw full proof reading', 'Read103 Thm3.8. Normality of upper S gives top-dimensional components precisely over0 and integer component multiplicities because residue field is unchanged. K⊗kK is reduced iff extension separable; multiplication factor has local length equal to inseparable generic degree.'),
 ('W:RAM:tame-example', 'independent exact computation', 't=u^e with e prime to characteristic and roots of unity present: free basis1,...,u^(e−1), fibre length e, diagonal product(v−zeta u), e generic components each length1 and quotientS. Thus e=r=e and inertia has order e.'),
 ('W:RAM:inseparable-examples', 'independent exact computation', 'l=k(a^(1/p)),R=k[[t]],S=l[[t]] gives e1,f_i=p and D=S[eta]/eta^p, so r=p. In t=u^p with unchanged residue field, e=p,f_i1 and same generic diagonal thickness p. Relative d alpha is nonzero in the first case.'),
 ('W:RAM:inertia', 'raw and primary full proof reading', 'Read101 Cor3.9 and0BST/0BSU. Étale-local idempotent refinement computes inertial fixed ring; K⊗K^I K splits over I, every component quotient S, so r=|I|. Read09E3 for |D|=ef, residue automorphism order f_sep, and |I|=e*f_i.'),
 ('W:RAM:tame-character', 'primary full proof reading', 'Readcomplete09E3 Lemmas15.114.5,8,11. Character sigma↦sigma(pi)/pi modm is uniformizer-independent; kernel acts trivially on gr. First changed coefficient implies each nonidentity element has order divisible by p; Cauchy then gives p-group. Order comparison identifies cyclic tame quotient and tower power maps.'),
 ('W:RAM:cyclic-lift', 'raw proof and exact numerical check', 'Read143 and141 in full. Set v=n product(q|m prime,q notdiv u), w=u+v; each prime dividing m is excluded from w by the two cases. C12→C4 target exponent3 lifts to11, which is coprime to12.')
]
append('CHECK_EVENTS_READ_DOCUMENTS.tsv', [[sid,'2026-12-04',who,kind,outcome] for sid,kind,outcome in checks])
append('CHECK_EVENTS_READ_DOCUMENTS.tsv', [[
 'W:RAM:Tor-dimension', '2026-12-04',
 'GPT-6 Astra Pro; /root; inherited reasoning setting',
 'independent nonauthor exact calculation and scope audit',
 'Root independently resolved k over k[[t]], obtaining Tor0=Tor1=k and Euler0; intrinsic zero-dimensional multiplicity1, ambient degree-one coefficient0. Passed for the precise convention qualification; not an error attribution to the unavailable original.'
]])

append('SEARCH_DOCUMENTS.tsv', [
 ['2026-12-04','RD24;RD25;RD26','classical primary-source identification; system1 and system2 plus Crossref metadata','Auslander Rim Ramification index and multiplicity; DOI and exact title searches','Located DOI10.1215/ijm/1255645095; publisher returned access-challenge HTML rather than readable source.','Do not identify the Camp text with that article or attribute the Tor convention issue to its published version.'],
 ['2026-12-04','RD24;RD25','classical primary proof verification; official Stacks pages','Hilbert–Samuel ambient multiplicity; henselian finite factors; normality; inertial fixed ring; Galois ramification','Read exact proof portions of0AZU,04GE/04GH,07QL,0BST/0BSU,0EXQ,09E3.','Included in sec:ramification to state conventions, recover missing transporter input and connect the diagonal invariant to tame/wild inertia.']
])

with (ROOT / 'audit' / 'LITERATURE_FLAGS_DOCUMENTS.md').open('a') as stream:
    stream.write('''

## LF-RAM-1: the dimension convention in the supplied Tor formula

Cote33 scan111 lines38–40 states Proposition3.2, with its proof on scan109. It gives the Hilbert–Samuel ratio as a Tor Euler characteristic under finite flat dimension, without a dimension condition visible on those pages. The supplied introduction is missing.

For R=k[[t]] and S=k, the free resolution 0→R --t→ R→k→0 gives Tor_0=Tor_1=k and Euler characteristic0. Intrinsic multiplicity of the zero-dimensional S is length(S)=1, and e_R((t))=1, so the intrinsic ratio is1. The coefficient of degree dimR=1 in S's Hilbert polynomial is0. Therefore the formula is correct with dimS=dimR, or with an explicitly ambient-degree convention; it is false as an unrestricted intrinsic-ratio identity.

Root independently checked the resolution and both multiplicity conventions on4December2026, GPT-6 Astra Pro, inherited setting. The book states the equal-dimension form, proves it, and computes both this example and the nonflat equal-dimension example R[epsilon]/(epsilon²,t epsilon) with Tor lengths2,1.

The Auslander–Rim1963 paper was located through Crossref at DOI10.1215/ijm/1255645095, but publisher endpoints returned access-challenge HTML. No textual match to the archive typescript was established, and no error is attributed to that unavailable original. The reading flag is a scope/convention question to check against the missing introduction and scan, not an asserted OCR correction.
''')

print('Section44 source, literature, field, check and search records appended.')
