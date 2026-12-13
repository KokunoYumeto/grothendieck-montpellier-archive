"""Integrate reviewed Chapter 4 proofs, preserving candidates and prior sources."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

R = Path(__file__).resolve().parents[1]
H = R / 'records/history/ch04_before_checked_core_20261206'
H.mkdir(exist_ok=False)
changes = []
sha = lambda b: hashlib.sha256(b).hexdigest()

def write(rel, text):
    p = R / rel
    before = p.read_bytes() if p.exists() else None
    if before is not None:
        backup = H / rel
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
    data = text.encode()
    p.write_bytes(data)
    assert p.read_bytes() == data
    changes.append({'path': rel, 'before_sha256': sha(before) if before else None,
                    'after_sha256': sha(data), 'bytes': len(data),
                    'written_utc': datetime.now(timezone.utc).isoformat()})

def candidate(name):
    return (R / 'records/derivations' / name).read_text()

def strip_leading_comments(s):
    return re.sub(r'\A(?:%[^\n]*\n|\n)*', '', s)

# The two independently established integral-order arguments are both retained.
order = strip_leading_comments(candidate('ch04_classical_order_candidate_second_20261206.tex'))
fibers = strip_leading_comments(candidate('ch04_classical_order_fiber_product_addendum_second_v2_20261206.tex'))
write('chapters/04_classical_order.tex', order.rstrip() + '\n\n' + fibers)

# Consolidate the stronger, already printed isogeny propositions. Preserve the
# distinct finite-level proof below the existing integral Tate proposition.
picalb = candidate('ch04_surface_primaryonly_picalb_production_candidate_v2.tex')
left = picalb.index(r'\begin{lemma}[The exact denominator of an inverse isogeny]')
right = picalb.index(r'\begin{proof}[Proof of Theorem~\ref{thm:ch04-picalb-integral-correspondence}]', left)
picalb = picalb[:left] + picalb[right:]
picalb = picalb.replace(r'Lemma~\ref{lem:ch04-picalb-kernel-denominator}',
                        r'Proposition~\ref{prop:ch04-isogeny-inverse-denominator}')
picalb = picalb.replace(r'Lemma~\ref{lem:ch04-picalb-tate-index} therefore gives injectivity and the' + '\n' + 'asserted index.',
                        r'Proposition~\ref{prop:ch04-integral-tate-isogeny} gives injectivity.' + '\n' +
                        r'A matrix and its transpose have the same Smith elementary divisors' + '\n' +
                        r'over \(\mathbf Z_\ell\); hence the dual map has the same index,' + '\n' +
                        r'namely \(\ell^{v_\ell(\deg u_Z)}\).')
for old, new in {
    'CH04picalbMilneAV2022': 'MilneAV2022',
    'CH04picalbMilneLEC2013': 'MilneLEC',
    'CH04picalbSGA4Half': 'SGA4HalfCycles',
    'CH04picalbEGAII': 'CH04surfEGAII',
    'CH04picalbMilneJV2021': 'MilneJV2021',
}.items():
    picalb = picalb.replace(old, new)
assert 'lem:ch04-picalb-kernel-denominator' not in picalb
assert 'lem:ch04-picalb-tate-index' not in picalb
write('chapters/04_picard_albanese_integral.tex', picalb)

tate_path = 'chapters/04_integral_tate_isogeny.tex'
tate = (R / tate_path).read_text()
at = tate.index(r'\begin{corollary}[Index and exponent]')
finite = r'''\paragraph{A finite-level proof of the exact sequence.}
There is a second proof of Proposition~\ref{prop:ch04-integral-tate-isogeny}
which makes the transition maps explicit. It has three steps.
\begin{enumerate}
\item Apply the snake lemma to multiplication by \(\ell^r\) over an
algebraic closure.
\item Distinguish multiplication on kernel torsion from reduction on
the finite kernel quotient.
\item Take inverse limits and retain naturality over the original field.
\end{enumerate}

\begin{proof}
Work on points over an algebraic closure \(\bar k\), and set
\(G=K(\bar k)\). An isogeny is surjective on these points. The snake
lemma for multiplication by \(\ell^r\) on
\(0\to G\to B(\bar k)\to A(\bar k)\to0\) gives
\[
0\longrightarrow G[\ell^r]\longrightarrow B[\ell^r](\bar k)
\longrightarrow A[\ell^r](\bar k)
\longrightarrow G/\ell^rG\longrightarrow0.
\]
If \(a\in A[\ell^r](\bar k)\) and \(b\) lifts it, the connecting
map is the class of \([\ell^r]b\) modulo \(\ell^rG\).
The transition on \(G[\ell^r]\) is multiplication by \(\ell\),
whereas that on \(G/\ell^rG\) is the reduction map. Thus the first
inverse limit is zero and the last is \(G[\ell^\infty]\).
All groups in these finite-level systems are finite, so the
Mittag--Leffler condition gives exactness after taking inverse limits.
This yields \eqref{eq:ch04-integral-tate-exact} over \(\bar k\).

Prime-to-characteristic torsion is finite etale
\citep[Theorem~8.2, pp.~13--14]{MilneAV2022}; all its geometric points
are consequently defined over \(k^{\mathrm{sep}}\). The construction
is natural under field automorphisms, giving the asserted
Galois-equivariant sequence over \(k\).
The calculation of the order uses the finite etale \(\ell\)-primary
part of the full kernel scheme, as in the first proof. This argument
does not assume surjectivity of an inseparable isogeny on all
\(k^{\mathrm{sep}}\)-points.
\end{proof}

'''
write(tate_path, tate[:at] + finite + tate[at:])

codim = candidate('ch04_root_codim2_production_candidate_v3_2026-12-06.tex')
codim = codim.replace('CH04codimConradTrace', 'CH04-ConradTrace2006')
write('chapters/04_codimension_two_trace.tex', codim)

wrapper_path = 'chapters/04_standard_conjectures.tex'
wrapper = (R / wrapper_path).read_text()
for marker, addition in [
    (r'\input{chapters/04_integral_universal_action}', r'\input{chapters/04_classical_order}'),
    (r'\input{chapters/04_integral_tate_isogeny}', r'\input{chapters/04_picard_albanese_integral}'),
    (r'\input{chapters/04_incidence_picard}', r'\input{chapters/04_codimension_two_trace}'),
]:
    assert wrapper.count(marker) == 1 and addition not in wrapper
    wrapper = wrapper.replace(marker, marker + '\n' + addition)
write(wrapper_path, wrapper)

bib_path = 'TOME_references.bib'
bib = (R / bib_path).read_text()
assert '@misc{MilneJV2021,' not in bib
bib += r'''
@misc{MilneJV2021,
 author={Milne, James S.},
 title={Jacobian Varieties},
 year={2021},
 howpublished={Corrected author edition of the 1986 article, dated 12 June 2021},
 url={https://www.jmilne.org/math/xnotes/JVs.pdf},
 note={verified: Proposition 6.1 and proof, pp.19--20; Theorem 6.6 and proof, pp.21--23; Lemma 6.9 and Remark 6.10(c), p.23; Summary 6.11, p.24. The exact negative sign relating positive Abel pullback and the theta polarization was visually checked in the author PDF. These locators refer to the 2021 author version.}
}
'''

def append_note(key, addition):
    global bib
    start = re.search(r'@\w+\{' + re.escape(key) + ',', bib).start()
    nxt = re.search(r'\n@\w+\{', bib[start+1:])
    end = start+1+nxt.start() if nxt else len(bib)
    block = bib[start:end]
    m = re.search(r'\bnote\s*=\s*\{', block)
    assert m, key
    pos = m.end(); depth = 1
    while depth:
        if block[pos] == '{': depth += 1
        elif block[pos] == '}': depth -= 1
        pos += 1
    block = block[:pos-1] + ' ' + addition + block[pos-1:]
    bib = bib[:start] + block + bib[end:]

append_note('MilneAV2022',
    'Picard--Albanese verification: Corollary 5.2 pp.7--8; Proposition 9.1 pp.15--16; Proposition 10.1 pp.16--17; Theorem 15.1 and Remark 15.4 pp.27--28; Lemma 16.2, including proof (d), p.30; the Chern--Weil comparison immediately before Theorem 16.4 p.31; and Lemma 16.7 pp.32--33. The signs on pp.31 and 33 were visually checked. Proposition 16.6, with its restriction on characteristic two, is not used.')
append_note('MilneLEC',
    'Additional integral Picard--Albanese inputs verified: Example 7.9(a) p.53; Theorem 22.1 pp.135--136, Corollary 22.2 and Theorem 22.4 p.136 with proof p.137; Theorem 24.1 p.144 and Remark 24.2 p.145. The bounded integral Chern-character paragraph on p.142 is not used for an unrestricted integral cycle map.')
append_note('CH04-ConradTrace2006',
    'For the codimension-two trace argument, Theorem 6.4(4), author p.21, was also opened: the trace map has finite kernel over the stated regular extension. This does not assert finite kernel for the ambient representative-to-trace map.')
write(bib_path, bib)

receipt = {
    'completed_utc': datetime.now(timezone.utc).isoformat(),
    'author': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B root',
    'changes': changes,
    'source_candidates_unchanged': True,
    'mathematical_scope': [
        'Reviewed SL-09 indices and constructive small-rank fiber products; no priority claim.',
        'Reviewed C.4b integral normalized correspondences, full-kernel denominator, torsion-sensitive index, and mixed ample degree-one Lefschetz.',
        'Reviewed original-field codimension-two trace, with actual surjectivity onto the trace and no finite-kernel claim for that surjection.'
    ],
    'consolidation': 'Two duplicated isogeny lemmas were replaced by references to stronger existing propositions. The distinct finite-level snake-lemma proof is retained under the existing Tate proposition, over an algebraic closure followed by prime-to-characteristic and Galois descent.',
    'not_claimed': ['Fresh build or visual acceptance', 'Chapter 4 admission', 'Master inventory placement', 'Whole-tome completeness'],
}
out = R / 'records/CH04_CHECKED_CORE_INTEGRATION_20261206.json'
assert not out.exists()
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({'files':len(changes),'receipt':str(out),'sha256':sha(out.read_bytes())}))
