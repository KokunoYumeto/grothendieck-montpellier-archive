#!/usr/bin/env python3
"""Integrate the frozen full-module proofs; retain both independent methods."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

R = Path(__file__).resolve().parents[1]
REC = R / 'records'
SRC = REC / 'derivations/ch03_blind_ks_full_clifford_supplement.tex'
DST = R / 'chapters/03_kuga_satake_saturation.tex'
PARENT = R / 'chapters/03_conditional_kuga_satake.tex'
BIB = R / 'TOME_references.bib'
STAMP = datetime.now(timezone.utc).isoformat()

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

assert sha(SRC) == '3806720da08ae7b72fbcfed92bc2c9622bf28d60a90579b3cabda712d2696c5b'
assert sha(PARENT) == '63f1938583179efec78478017832753cb7186aba35766bb9d9fd6a9ecc6f945e'
assert not DST.exists()
receipt = REC / 'CH03_KS_SATURATION_ROOT_INTEGRATION.json'
assert not receipt.exists()
history = REC / 'HISTORY_CH03_BEFORE_FULL_SATURATION_INTEGRATION'
assert not history.exists()
history.mkdir()
for p in [PARENT, BIB, R / 'chapters/00_ch03_new_findings.tex']:
    (history / p.name).write_bytes(p.read_bytes())
before = {str(p.relative_to(R)): sha(p) for p in [PARENT, BIB, R / 'chapters/00_ch03_new_findings.tex']}

s = SRC.read_text().split(r'\section{The assertions and their geometric role}', 1)[1].split(r'\appendix', 1)[0].strip()
s = r'''\subsection{Saturation at every endomorphism field}
\label{subsec:ch03-ks-full-saturation}

Once the full transcendental multiplication class is algebraic, its
two abelian slots generate every Hodge covariant with that target.
This assertion includes the special real and CM endomorphism fields.
The two proofs below identify the precise role of the full module:
multiplicity matrices in the first, invariant Clifford elements in
the second.

''' + s

s = s.replace('Two complete proofs are given below. The first uses spin constituents and their\nmultiplicity spaces. The second uses invariant elements of an auxiliary full\nClifford algebra and then descends through a finite amplification.',
'''The commuting endomorphism algebra acts independently on each multiplicity
space. At real embeddings of odd relative dimension, anticommutation
separates the coefficient matrices. Equivalently, invariant Clifford
volumes separate the embeddings inside a full algebra; finite amplification
then recovers the original even module.''')
s = s.replace('We also prove that any two admissible rational Hodge quadratic forms on the\nsame K3-type structure give isomorphic \\emph{full} weight-one even Clifford\nHodge structures. That assertion is independent of the classification used\nin Theorem~\\ref{thm:saturation}.',
'''Full-module form independence has a different mechanism: a complex
quadratic isometry gives an intertwiner for a common connected spin cover,
and the invertible intertwiner descends to the rationals. It does not
require the endomorphism-field classification.''')
s = s.replace('Every special real-even and CM case is proved below using elementary\nClifford and exterior-algebra models. In particular, relative CM dimension\none is included. The classification and the real relative-dimension bound\nare the only substantive external representation-theoretic inputs.',
'''The classical Clifford models and exterior representations are recalled
at their exact sources below. The saturation argument includes relative
CM dimension one and both real parities.''')

start = s.index(r'\begin{lemma}[Complex Clifford models]')
end = s.index(r'\begin{lemma}[Exterior transitions]', start)
s = s[:start] + r'''\paragraph{Classical Clifford models.}
For a complex quadratic space of dimension \(2r\), choose
\(V=U\oplus U^\vee\) with \(2q(u,\lambda)=\lambda(u)\). Then
\[
 C(V)\simeq\End(\Lambda^\bullet U).
\]
Vectors act by exterior multiplication and contraction; the even
algebra consists of its two parity-preserving matrix blocks. In
dimension \(2r+1\), the even algebra is a full matrix algebra of
degree \(2^r\), with its unique simple spin module. These are
\citet[Lemma~20.9, pp.~304--305; equation~(20.13) and
Proposition~20.15, pp.~305--306; Lemma~20.16 and equation~(20.18),
p.~306; Proposition~20.20, p.~307]{CH03-FultonHarris1991}.
The construction uses wedge and contraction operators satisfying the
Clifford relations; their occupation projectors give the matrix
blocks. The full regular module retains every block, which is the
feature needed for saturation.

''' + s[end:]
s = s.replace(r'By Lemma~\ref{lem:models},', 'By these classical Clifford models,')
old = '''The diagonal torus has distinct one-dimensional weight spaces on a wedge
power, indexed by subsets of a fixed size. Permutation matrices act
transitively on these subsets. This proves irreducibility, and the scalar
centers distinguish the multi-indices.'''
new = r'''Irreducibility of \(\Lambda^k U\) is the classical exterior-power
case of \citet[equation~(6.2), p.~77, and Theorem~6.3(4), p.~78]
{CH03-FultonHarris1991}; the scalar centers distinguish the multi-indices.
We record the adjacent-transition calculation, including the boundary
degrees, because it identifies exactly which coefficient blocks occur.'''
assert old in s
s = s.replace(old, new)

label_map = {
    'thm:saturation': 'thm:ch03-ks-full-saturation',
    'lem:amplification': 'lem:ch03-ks-nonzero-amplification',
    'lem:coefficients': 'lem:ch03-ks-independent-coefficient-matrices',
    'lem:orthogonal': 'lem:ch03-ks-graded-orthogonal-covariants',
    'lem:exterior': 'lem:ch03-ks-exterior-transitions',
    'thm:forms': 'thm:ch03-ks-full-form-isomorphism',
    'cor:cycles': 'cor:ch03-ks-saturated-cycle-targets',
    'prop:primitive': 'prop:ch03-ks-explicit-primitive-compression',
}
for old, new in label_map.items():
    s = s.replace('{' + old + '}', '{' + new + '}')

sections = {
    'Elementary representation and multiplicity facts': r'\subsubsection*{Multiplicity spaces and their covariants}',
    'First proof: spin constituents and multiplicity spaces': r'\subsubsection*{First proof: spin constituents and multiplicity spaces}\phantomsection\label{proof:ch03-ks-full-saturation}',
    'Second proof: invariant Clifford bimodules': r'\subsubsection*{Second proof: invariant Clifford bimodules}\phantomsection\label{proof:ch03-ks-invariant-clifford-saturation}',
    'Changing the admissible quadratic form': r'\subsection{Isomorphism of the full modules for different forms}\label{subsec:ch03-ks-full-form-isomorphism}',
    'Actual cycles and exact prescribed targets': r'\subsection{Algebraic consequences of full saturation}\label{subsec:ch03-ks-saturation-cycles}',
}
for old, new in sections.items():
    assert r'\section{' + old + '}' in s
    s = s.replace(r'\section{' + old + '}', new)
s = s.replace(r'\subsection*{The classification input}', r'\paragraph{The endomorphism-field classification.}')
s = s.replace(r'\subsection*{Mechanism}', r'\paragraph{Proof mechanism.}')
for title in ['The spin cover acting on the full module', 'Totally real multiplication, even relative dimension', 'Totally real multiplication, odd relative dimension', 'CM multiplication', 'Descent to rational coefficients', 'An even-dimensional full Clifford algebra', 'Reduction to invariant bimodule generation', 'Real multiplication: volume elements isolate embeddings', 'CM multiplication: degree idempotents isolate transitions']:
    s = s.replace(r'\subsection{' + title + '}', r'\paragraph{' + title + '.}')

# Only explicit prose references are rewritten; Tate twists (1) are untouched.
s = re.sub(r'(?<=in )\((\d+)\)|(?<=of )\((\d+)\)|(?<=by )\((\d+)\)|(?<=use )\((\d+)\)|(?<=By )\((\d+)\)|(?<=so )\((\d+)\)', lambda m: r'\eqref{eq:ch03-ks-saturation-' + next(g for g in m.groups() if g) + '}', s)
for word in ['Equation', 'Equations']:
    s = re.sub(word + r' \((\d+)\)', lambda m: word + r'~\eqref{eq:ch03-ks-saturation-' + m.group(1) + '}', s)
for n in [14, 21, 24, 32]:
    s = s.replace('(' + str(n) + ')', r'\eqref{eq:ch03-ks-saturation-' + str(n) + '}')
s = s.replace(r'\eqref{eq:ch03-ks-saturation-18}--(20)', r'\eqref{eq:ch03-ks-saturation-18}--\eqref{eq:ch03-ks-saturation-20}')
s = s.replace('in (34)', r'in \eqref{eq:ch03-ks-saturation-34}')
s = s.replace('implement (32)', r'implement \eqref{eq:ch03-ks-saturation-32}')

def equation(m):
    inside = m.group(1)
    tag = re.search(r'\\tag\{(\d+)\}', inside)
    if not tag:
        return m.group(0)
    n = tag.group(1)
    inside = re.sub(r'\\tag\{\d+\}', '', inside)
    return r'\begin{equation}\label{eq:ch03-ks-saturation-' + n + '}\n' + inside.strip() + '\n' + r'\end{equation}'
s = re.sub(r'\\\[(.*?)\\\]', equation, s, flags=re.S)
assert r'\tag{' not in s

for old, new in [('Zarhin', 'CH03-Zarhin1983'), ('VanGeemen', 'CH03-VanGeemen2006')]:
    s = s.replace('{' + old + '}', '{' + new + '}')
macros = {
    r'\R': r'\mathbb R', r'\Hg': r'\operatorname{Hg}',
    r'\Hdg': r'\mathrm{Hdg}', r'\SO': r'\operatorname{SO}',
    r'\Spin': r'\operatorname{Spin}', r'\GL': r'\operatorname{GL}',
    r'\Cl': 'C', r'\Span': r'\operatorname{span}', r'\opp': r'\mathrm{op}',
}
for old, new in macros.items():
    s = re.sub(re.escape(old) + r'(?![A-Za-z])', lambda m, val=new: val, s)

# Every explicitly delimited new proof gets its own page anchor.
last = None
lines = []
for line in s.splitlines():
    labs = re.findall(r'\\label\{((?:lem|thm|cor|prop):[^}]+)\}', line)
    if labs:
        last = labs[-1]
    lines.append(line)
    if line == r'\begin{proof}' and last:
        lines.append(r'\phantomsection\label{proof:' + last.split(':', 1)[1] + '}')
s = '\n'.join(lines) + '\n'

# Distinct proof outlines remain before the longer auxiliary arguments.
s = s.replace(r'\begin{proof}\n', r'\begin{proof}\n')
s += r'''
\paragraph{A finite test of the multiplicity step.}
For two orthogonal three-dimensional real-multiplication factors, the
full even regular Clifford module has dimension \(32\). Solving its
centralizer equations gives dimension \(64\); the two-sided orbit of
the two independent coefficient matrices has dimension \(128\).
Repeating one coefficient or keeping only left actions gives dimension
\(64\). Thus a nonzero coefficient in each factor is insufficient:
their independence and the two independent slot actions are essential.
The invariant-volume identity can be tested independently on Clifford
basis vectors; reversing its parity sign fails for both relative
dimensions \(3\) and \(4\). These finite checks illustrate the
conditions proved above, without replacing the proofs in all dimensions.
'''

assert not re.search(r'\\(?:ref|eqref)\{(?:thm:saturation|lem:models|lem:exterior|thm:forms|cor:cycles|prop:primitive)\}', s)
assert 'Sections~3' not in s
DST.write_text(s)

PARENT.write_text(PARENT.read_text().rstrip() + '\n\n' + r'\input{chapters/03_kuga_satake_saturation}' + '\n')

fragment = (REC / 'derivations/ch03_blind_ks_primary_imports.bib').read_text()
fragment = fragment[fragment.index('@article'):]
bib_names = {
    'BlindKSZarhin1983': 'CH03-Zarhin1983',
    'BlindKSRizovKS2006': 'CH03-RizovKS2006',
    'BlindKSRizovModuli2006': 'CH03-RizovModuli2006',
    'BlindKSVanGeemen2006': 'CH03-VanGeemen2006',
    'BlindKSKunnemann1993': 'CH03-Kunnemann1993',
}
for old, new in bib_names.items():
    assert '{' + new + ',' not in BIB.read_text()
    fragment = fragment.replace('{' + old + ',', '{' + new + ',')
fragment = fragment.replace('note = {Original scan inspected:', 'note = {Verified: original scan opened at')
fragment = fragment.replace('note = {Version 1, 20 August 2006; exact inspected locators refer to this preprint}', 'note = {Verified: version 1, 20 August 2006. Sections 2.1--2.5, especially equations (4), (6)--(10), Remark 2.5.6, Proposition 2.5.9 and the universal-family construction preceding Lemma 2.5.11, pp. 5--13, opened. These locators supply the full even Clifford representation, the fixed polarization and the algebraic level-family morphism. The coarse-space cover is finite surjective, not claimed etale at automorphism points.}')
fragment = fragment.replace('note = {Version 2, 21 August 2006; Theorems 6.1.2 and 6.2.2}', 'note = {Verified: version 2, 21 August 2006. Lemma 1.2.5 p. 5, Theorem 6.1.2 pp. 32--34, Example 6.1.6 p. 34 and Theorem 6.2.2 pp. 35--36 opened. Finite etale stack covers are distinguished from coarse-space morphisms.}')
fragment = fragment.replace('note = {Version 1, 29 September 2006; Theorem 2.8 and Lemma 3.2}', 'note = {Verified: version 1, 29 September 2006. Theorem 2.8 pp. 8--9 and Lemma 3.2 p. 10 opened, including the real relative-dimension bound. Sections 5.2--5.5 and Lemma 5.5 with its complete displayed proof, pp. 16--17, additionally opened for full spin restriction.}')
fragment = fragment.replace('note = {Theorem 5.2, printed p. 96; original scan visually inspected}', 'note = {Verified: Theorem 5.2 and its stated motivic inverse-Lefschetz scope, printed p. 96, opened in the original scan, with Theorem 5.1 on the same page. This is the algebraic inverse used in the surface-cover construction.}')
BIB.write_text(BIB.read_text().rstrip() + '\n\n' + fragment.rstrip() + '\n')

findings = R / 'chapters/00_ch03_new_findings.tex'
findings.write_text(findings.read_text().rstrip() + r'''

\paragraph{Full Clifford saturation at special endomorphism fields.}
For the transcendental Hodge structure of every projective complex K3
surface, left and right Hodge endomorphisms of its full even Clifford
module generate every covariant from that structure. The proof covers
all real and CM cases, with distinct multiplicity-space and invariant-volume
arguments (Theorem~\ref{thm:ch03-ks-full-saturation},
proofs on pp.~\pageref{proof:ch03-ks-full-saturation} and
\pageref{proof:ch03-ks-invariant-clifford-saturation}).

\paragraph{The full weight-one module under a change of form.}
Any two admissible rational forms on a K3-type Hodge structure give
isomorphic full even Clifford Hodge modules, including either sign
on the period plane. The rational intertwiner need not be an algebra
isomorphism (Theorem~\ref{thm:ch03-ks-full-form-isomorphism},
proof on p.~\pageref{proof:ch03-ks-full-form-isomorphism}).
''' + '\n')

labels = re.findall(r'\\label\{([^}]+)\}', s)
assert len(labels) == len(set(labels)), 'Duplicate local labels'
other = '\n'.join(p.read_text() for p in (R / 'chapters').glob('*.tex') if p != DST)
assert not set(labels) & set(re.findall(r'\\label\{([^}]+)\}', other)), 'Collision with existing chapter labels'
value = {
    'created_utc': STAMP, 'model': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human check',
    'source': {'path': str(SRC.relative_to(R)), 'sha256': sha(SRC)},
    'root_comparison': {'path': 'records/CH03_BLIND_KS_SUPPLEMENT_ROOT_COMPARISON.json', 'sha256': sha(REC / 'CH03_BLIND_KS_SUPPLEMENT_ROOT_COMPARISON.json')},
    'before': before,
    'after': {str(p.relative_to(R)): sha(p) for p in [DST, PARENT, BIB, findings]},
    'label_map': label_map, 'bibkey_map': bib_names,
    'preserved_methods': ['Spin multiplicity and independent real-odd coefficient matrices', 'Invariant Clifford bimodule with finite amplification', 'Connected spin-cover rational full-module form intertwiner', 'Two-slot actual-cycle conversion', 'Explicit primitive compression'],
    'known_result_treatment': 'Full complex Clifford-model reproof removed from production and replaced by exact opened Fulton--Harris locators and mechanism. Exterior irreducibility cited; the short adjacent-transition calculation retained for the precise covariant blocks. Full worker derivation remains frozen unchanged.',
    'limits': ['Cover/global-family addendum and pure-projector supplement still to be integrated', 'Full LuaLaTeX and visual checks pending', 'New mathematical statements require additions to the chapter inventory proposal before admission'],
    'master_mutations': False, 'chapter_admitted': False,
}
receipt.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'receipt': str(receipt.relative_to(R)), 'sha256': sha(receipt), 'new_file_lines': len(s.splitlines()), 'new_labels': len(labels)}, indent=2))
