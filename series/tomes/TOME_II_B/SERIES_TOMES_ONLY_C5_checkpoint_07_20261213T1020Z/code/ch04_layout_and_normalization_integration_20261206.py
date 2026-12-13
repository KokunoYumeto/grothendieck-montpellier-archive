"""Integrate the reviewed normalization bridge and repair the actual overflows."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re, shutil

R = Path(__file__).resolve().parents[1]
H = R / 'records/history/ch04_before_layout_and_normalization_20261206'
H.mkdir(parents=True, exist_ok=False)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
before = {}
def preserve(rel):
    p = R / rel
    if p.exists() and rel not in before:
        q = H / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, q)
        before[rel] = sha(p)
def change(rel, replacements):
    preserve(rel)
    p = R / rel
    s = p.read_text()
    for old, new in replacements:
        assert s.count(old) == 1, (rel, old, s.count(old))
        s = s.replace(old, new)
    p.write_text(s)

change('chapters/04_classical_order.tex', [
    ('same evaluations. Linear independence and the index follow from the\nVandermonde determinant:',
     'same evaluations. The evaluation matrix is a Vandermonde matrix.\nIts determinant gives both independence and the index:'),
    (r'''Thus the six upper divisibilities in \(T_3\), in the order
\((0,1),(1,2),(2,3),(0,2),(1,3),(0,3)\), are
\(3,4,3,12,12,36\).''',
     r'''The upper entries in \(T_3\) have the following divisibilities:
\[
\begin{array}{c|rrrrrr}
 (a,b)&(0,1)&(1,2)&(2,3)&(0,2)&(1,3)&(0,3)\\
 \text{divisibility}&3&4&3&12&12&36
\end{array}
\]'''),
    ('\\label{ch04-classical-order-indices}\n', '\\label{ch04-classical-order-indices}\n\\classicalorderresultlink\n'),
])
change('tools/resultslinks.sty', [
    ('\\ProvidesPackage{resultslinks}[2026/12/05 Stable results-library links]\n',
     '\\ProvidesPackage{resultslinks}[2026/12/05 Stable results-library links]\n'
     + r'\newcommand{\classicalorderresultlink}{\resultlibrary{245.17}{https://kokunoyumeto.github.io/results-library/c/0245/index.html\#e-hodge-sign-sl-order}}' + '\n'),
])
change('chapters/04_picard_albanese_integral.tex', [
    (r'\section{Picard--Albanese correspondences and mixed Lefschetz in degree one}', r'\section{Integral Picard--Albanese correspondences}'),
    (r''' \operatorname{Hom}_k(A_Y,P_X)
 \xrightarrow{\sim}\operatorname{Pic}_{\mathrm{norm}}(X\times Y),
 \qquad
 v\longmapsto D_v,
 \qquad
 \mathcal O(D_v)=(1_X\times(v a_Y))^*\mathcal P_X.''',
     r''' \begin{gathered}
 \operatorname{Hom}_k(A_Y,P_X)
 \xrightarrow{\sim}\operatorname{Pic}_{\mathrm{norm}}(X\times Y),
 \qquad v\longmapsto D_v,\\
 \mathcal O(D_v)=(1_X\times(v a_Y))^*\mathcal P_X.
 \end{gathered}'''),
    (r''' \min\{d\geq1:\ dD_{u_Z^{-1}}\in
                 \operatorname{Pic}_{\mathrm{norm}}(X\times Y)\}
   =\exp(G)
   :=\min\{d\geq1:\ [d]_G=0\}.''',
     r''' \begin{gathered}
 \min\{d\geq1:\ dD_{u_Z^{-1}}\in
                 \operatorname{Pic}_{\mathrm{norm}}(X\times Y)\}
   =\exp(G),\\
 \exp(G):=\min\{d\geq1:\ [d]_G=0\}.
 \end{gathered}'''),
    (r'''Lemma~\ref{lem:ch04-picalb-normalized-divisors} proves the integral
divisor/Hom identification, and
Proposition~\ref{prop:ch04-picalb-tate-identity} constructs \(u_Z\) as an
actual homomorphism.''',
     r'''Lemma~\ref{lem:ch04-picalb-normalized-divisors} identifies normalized
divisor classes with actual homomorphisms.
Proposition~\ref{prop:ch04-picalb-tate-identity} constructs the actual
homomorphism \(u_Z\).'''),
    ('The last identity is the line-bundle pullback formula\n',
     'Functoriality of the polarization gives the last identity\n'),
])
change('chapters/04_surface_fibration_tools.tex', [
    ('An abelian fibration and the full geometric fundamental group', 'Abelian fibrations and finite fundamental groups'),
    (r'''Here the Hilbert polynomial is valid also at negative integers
\citep[III, Theorem~2.5.3, pp.~109--110]{CH04surfEGAIII}.
Geometric connectedness, \(H^1(\mathcal O_{Y_m})=0\), and Serre
duality give \(p_g(Y_m)=\chi(\mathcal O_{Y_m})-1\).''',
     r'''The polynomial computes Euler characteristic at every integer
\citep[III, Theorem~2.5.3, pp.~109--110]{CH04surfEGAIII}.

Since \(Y_m\) is geometrically connected and
\(H^1(\mathcal O_{Y_m})=0\), Serre duality gives
\(p_g(Y_m)=\chi(\mathcal O_{Y_m})-1\).'''),
])
change('chapters/04_surface_hilbert_alternative.tex', [
    (r'''Choose a very ample divisor \(h\) on \(S\) over \(k\).
Lemmas~\ref{lem:ch04-surface-hilbert-original-field-cover} and
\ref{lem:ch04-surface-hilbert-coherent-cover} give the fourfold \(Z\).
Lemma~\ref{lem:ch04-surface-hilbert-pairing}, applied to this chosen \(h\),
gives \(A\) with \(L=f^*A\) very ample.  Apply the general fourfold
Lemma~\ref{lem:ch04-surface-hilbert-test-cuts} to \(Z,L\), and let
\(i:Y\hookrightarrow Z\).  Define''',
     r'''Choose a very ample divisor \(h\) on \(S\) over \(k\).

Lemmas~\ref{lem:ch04-surface-hilbert-original-field-cover} and
\ref{lem:ch04-surface-hilbert-coherent-cover} give \(Z\).
For this \(h\), Lemma~\ref{lem:ch04-surface-hilbert-pairing} gives
\(A\) with \(L=f^*A\) very ample.
Apply Lemma~\ref{lem:ch04-surface-hilbert-test-cuts} to \(Z,L\).
Write \(i:Y\hookrightarrow Z\), and define'''),
])
change('chapters/04_codimension_two_trace.tex', [
    (r'''The extension \(K/k\) is separably generated, including in positive
characteristic; \(K\) need not be perfect.''',
     r'''The extension \(K/k\) is separably generated in every characteristic.
The field \(K\) need not be perfect.'''),
    ('Step 5: closure and normalization of the family.', 'Step 5: normalize the closed family.'),
])

candidate = R / 'records/derivations/ch04_sl04_normalization_bridge_second_20261206.tex'
assert sha(candidate) == '8340316ff7334efc8416becdd7cc3d448f1440472f4d47b5cd1553856984092b'
s = candidate.read_text()
s = s[s.index('\\subsection'):]
mapping = {
    'ch04-sl04-normalization-section': 'subsec:ch04-contraction-normalization',
    'ch04-sl04-normalization-bridge': 'lem:ch04-contraction-normalization',
    'ch04-sl04-normalization-rank-four': 'rem:ch04-contraction-rank-four',
}
for old, new in mapping.items():
    s = s.replace(old, new)
eqs = {1:'commutators', 2:'primitive-coefficients', 3:'string-position', 4:'unit-lowering', 5:'divided-powers'}
for number, tail in eqs.items():
    label = 'eq:ch04-contraction-' + tail
    # Each tagged display becomes a normally numbered, descriptive equation.
    tag = r'\tag{SL-04.' + str(number) + '}'
    pos = s.index(tag)
    start = s.rfind(r'\[', 0, pos)
    end = s.index(r'\]', pos)
    block = s[start:end+2].replace(r'\[', r'\begin{equation}', 1)
    block = block.replace(tag, r'\label{' + label + '}')
    block = block[:-2] + r'\end{equation}'
    s = s[:start] + block + s[end+2:]
    s = s.replace(r'\((\mathrm{SL\text{-}04.' + str(number) + r'})\)', r'\eqref{' + label + '}')
s = s.replace('the string has nonzero positions', 'a nonzero class has string positions')
s = s.replace(r''' \omega^2=2\,\mathrm{vol},\qquad
 C\omega=2,\qquad C\mathrm{vol}=\omega,\qquad
 C\omega^2=2\omega,\qquad C^2\omega^2=4 .''', r''' \begin{gathered}
 \omega^2=2\,\mathrm{vol},\qquad C\omega=2,\qquad C\mathrm{vol}=\omega,\\
 C\omega^2=2\omega,\qquad C^2\omega^2=4 .
 \end{gathered}''')
assert 'SL-04' not in s and 'sl04' not in s and '\\tag{' not in s
target = R / 'chapters/04_contraction_normalization.tex'
assert not target.exists()
target.write_text(s)
change('chapters/04_standard_conjectures.tex', [
    ('\\input{chapters/04_classical_order}', '\\input{chapters/04_contraction_normalization}\n\\input{chapters/04_classical_order}'),
])

preserve('code/ch04_post20_layout_audit_20261206.py')
p = R / 'code/ch04_post20_layout_audit_20261206.py'
s = p.read_text().replace("'sec:ch04-integral-lefschetz'", "'sec:ch04-integral-operators'")
s = s.replace("'ch04-classical-order-section','sec:ch04-isogeny-denominator'", "'subsec:ch04-contraction-normalization','sec:ch04-isogeny-denominators'")
s = s.replace("'sec:ch04-axes-geometry'", "'sec:ch04-prescribed-axes'")
s = s.replace("'results library 766.104','Bibliography'", "'results library 766.104','results library 245.17','Bibliography'")
p.write_text(s)

now = datetime.now(timezone.utc).isoformat()
review = R / 'records/reproofs/ch04_root_contraction_normalization_review_20261206.md'
assert not review.exists()
review.write_text(f'''# Complete root review of the contraction normalization bridge

Recorded {now}. Reviewer: TOME_II_B /root, GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed. No human check.

The root initial derivation was physically frozen at 07:07:07 UTC, before the new worker derivation or the deliberate inherited-source reading. Its SHA-256 is 1c8de33cc1892f82b80e1b750866314dd91f41c7ca7ecb2b432d79c8369b13d5. Earlier weighted-string and normalization exposure is disclosed there. The second worker independently froze its full derivation at 07:09:34 UTC, SHA-256 6e9dc1668ca431d5f49ff2b0f6bc0572a4dcf2cc26737271e34ab29be2d06c9e, with its own prior exposure fully disclosed. Neither is described as having a wholly unexposed mathematical history.

Root now read the complete 11,297-byte worker initial derivation, the complete 6,912-byte candidate and 6,460-byte comparison note. Only afterwards root read HODGE_SIGN.tex lines 1173–1212, the complete SL-04 occurrence, plus the beginning of the next subsection returned in the same bounded call. That accidental SL-05 beginning is exposure, not a proof review or admission of SL-05.

The signs agree with the independently written contraction algorithm: rightmost x-contraction first, then y-contraction, so contraction of x wedge y is +1. The local four-state relation is [c_i,l_i]=1-N_i. Summing and commuting powers gives r(m-r+1), the partial iterate r!/(r-t)! times (m-r+t)!/(m-r)!, and the top coefficient (m!) squared. The worker's general-position formula follows by the same product. Its adjointness proof is valid: orthogonal complements split each degree over the reals, and all kernels and images are rational; distinct primitive bottom degrees are orthogonal after moving contractions. It makes no integral direct-sum assertion. The zero primitive vector is harmless, and the production wording now explicitly says a nonzero class has the stated nonzero string positions.

Commuting square-zero local operators give integral divided powers on the actual exterior lattice. Unit lowering is a different rational operator: on the top exterior monomial it has coefficients 1/n. The rank-four test gives omega squared = 2 vol, C squared vol = 2, C squared omega squared = 4, and unit lowering vol = omega/2. These match the inherited algebraic normalization clauses exactly. The source's r=0 expression containing L to the power -1 and its endpoint-only wording are refined as recorded by the worker. No conclusion about the original archival wording, scan layers or every coefficient ring is made.

The independently coded bitset controls are in code/ch04_exterior_contraction_controls_20261206.py and records/CH04_EXTERIOR_CONTRACTION_CONTROLS_20261206.json: 1,365 basis vectors, 4,095 bracket identities, 84 explicit primitive-monomial cases, 210 partial iterates, and five adverse controls. The finite computation is corroboration; the written argument proves the general statement. It is not a full enumeration of primitive kernels.

Production uses descriptive labels and ordinary equation numbers. The complete proof is retained because the required normalization correction includes its actual-lattice distinction. This review makes no historical novelty claim. Exact occurrence placement, documentary manuscript placement and the broader source-credit reconciliation remain separate gates.
''')

for rel, addition in {
    'NOTATION.md': '\n## Contraction, divided powers and actual exterior lattices\n\nIn the normalization subsection, C is ordinary contraction, N is exterior degree, and H=n-N. The rightmost contraction acts first. The inherited SL-04 D and d are C and m=n-k here. Unit lowering is Lambda_N on rational primitive strings; it need not preserve the actual exterior lattice. Divided powers L^(r), C^(r) do preserve that lattice. Production labels are subsec:ch04-contraction-normalization, lem:ch04-contraction-normalization and rem:ch04-contraction-rank-four.\n',
    'DECISIVE_STEPS.md': '\n## The exterior-lattice normalization gate\n\nThe decisive step is the local relation [c_i,l_i]=1-N_i with the contraction order fixed. The complete root and separate same-model derivations, later source comparison and five adverse controls are recorded in records/reproofs/ch04_root_contraction_normalization_review_20261206.md. The ordinary top coefficient is (m!) squared; divided powers and unit lowering cannot be interchanged. The rank-four actual-lattice test rejects the proposed integrality of unit lowering.\n',
    'records/HOW_THE_RUN_WORKED.md': '\n## Ordinary contraction and rational unit lowering\n\nThe S3/S4/S5 occurrence census exposed a required normalization bridge beyond the abstract integral operator algebra. Root derived it from exterior multiplication and bitset contraction definitions before reading the inherited SL-04 proof. A separate worker froze its own derivation before deliberate source comparison, with earlier weighted-string exposure disclosed. The local four-state computation suggests the commutator; adjointness explains the rational strings; the top exterior monomial distinguishes their rational splitting from the actual integral lattice. The inherited source agrees algebraically, with two endpoint wording refinements. Archival attribution remains a distinct documentary check. The full review and exact controls are retained.\n',
    'REPORT.md': '\n## Normalization integration and actual overflow repairs\n\nThe complete contraction normalization bridge is integrated after the recorded root/worker/source comparison. No archival reading or new-priority claim is inferred from this algebraic proof. Before this edit, both 477/482-page editions had twelve overfull boxes above 2pt, no overfull vboxes, no missing characters and no unresolved references. Root actually viewed all six pre-fix contact images, sixteen selected pages in each edition. The edits shorten headings, split long displays and reflow the identified paragraphs without changing mathematical claims or shrinking the global font. The rebuilt counts and final visual review are still pending. The retained library number 245.17 is printed at its theorem; back-link table refresh follows the stable build. Chapter 4 remains unadmitted.\n',
}.items():
    preserve(rel)
    with (R / rel).open('a') as f:
        f.write(addition)

receipt = {
    'completed_utc': now,
    'actor': 'TOME_II_B root; GPT-6 Astra (OpenAI), ChatGPT Pro; effort not separately exposed; no human verification',
    'before': before,
    'after': {rel: sha(R / rel) for rel in before},
    'new_production': {'path': str(target.relative_to(R)), 'sha256': sha(target)},
    'review': {'path': str(review.relative_to(R)), 'sha256': sha(review)},
    'candidate_sha256': sha(candidate),
    'layout_before': {'TOME': {'pages':477, 'overfull_above_2pt':12}, 'TOME_WITH_HIS_TEXT': {'pages':482, 'overfull_above_2pt':12}},
    'actual_pre_fix_visual_review': 'Root viewed TOME_contact_01 through 03 and TOME_WITH_HIS_TEXT_contact_01 through 03, one complete image per tool call; 16 pages each.',
    'layout_after': 'Pending rebuild and actual image review.',
    'retained_link': {'eid':'E:HODGE_SIGN:sl:order', 'library_number':'245.17', 'label':'ch04-classical-order-indices', 'cleanup':'keep; same_as empty; no dropped entry', 'backlink_refresh':'pending stable aux'},
    'chapter4_admitted': False,
}
(R / 'records/CH04_LAYOUT_AND_NORMALIZATION_INTEGRATION_20261206.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({'completed_utc': now, 'changed_files': len(before), 'new_proof_sha256': sha(target), 'review_sha256': sha(review)}, indent=2))
