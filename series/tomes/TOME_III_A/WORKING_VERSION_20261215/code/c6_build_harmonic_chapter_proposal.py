#!/usr/bin/env python3
"""Assemble the post-freeze harmonic proposal without modifying frozen inputs.

This is a source-aware assembly tool, not a reconstruction control or a proof.
It reads only the two authorized WIP proofs and the worker's frozen note.
"""
from pathlib import Path
import hashlib
import re
import json
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
WIP = ROOT / "records/work_in_progress"
fresh_path = WIP / "C6_full_harmonic_fresh.tex"
source_path = WIP / "C6_full_harmonic_source_aware.tex"
occ_path = WIP / "C6_arithmetic_conjunction_proofs.tex"
fresh = fresh_path.read_text()
source = source_path.read_text()
occ = occ_path.read_text()
assert hashlib.sha256(fresh_path.read_bytes()).hexdigest() == (
    "c10d195dc26ca2250607145a761a445879b68b1005d53e62a28a76ab985e27f0")


def between(text, begin, end):
    a = text.index(begin)
    b = text.index(end, a + len(begin))
    return text[a:b]


def environment(text, name):
    return re.search(r"\\begin\{" + name + r"\}.*?\\end\{" + name + r"\}",
                     text, re.S).group(0)


header = r"""% POST-FREEZE CHAPTER PROPOSAL ONLY.  Not included in TOME_BODY.
% Frozen fresh note: C6_full_harmonic_fresh.tex,
% SHA256 c10d195dc26ca2250607145a761a445879b68b1005d53e62a28a76ab985e27f0.
% This synthesis was assembled after the authorized comparison.
% No independent credit is retroactively assigned to source-aware additions.

\section{The full harmonic word, its integral scalar, and relative characters}
\label{sec:c6hmerge-main}

\paragraph{Domains and reconstruction scope.}
Throughout this chapter
\[
 G=\widehat{\mathrm{GT}},\qquad H=\iota(G_{\mathbb Q}),\qquad
 M=\ker\lambda,\qquad N=\ker(\lambda,\rho_2),\qquad
 D=M\cap\bigcap_{p\ {\rm prime}}\ker\rho_p.
\]
The Galois image \(H\) is the actual compact image; it is not
identified with full \(G\).  The coordinates are the full positive
Nakamura--Schneps coordinates.  The action and product are
\[
 \Phi_g(x)=x^{\lambda_g},\qquad
 \Phi_g(y)=f_g^{-1}y^{\lambda_g}f_g,\qquad
 f_{gh}=f_g\Phi_g(f_h),\qquad f_g\in\widehat F(x,y)'.
\]
The accepted arithmetic quotient gives \(G=NH=DH\), and hence
\(M=N(H\cap M)\).  These are exact products, not density assertions.

Two complete full-\(M\) word proofs are retained.  The first is the
direct rank-three argument frozen before reading the received target
proofs; it works with \(P=Y^{-2\rho_2}F\) and does not use a Galois
calibration or the product \(M=N(H\cap M)\).  The second is the
source-aware arithmetic calibration and two-cocycle proof.  The
signed refinement and the sixteen-point geometric argument were
read after that freeze and retain source-aware status.
The integral marking already proved in
Theorem~\ref{thm:aq-harmonic-integral-marking}, in the existing
six-point chapter, is not assigned a second inventory theorem here.
The sixteen-point construction below is an additional complete proof
of that same result.  Neither it nor its geometric inputs receive
retroactive statement-led independence credit.

\paragraph{Occurrence coverage.}
The normalized statement includes the complete branch factorization
of native152.105 as well as native101.33.  The full word and its
modular image give native101.17; the final combined comparison gives
native101.4.  The signed refinement is native101.61.  The two final
theorems state every clause of native152.266 and native152.268,
including their precise global and subgroup scopes.

"""

inputs = between(
    fresh,
    r"\subsection*{The full-GT and primary-source inputs}",
    r"\subsection*{Definition of the actual frame}")
inputs = inputs.replace(
    "Nakamura and Schneps (2000, relation (IV))",
    r"Nakamura and Schneps \cite[relation (IV)]{NS2000}")
inputs = inputs.replace(
    "Enriquez's (2007)\nTheorem 8.1 and equation (50)",
    r"Enriquez's Theorem 8.1 and equation (50)"
    "\n" + r"\cite[author pp.~30--32]{C5AEnriquez2007}")
inputs = inputs.replace(
    "Nakamura--Schneps (2000, Lemma 1.5)",
    r"Nakamura--Schneps \cite[Lemma~1.5]{NS2000}")
inputs = inputs.replace(
    "Herfort and Ribes (1985, Theorem B; more generally Theorem B').",
    r"Herfort and Ribes \cite[Theorem~B, p.~155; Theorem~B\(^{\prime}\),"
    "\n" + r"\S4, p.~159]{C5AHerfortRibes1985}.")
# The only use of this general theorem in the fresh uniqueness argument
# is its order-two special case. Other retained proofs use other factors.
inputs += r"""
\paragraph{Scope of the factor-centralizer input.}
Theorem B is stated for arbitrary profinite factors and every
nonidentity element of a factor; its full profinite scope is correct.
For the swap-fixed uniqueness argument only the order-two element
\(j\) in the \(C_2\) factor is needed.  The later source-aware
refinement also uses the centralizer of a procyclic free-factor
generator.  Neither application substitutes a pro-\(p\) theorem.

"""
accepted = between(
    fresh,
    r"\subsection*{Accepted scalar and residue interfaces}",
    r"\section{Schreier coordinates, cocycles, and central erasure}")
accepted += r"""
\paragraph{Geometric interfaces for the additional integral proof.}
The sixteen-point proof uses the previously constructed full-\(G\)
mixed genus-one actions, compatibility with labelled forgetting and
point pushing, and the full induced topology of the point-pushing
kernel.  It also uses the established finite-two-subgroup,
completed-normalizer and completed-centralizer interfaces in the
specified genus-zero and genus-one mapping class groups, the relative
regular-cover descent, and the full-prime genus-zero rigidity theorem
with its faithful five-point projection.  Their precise uses and
human locators are given in the proof.  These are accepted prior
interfaces, not newly proved assertions that every geometric map is
automatically GT-equivariant.  The beta crossed law and its
semilinear conjugation law used for residues are likewise the
already established laws of the canonical adelic beta function.

"""

frame = between(source,
    r"\subsection{The full free-group frame and its unique signed lift}",
    r"\subsection{The normalized word before specialization}")

schreier = between(fresh,
    r"\section{Schreier coordinates, cocycles, and central erasure}",
    r"\section{The actual harmonic word and the full signed lift}")
schreier = schreier.replace(
    "Furusho (2003, Lemmas 4.1--4.2).",
    r"Furusho \cite[Lemmas~4.1--4.2, pp.~105--106]{C5AFurusho2003}.")

normalized = between(source,
    r"\subsection{The normalized word before specialization}",
    r"\subsection{Arithmetic calibration and extension to all of \(M\)}")
normalized = normalized.replace(
    r"\begin{proposition}[The universal normalized harmonic word]",
    r"\begin{proposition}[The universal normalized harmonic word and branch factorization]")
normalized = normalized.replace(
    r"\end{equation}" + "\n" + r"\end{proposition}",
    r"""\end{equation}
Equivalently, writing \(f^+=\mathcal F=F_g\) on this subgroup and
putting
\[
                    h(A,B)=f^+(A,1,B),
\]
one has the complete branch identity
\begin{equation}\label{eq:c6hmerge-branch-factorization}
       f_g(A,B)=h(A,B)h(B,A)^{-1}
                       \quad\text{in }\widehat F(A,B).
\end{equation}
The symbol \(f^+\) here is this normalized canonical word on \(N\);
it does not identify an untransformed original Ihara word with
the canonical NS word.
\end{proposition}""")
old_start = r"""\begin{proof}
We retain the complete word-factorization argument of
Proposition~\ref{prop:aq-normalized-GF1-from-dyadic}.
The accepted full distribution relation and nonabelian dyadic
identities give"""
new_start = r"""\begin{proof}
For \(g\in N\), the coordinate \(r\) is zero, so the preceding
normalization has \(P=F_g=\mathcal F\).  The distribution identity,
Lemma~\ref{fresh:involution}, and Lemma~\ref{fresh:fourfactor},
whose complete derivations were printed above, give"""
assert old_start in normalized
normalized = normalized.replace(old_start, new_start)
old_credit = r"""The human inputs are Enriquez's full profinite theorem
\cite[Theorem~8.1, equation~(50), author pp.~30--32]{C5AEnriquez2007}
and Furusho's Lemmas~4.1--4.2
\cite[equations~(2)--(4), p.~102; pp.~105--106]{C5AFurusho2003},
with their full relation-IV hypotheses supplied canonically.
The additional coordinate factor in the general lift is one here,
because \(\rho_2=0\).  No arbitrary-level arithmetic Anderson
identity is being assumed for full \(G\).
"""
assert old_credit in normalized
normalized = normalized.replace(old_credit, r"""These identities have
been derived in the positive convention from the stipulated full IV,
the ordinary GT relations and Enriquez's full distribution theorem.
No arbitrary-level arithmetic Anderson identity is being assumed on
full \(G\).
""")
normalized = normalized.replace(
    r"""The full-group uniqueness just proved identifies the frame,
yielding \eqref{eq:c6harmfull-normalized-free}.""",
    r"""The full-group uniqueness proved above identifies the frame,
yielding \eqref{eq:c6harmfull-normalized-free}.  With
\(h(A,B)=\mathcal F(A,1,B)\), the same displayed factorization is
exactly \eqref{eq:c6hmerge-branch-factorization}; thus no additional
argument or independently chosen branch word is being suppressed.""")

general_beta = between(fresh,
    r"\begin{proposition}\label{fresh:beta-general}",
    r"\begin{theorem}\label{fresh:full-signed}")
general_beta = general_beta.replace(
    r"Lemma \ref{fresh:fixed}",
    r"Lemma~\ref{lem:c6harmfull-swap}")

arith = between(source,
    r"\subsection{Arithmetic calibration and extension to all of \(M\)}",
    r"\subsection{The full signed refinement}")
full_statement = environment(arith, "theorem")
full_source_proof = arith[arith.index(full_statement) + len(full_statement):].strip()
assert full_source_proof.startswith(r"\begin{proof}")
full_source_proof = full_source_proof.replace(
    r"\begin{proof}",
    r"\begin{proof}[Second proof of Theorem~\ref{thm:c6harmfull-primitive}]",
    1)
arithmetic_lemma = arith[:arith.index(full_statement)]
arithmetic_lemma = arithmetic_lemma.replace(
    r"\subsection{Arithmetic calibration and extension to all of \(M\)}",
    r"\subsection{Second full-\(M\) method: arithmetic calibration and two cocycles}")
arithmetic_lemma = arithmetic_lemma.replace(
    "The original received proof cites the later harmonic-II paper;\n"
    "the directly read earlier primary statement already supplies\n"
    "the identical bounded arithmetic input.",
    "The earlier primary equation supplies this bounded arithmetic\n"
    "input directly.  It is used only on the actual subgroup\n"
    "\\(H\\cap M\\); it is not asserted on full \\(G\\) by its human source.")

fresh_signed_region = between(fresh,
    r"\begin{theorem}\label{fresh:full-signed}",
    r"\section{The mod-\(3\) comparison and the dyadic conjunction}")
fresh_signed_proof = environment(fresh_signed_region, "proof")
fresh_signed_proof = fresh_signed_proof.replace(
    r"\begin{proof}",
    r"\begin{proof}[First proof: direct full-\(M\) rank-three method]",
    1)
fresh_signed_proof = fresh_signed_proof.replace(
    r"Put \(A=u^2,\ B=v^2,\ s=uvu,\ z=s^2=(uv)^3\).",
    r"Fix \(g\in M\), and write \(r=\rho_2(g)\) and \(F=F_g\)."
    "\n" + r"Put \(A=u^2,\ B=v^2,\ s=uvu,\ z=s^2=(uv)^3\).")
fresh_signed_proof = fresh_signed_proof.replace(
    "On \\(N\\), \\(r=0\\), giving both displayed specializations.",
    "On \\(N\\), \\(r=0\\), recovering the normalized specialization.\n"
    "In the modular quotient, \\(x=u^2\\) and \\(\\tau=u^{-1}\\),\n"
    "so \\(x=(\\tau^{-1})^2\\); the two displayed modular forms follow.")
full_direct = (
    r"\subsection{First full-\(M\) method: the direct normalized word}"
    "\n\n" + general_beta + "\n" + full_statement + "\n" +
    fresh_signed_proof + "\n\n")

refinement = between(source,
    r"\subsection{The full signed refinement}",
    r"\subsection{The integral scalar and the already established six-point method}")

integral_definitions = between(source,
    r"\subsection{The integral scalar and the already established six-point method}",
    r"\begin{theorem}[One integral Gaussian identification]")
integral_definitions = integral_definitions.replace(
    r"\subsection{The integral scalar and the already established six-point method}",
    r"\subsection{An additional sixteen-point proof of the existing integral marking}")
integral_definitions += r"""
\paragraph{The result being proved again.}
Theorem~\ref{thm:aq-harmonic-integral-marking} already states and
proves, through its six-point construction, that one fixed integral
identification of quadratic orders gives
\[
                    W_g=B_g^{\rm ad}(i,-1)\qquad(g\in N)
\]
simultaneously at every coefficient prime, and that the opposite
identification conjugates all values simultaneously.  The complete
six-point proof remains in that theorem's existing chapter.  The
following is a distinct additional proof of that same theorem,
using the full sixteen-point construction.  It introduces no second
inventory theorem for native101.106.

"""
sixteen = between(source,
    r"\subsection{A distinct supplied method: sixteen labelled points and a quartic}",
    r"\paragraph{The odd residue consequence.}")
sixteen = sixteen.replace(
    r"\subsection{A distinct supplied method: sixteen labelled points and a quartic}",
    r"\paragraph{The sixteen labelled points and the fixed quartic.}")
sixteen = sixteen.replace(
    r"\begin{proof}[Second proof of Theorem~\ref{thm:c6harmfull-integral}]",
    r"\begin{proof}[Additional sixteen-point proof of Theorem~\ref{thm:aq-harmonic-integral-marking}]")
sixteen = sixteen.replace(
    "Both actions are trivial on the quotient modulo four.",
    "Both actions induce the identity automorphism of the quotient\n"
    "\\(\\mathrm{SL}_2(\\mathbb Z/4)\\).")
sixteen = sixteen.replace(
    "Retain the four branch points and one nonbranch pair.",
    "Retain the four branch points and the sphere image of one\nnonbranch pair.")
sixteen = sixteen.replace(
    r"""For the other factor, the class-two three-cycle at multiplier
one gives \(R_g(1,1)=0\); equivalently three times its
commutator coefficient is zero in \(\widehat{\mathbb Z}\).""",
    r"""For the other factor, let \(c_g=R_g(1,1)\) be the class-two
commutator coefficient.  In the free class-two quotient write
\(z=(xy)^{-1}\).  Each of \([x,y]\), \([z,x]\), and \([y,z]\)
has the same degree-two commutator class: this follows from the
determinants of their abelian exponent pairs.  The multiplier-one
three-cycle therefore gives \(3c_g=0\).  Multiplication by three is
injective on \(\widehat{\mathbb Z}\), so \(R_g(1,1)=0\).""")

combined = between(source,
    r"\begin{corollary}[The combined native harmonic comparison]",
    r"\subsection{Bounded source exposure, human dependencies, and controls}")
combined = combined.replace(
    r"\ref{thm:c6harmfull-integral}",
    r"\ref{thm:aq-harmonic-integral-marking}")

dyadic = between(occ,
    r"\subsection{The complete normalized harmonic comparison}",
    r"\subsection{The cubic word, the actual eighth root, and the tame criterion}")
dyadic = dyadic.replace(
    r"\ref{prop:aq-normalized-GF1-from-dyadic}",
    r"\ref{prop:c6harmfull-normalized}")
dyadic = dyadic.replace(
    r"""Set \(J=\operatorname{diag}(1,-1)\).  Direct matrix multiplication
gives \(JUJ^{-1}=U^2\) and \(JSJ^{-1}=-S\).""",
    r"""Set \(J=\operatorname{diag}(1,-1)\).  Over the integers,
\(JUJ^{-1}=U^{-1}\) and \(JSJ^{-1}=-S\); modulo three,
\(U^{-1}=U^2\).  Thus the two identities used below are signed
matrix identities over \(\mathbb F_3\).""")
residue = occ[occ.index(
    r"\subsection{The integral harmonic value and every odd relative character}"):]

tail = r"""
\paragraph{Proof provenance and exact retained scope.}
The direct \(P=Y^{-2\rho_2}F\) word proof and the elementary
relative-extension arguments were frozen by the separate
GPT-6 Astra (OpenAI), ChatGPT Pro mode worker at
2026-12-13T20:21:48.489733+00:00 before exposure to the received
harmonic target proofs.  The full-GT IV theorem, its
frame--Schreier coordinate comparison, full distribution, the actual
matrix-frame definitions, and the named arithmetic/residue interfaces
were permitted imports.  The simultaneous integral marking was
expressly imported in that fresh reconstruction.

The arithmetic two-cocycle method, the complete signed refinement,
and the sixteen-point proof in the present chapter were retained
after comparison with the source-aware reconstruction.  They are
not additional independently frozen proofs.  The supplied
six-point proof remains complete in
Theorem~\ref{thm:aq-harmonic-integral-marking}; the sixteen-point
proof above supplements that exact result.
The branch-factorization occurrence native152.105 was read only
after the freeze, although its entire formula was already derived
in the frozen normalized-word argument.  This supports reuse of
that proof, not a claim that the occurrence itself was independently
read before the freeze.
The frozen notes, actual primary-source exposure, exact controls,
and post-freeze comparison remain separately preserved.
No compilation is part of this proposal.
"""

proposal = "\n\n".join([
    header, inputs, accepted, frame, schreier, normalized, full_direct,
    arithmetic_lemma, full_source_proof, refinement,
    integral_definitions, sixteen, combined, dyadic, residue, tail])

# Keep tracking identifiers in the comparison, not in the printed mathematics.
proposal = re.sub(
    r"\\paragraph\{Occurrence coverage\.\}.*?(?=\\subsection)",
    "", proposal, flags=re.S)
proposal = proposal.replace(
    "six-point chapter, is not assigned a second inventory theorem here.",
    "six-point chapter, receives a distinct supplementary proof below.")
proposal = proposal.replace(
    "The two accepted internal statements\n"
    r"\texttt{thm:iv-full} and" + "\n" +
    r"\texttt{cor:h17-schreier-frame-under-IV} supply, for every \(g\in G\),",
    r"Theorem~\ref{thm:iv-full} and"
    "\n" + r"Corollary~\ref{cor:h17-schreier-frame-under-IV} supply,"
    "\n" + r"for every \(g\in G\),")
proposal = proposal.replace("its sole use.", "each use.")
proposal = proposal.replace(
    "This is precisely the already proved\n"
    " native101.106 and the second clause of native101.4.",
    "This is the already proved\n"
    r" Theorem~\ref{thm:aq-harmonic-integral-marking}.")
proposal = proposal.replace(
    r" \texttt{prop:aq-two-finite-defects} and",
    r" Proposition~\ref{prop:aq-two-finite-defects} and")
proposal = proposal.replace(
    r" \texttt{prop:aq-harmonic-finite-global} supply",
    r" Proposition~\ref{prop:aq-harmonic-finite-global} supply")
proposal = proposal.replace(
    "This does not change the native target.",
    "All signed conjugacy assertions below have this multiplier-one scope.")
proposal = proposal.replace(
    "This is exactly the ordered rank-three Schreier word in native101.33.",
    "This is the ordered rank-three Schreier word used below.")
proposal = proposal.replace(
    "It introduces no second\ninventory theorem for native101.106.",
    "Its conclusion is the same integral marking theorem.")
proposal = proposal.replace(
    "Use the native definitions on", "Use the definitions on")

# The coordinate law already exists in the tome. Retain the whole derivation
# as an additional proof of that proposition, without a new lemma statement.
cocycle_block = between(
    proposal, r"\begin{lemma}\label{fresh:cocycle}", r"Fix \(g\in M\)")
cocycle_replacement = cocycle_block.replace(
    r"\begin{lemma}\label{fresh:cocycle}",
    r"""\paragraph{An additional proof of the coordinate law.}
We retain a complete proof of
Proposition~\ref{prop:aq-schreier-coordinate-law} in the present
positive convention.  Its assertions are the following.""", 1)
cocycle_replacement = cocycle_replacement.replace(r"\end{lemma}", "", 1)
cocycle_replacement = cocycle_replacement.replace(
    r"\begin{proof}",
    r"\begin{proof}[Additional proof of Proposition~\ref{prop:aq-schreier-coordinate-law}]",
    1)
proposal = proposal.replace(cocycle_block, cocycle_replacement, 1)
proposal = proposal.replace("fresh:cocycle", "prop:aq-schreier-coordinate-law")

# Catalogue links belong to the mathematical result titles.
proposal = proposal.replace(
    r"\begin{proposition}[The universal normalized harmonic word and branch factorization]",
    r"""\begin{proposition}[The normalized harmonic word and branch factorization;
\href{https://kokunoyumeto.github.io/results-library/c/0101/index.html#e-vol-i-a-tower-papers-thm-aq-harmonic-word}{catalogue 101.33};
\href{https://kokunoyumeto.github.io/results-library/c/0152/2/index.html#e-gt-after-h17-lem-dyadic-branch-word}{catalogue 152.105}]""")
proposal = proposal.replace(
    r"\begin{theorem}[Full harmonic primitive]",
    r"""\begin{theorem}[Full harmonic primitive;
\href{https://kokunoyumeto.github.io/results-library/c/0101/index.html#e-vol-i-a-tower-papers-thm-aq-full-harmonic-primitive}{catalogue 101.17}]""")
proposal = proposal.replace(
    r"\begin{proposition}[A second full-\(M\) word identity]",
    r"""\begin{proposition}[A second full-\(M\) word identity;
\href{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html#e-vol-i-a-tower-papers-prop-aq-full-harmonic-braid-refinement}{catalogue 101.61}]""")
proposal = proposal.replace(
    r"\begin{corollary}[The combined native harmonic comparison]",
    r"""\begin{corollary}[The harmonic word and its integral scalar;
\href{https://kokunoyumeto.github.io/results-library/c/0101/index.html#e-vol-i-a-tower-papers-thm-aq-main-harmonic-comparison}{catalogue 101.4}]""")
proposal = proposal[:proposal.index(
    r"\paragraph{Proof provenance and exact retained scope.}")] + (
    "\n% Detailed post-freeze occurrence tracking and independent-credit scope\n"
    "% are retained in C6_full_harmonic_postfreeze_comparison.md.\n")

# Use ordinary TeX/tome notation rather than private standalone macros.
for old, new in [
    (r"\Fhat", r"\widehat F"),
    (r"\Bhat", r"\widehat B"),
    (r"\zhat", r"\widehat{\mathbb Z}"),
    (r"\GT", r"\widehat{\mathrm{GT}}"),
    (r"\F", r"\mathbb F"),
    (r"\Z", r"\mathbb Z"),
    (r"\cts", r"\mathrm{cts}"),
    (r"\ab", r"\mathrm{ab}"),
    (r"\Inn", r"\operatorname{Inn}"),
]:
    proposal = proposal.replace(old, new)
proposal = re.sub(r"\\cl\{([^{}]*)\}",
                  lambda m: r"\overline{\langle " + m.group(1) + r"\rangle}",
                  proposal)
# Every new label receives a unique chapter prefix.
proposal = proposal.replace("c6harmfull-", "c6hmerge-")
proposal = proposal.replace("fresh:", "c6hmerge:")
proposal = proposal.replace("c6hmerge:frame-definition", "eq:c6hmerge-frame")
proposal = proposal.replace("thm:c6occ-harmonic-dyadic", "thm:c6hmerge-harmonic-dyadic")
proposal = proposal.replace("thm:c6occ-harmonic-beta-residue", "thm:c6hmerge-harmonic-beta-residue")

# One label per AMS display: keep all formulas, split the two imported aligns.
def split_multilabel_align(match):
    body = match.group(1)
    if body.count(r"\label") <= 1:
        return match.group(0)
    rows = body.split(r"\\")
    assert all(r"\label" in row for row in rows if row.strip())
    return "\n".join(
        "\\begin{equation}\n" + row.strip().replace("&", "") +
        "\n\\end{equation}" for row in rows if row.strip())

proposal = re.sub(r"\\begin\{align\}(.*?)\\end\{align\}",
                  split_multilabel_align, proposal, flags=re.S)
# Retain a single top-level section; subsequent source sections are subsections.
first_section = proposal.index(r"\section{")
tail_start = first_section + len(r"\section{")
proposal = proposal[:tail_start] + proposal[tail_start:].replace(
    r"\section{", r"\subsection{")

labels = re.findall(r"\\label\{([^}]+)\}", proposal)
assert len(labels) == len(set(labels)), "Duplicate proposal labels"
assert r"\label{thm:aq-harmonic-integral-marking}" not in proposal
assert r"\label{thm:c6hmerge-integral}" not in proposal
assert r"\label{eq:c6hmerge-branch-factorization}" in proposal
assert proposal.count(r"\begin{theorem}") == proposal.count(r"\end{theorem}")
for env in ["lemma", "proposition", "proof", "equation", "corollary", "enumerate"]:
    assert proposal.count(r"\begin{" + env + "}") == proposal.count(
        r"\end{" + env + "}"), env
for env in ["align", "equation", "gather", "multline"]:
    for m in re.finditer(r"\\begin\{" + env + r"\}(.*?)\\end\{" + env + r"\}",
                         proposal, re.S):
        assert m.group(1).count(r"\label") <= 1, (env, m.group(1))
assert not any(macro in proposal for macro in
               [r"\Fhat", r"\Bhat", r"\zhat", r"\cl{", r"\GT", r"\cts"])

references = set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", proposal))
internal_missing = sorted(
    ref for ref in references
    if ("c6hmerge" in ref) and ref not in labels)
assert not internal_missing, internal_missing

out = WIP / "01aq_full_harmonic.tex"
out.write_text(proposal)
report = {
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "status": "post-freeze source-aware chapter proposal",
    "proposal": str(out),
    "lines": len(proposal.splitlines()),
    "bytes": len(proposal.encode()),
    "sha256": hashlib.sha256(proposal.encode()).hexdigest(),
    "new_label_count": len(labels),
    "duplicate_labels": [],
    "multiple_labels_in_one_AMS_display": [],
    "unresolved_internal_references": [],
    "external_accepted_references": sorted(references - set(labels)),
    "source_inputs": [
        {"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
        for p in (fresh_path, source_path, occ_path)],
    "frozen_input_unchanged": True,
    "compiled": False,
}
(WIP / "C6_full_harmonic_proposal_structure.json").write_text(
    json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
