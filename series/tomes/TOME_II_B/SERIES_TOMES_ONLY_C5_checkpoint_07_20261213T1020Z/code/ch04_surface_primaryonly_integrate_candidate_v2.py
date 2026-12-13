#!/usr/bin/env python3
"""Create the authorized integrated-format chapter from the worker's frozen candidate.

Only the worker's own frozen mathematical source is read. The separate, narrowly
authorized style-declaration reads are recorded below. No inherited proof,
wrapper content, master, or active bibliography is opened by this program.
"""
import base64
import datetime
import hashlib
import json
from pathlib import Path
import re

ROOT=Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
DEST=ROOT/"chapters"/"04_surface_reduction.tex"
CODE=ROOT/"code"
REC=ROOT/"records"/"derivations"
expected="30945a370736057f1ec4dcc42643014186cff3d7591fbc39398fb6d77f613bae"
choices=[
 ROOT/"code"/"ch04_surface_primaryonly_section_candidate.tex",
 Path("/tmp/tome_ch04_post_checkpoint18/surface/code/ch04_surface_primaryonly_section_candidate.tex"),
]
source=next((p for p in choices if p.exists()),None)
if source is None:
    raise FileNotFoundError("Worker's frozen candidate is unavailable")
raw=source.read_bytes()
if hashlib.sha256(raw).hexdigest()!=expected:
    raise ValueError("Own frozen source hash differs; no inherited source will be substituted")
old=raw.decode("utf-8")
markers=[
 r"\subsection*{1. Numerical amplification over the original field}",
 r"\subsection*{2. Transfer to \(\mathcal D(F)\) with every test over \(k\)}",
 r"\subsection*{3. An ample-Hodge factor produces a surface in \(\mathcal D(F)\)}",
 r"\subsection*{4. Reduction of an arbitrary surface}",
]
positions=[old.index(x) for x in markers]
parts=[]
for i,marker in enumerate(markers):
    end=positions[i+1] if i+1<len(markers) else old.rindex(r"\end{proof}")
    parts.append(old[positions[i]+len(marker):end].strip()+"\n")

amp,transfer,model,main=parts
replacements=[
 (r"X\in\mathcal D(k)",r"X\in\mathcal D(F)"),
 (r"Z_{\overline k}",r"Z_{\overline F}"),
 (r"Y_{\overline k}",r"Y_{\overline F}"),
 (r"X_{\overline k}",r"X_{\overline F}"),
 (r"\mathbf P^1_{\overline k}",r"\mathbf P^1_{\overline F}"),
 (r"\overline k",r"\overline F"),
 (r"over \(k\)",r"over \(F\)"),
 (r"k(X)",r"F(X)"),
 (r"T_\ell(X/k)",r"T_\ell(X/F)"),
]
for before,after in replacements:
    amp=amp.replace(before,after)
amp=amp.replace(
 "Thus all the hypotheses in the second statement hold simultaneously\nfor \\(m\\) large.",
 "Thus all the geometric and numerical conditions asserted in the lemma\nhold simultaneously for \\(m\\) large."
)
amp=amp.replace(
 "For any actual fixed\nclass \\(\\alpha\\) on \\(X\\), the class \\(f^*\\alpha\\) is actual fixed on \\(Y\\),\nso it is represented by a divisor combination \\(\\delta\\) over \\(F\\).",
 "Suppose that \\(T_\\ell(Y/F)\\) holds. For any actual fixed\nclass \\(\\alpha\\) on \\(X\\), the class \\(f^*\\alpha\\) is actual fixed on \\(Y\\),\nso it is represented by a divisor combination \\(\\delta\\) over \\(F\\)."
)
amp=amp.replace(
 "We have proved the Tate assertion for every \\(X\\in\\mathcal D(F)\\).",
 "Thus \\(T_\\ell(Y/F)\\) implies \\(T_\\ell(X/F)\\)."
)
if r"Suppose that \(T_\ell(Y/F)\)" not in amp:
    raise ValueError("Conditional Tate descent insertion did not match")
transfer=transfer.replace("The case \\(r=1\\) is already established.","The case \\(r=1\\) is the hypothesis.")
transfer=transfer.replace(
 "Subtract its ample component to arrange\n\\(\\alpha_1\\cdot h_1=0\\).",
 "Replace it by the primitive class\n\\[\n \\alpha_1-\\frac{\\alpha_1\\cdot h_1}{h_1^2}h_1.\n\\]\nThe subtracted ample component is algebraic over \\(F\\), and the new\nclass satisfies \\(\\alpha_1\\cdot h_1=0\\)."
)
transfer=transfer.replace(
 "Every application of the original restricted hypothesis has remained\nover \\(k\\).",
 "Every use of the Tate hypothesis in this lemma has remained over \\(k\\)."
)
model_start=model.index(r"\paragraph{A regular model with vanishing irregularity.}")
model=model[model_start:]
model=model.replace(
 "is therefore geometrically connected, pointed over \\(K\\), finite\netale, and of degree \\(M\\).",
 "is geometrically connected by the connected-cover argument just given\nfor \\(P_{\\overline F}\\). It is pointed over \\(K\\), finite etale, and of\ndegree \\(M\\)."
)
main=main.replace(
 "No finite-field-pencil theorem is needed: the extension \\(F/k\\)\nhas already been covered by Step~2.",
 "No finite-field-pencil theorem is needed: the extension \\(F/k\\)\nis covered by Lemma~\\ref{lem:ch04-surface-finite-extension-transfer}."
)
main=main.replace(
 "If \\(A\\ne0\\), Step~3 produces \\(Y\\in\\mathcal D(F)\\) whose\ngeneric Jacobian has \\(A\\) as an isogeny factor.\nStep~2 gives \\(T_\\ell(Y/F)\\).",
 "If \\(A\\ne0\\), Lemma~\\ref{lem:ch04-surface-simply-connected-jacobian-factor}\nproduces \\(Y\\in\\mathcal D(F)\\) whose generic Jacobian has \\(A\\) as an\nisogeny factor. The Tate assertion \\(T_\\ell(Y/F)\\) is available by\nLemma~\\ref{lem:ch04-surface-finite-extension-transfer} and the amplification\nstep."
)

head=r"""% Integrated-format candidate prepared after the immutable CP18 snapshot.
% Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
% No human check claimed. No inherited alternative proof was read.
% Source-assisted complete proof v2:
% SHA256 decf37a0a91d986f34e9f08dd956a1e936290565998f84afe60dadb79f179dda
% Prior production candidate:
% SHA256 30945a370736057f1ec4dcc42643014186cff3d7591fbc39398fb6d77f613bae
% Initial pre-source freeze:
% 2026-12-06 01:18:38 UTC
% SHA256 326444228a322ee4116bafd859bb272b6a51c9356c1b97e06b5905ae6a9ceb9c
% This file does not alter the active wrapper, bibliography, or masters.
% All Yuan page locators refer to the 38-page PKU author manuscript.

\chapter{Reduction to simply connected surfaces with prescribed numerical growth}
\label{chap:ch04-surface-reduction}

Let \(k=\mathbf F_q\), let \(p=\operatorname{char}(k)\), and let
\(\ell\ne p\) be a prime. For a smooth projective geometrically connected
surface \(X\) over a finite field \(F\), denote by \(T_\ell(X/F)\) the
surjectivity of
\[
 \operatorname{Div}(X)\otimes_{\mathbf Z}\mathbf Q_\ell
 \longrightarrow
 H^2_{\mathrm{\acute et}}(X_{\overline F},\mathbf Q_\ell(1))
 ^{\operatorname{Frob}_F=1}.
\]
The divisors in this definition are defined over \(F\), and the target
consists of actual Frobenius-fixed classes. For a finite extension \(F/k\),
let \(\mathcal D(F)\) be the class of smooth projective geometrically
connected surfaces \(X/F\) such that
\[
 \pi_1^{\mathrm{\acute et}}(X_{\overline F})=1,
 \qquad H^1(X,\mathcal O_X)=0.
\]

The main mechanism starts from Yuan's passage from a surface pencil to
an ample-Hodge abelian factor, together with his regular model whose
first coherent direct image is the dual Hodge bundle
\citep[Th.~1.1, author ms.\ p.~2; Th.~4.5, pp.~33--34]{CH04surfYuan2021}.
The section of that model makes its geometric fundamental group an
abelian quotient of the generic abelian fiber. Vanishing of
\(H^1(\mathcal O)\), Artin--Schreier, Kummer, and Neron--Severi finite
generation make this quotient finite of order prime to \(p\).
A section-defined finite etale cover removes it over the same finite
field, while the resulting prime-to-\(p\) isogeny preserves the ample
Hodge bundle.

Poonen's finite-field Bertini theorems and the ample Lefschetz theorem
then produce a surface in \(\mathcal D(F)\). A conjugate-product
Frobenius trace keeps every use of the Tate hypothesis over the
original \(k\). Finally, adjunction on \(X\times\mathbf P^1\) supplies
the canonical and numerical conditions. The last arithmetic passage
uses the numerical Tate--BSD comparison, separately from the
ordinary-node geometry of the initial pencil.

\begin{theorem}[Reduction over the original finite field]
\label{thm:ch04-surface-original-field-tate-reduction}
Fix an integer \(N\geq1\) and a real number \(\varepsilon>0\).
The following statements are equivalent.
\begin{enumerate}
\item \(T_\ell(S/k)\) holds for every smooth projective geometrically
connected surface \(S/k\).
\item \(T_\ell(Y/k)\) holds for every smooth projective geometrically
connected surface \(Y/k\) satisfying
\[
 \pi_1^{\mathrm{\acute et}}(Y_{\overline k})=1,\qquad
 H^1(Y,\mathcal O_Y)=0,\qquad
 \omega_Y\ \text{very ample},
\]
\[
 K_Y^2\geq N,\qquad p_g(Y)\geq N,\qquad c_2(Y)>0,\qquad
 \left|\frac{K_Y^2}{c_2(Y)}-1\right|<\varepsilon.
\]
\end{enumerate}
The equivalence holds in every characteristic, including characteristic
two. All surfaces tested in the second statement are defined over the
original field \(k\).
\end{theorem}

We establish the three constructions separately before proving
Theorem~\ref{thm:ch04-surface-original-field-tate-reduction}.

\section{Amplification of the canonical and numerical invariants}
\label{sec:ch04-surface-numerical-amplification}

\begin{lemma}[Numerical amplification with divisor descent]
\label{lem:ch04-surface-numerical-amplification}
Let \(F\) be a finite field and let \(X\in\mathcal D(F)\).
For every \(N\geq1\) and \(\varepsilon>0\), there are arbitrarily large
integers \(m\), a smooth projective geometrically connected surface
\(Y/F\), and a proper generically finite morphism \(f:Y\to X\) of
degree \(m\), such that
\[
 \pi_1(Y_{\overline F})=1,\quad H^1(Y,\mathcal O_Y)=0,\quad
 \omega_Y\ \text{very ample},
\]
\[
 K_Y^2\geq N,\quad p_g(Y)\geq N,\quad c_2(Y)>0,\quad
 \left|K_Y^2/c_2(Y)-1\right|<\varepsilon.
\]
For each such construction, \(T_\ell(Y/F)\) implies \(T_\ell(X/F)\).
\end{lemma}

\proofidea
A high hypersurface of \(X\times\mathbf P^1\) preserves the two
vanishing conditions and supplies a generically finite projection to
\(X\). Its two Chern numbers have the same positive cubic leading
term.
\begin{enumerate}
\item Use finite-field Bertini to choose a smooth divisor of class
\(m(A+B)\) over \(F\).
\item Apply ample Lefschetz and negative-twist vanishing to preserve
the geometric fundamental group, \(H^1(\mathcal O)\), and geometric
connectedness.
\item Use adjunction and eventual global generation to make the
canonical bundle very ample.
\item Compute \(K_Y^2\), \(c_2(Y)\), and \(p_g(Y)\) exactly, and choose
one \(m\) satisfying all numerical inequalities.
\item Push a divisor representing a pulled-back fixed class along
\(Y\to X\), then divide by the degree in \(\mathbf Q_\ell\).
\end{enumerate}

\begin{proof}
"""
after_amp=r"""
\end{proof}

\section{Finite extensions while the Tate hypothesis stays over \(k\)}
\label{sec:ch04-surface-finite-extension-transfer}

\begin{lemma}[Conjugate-product transfer]
\label{lem:ch04-surface-finite-extension-transfer}
Assume that \(T_\ell(U/k)\) holds for every \(U\in\mathcal D(k)\).
Then \(T_\ell(X/F)\) holds for every finite extension \(F/k\) and
every \(X\in\mathcal D(F)\).
\end{lemma}

\proofidea
Descend the product of the conjugates of \(X\) to \(k\). An orbit sum
of an actual \(\operatorname{Frob}_F\)-fixed class is actually
\(\operatorname{Frob}_k\)-fixed on that product. After a surface cut,
a primitive intersection calculation recovers the original class
by divisor pushforward.
\begin{enumerate}
\item Descend the conjugate product and its norm polarization to a
smooth projective variety over \(k\).
\item Cut it to a surface in \(\mathcal D(k)\) using finite-field
Bertini, ample Lefschetz, and coherent vanishing.
\item Subtract the ample component of the given class and form its
actual Frobenius-fixed orbit sum.
\item Represent the restriction by a divisor over \(k\), base change
to \(F\), and push to one factor; primitivity removes all cross terms.
\end{enumerate}

\begin{proof}
"""
after_transfer=r"""
\end{proof}

\section{A simply connected model for the ample-Hodge factor}
\label{sec:ch04-surface-simply-connected-model}

\begin{lemma}[A Jacobian factor on a simply connected surface]
\label{lem:ch04-surface-simply-connected-jacobian-factor}
Let \(F\) be a finite field, put \(K=F(t)\), and let \(A/K\) be a
nonzero abelian variety with everywhere semiabelian reduction.
Suppose that its Neron Hodge bundle \(\Omega_A\) on
\(\mathbf P^1_F\) is ample.
There is a surface \(Y\in\mathcal D(F)\) with a dominant generically
smooth morphism \(Y\to\mathbf P^1_F\) whose generic fiber \(C/K\)
is a smooth projective geometrically connected curve and such that
\(A\) is an isogeny factor of \(\operatorname{Jac}(C)\).
\end{lemma}

\proofidea
Yuan's regular model first gives \(H^1(\mathcal O)=0\). Its generic
abelian fiber and rational section force its geometric fundamental
group to be finite and prime to \(p\). Remove that group by a
section-defined cover, retain Hodge positivity through the resulting
isogeny, and apply the regular-model construction once more.
\begin{enumerate}
\item Apply Yuan's model theorem to \(A^\vee\) and use Stein
factorization and Leray to obtain \(H^1(P,\mathcal O_P)=0\).
\item Show that \(\pi_1(P_{\overline F})\) is abelian by restricting
covers to the geometric generic fiber, and prove that it is finite
of order prime to \(p\) using Artin--Schreier and Kummer.
\item Use the arithmetic splitting supplied by the section to
construct the geometric universal cover over \(F\). Descend the
generic abelian group law by uniqueness of finite etale lifts and
fpqc descent over the imperfect \(K\).
\item Preserve the ample Hodge bundle by the prime-to-\(p\)
isogeny, rebuild a regular model, and use proper regular birational
invariance of \(\pi_1\).
\item Cut to a surface over \(F\), checking smoothness and geometric
connectedness of each generic cut separately.
\item Use the generic \(H^1(\mathcal O)\) injection and Picard
restriction to obtain the required Jacobian isogeny factor.
\end{enumerate}

\begin{proof}
"""
before_main=r"""
\end{proof}

\section{Proof of the original-field equivalence}
\label{sec:ch04-surface-proof-of-equivalence}

\proofidea
Yuan's ample-Hodge decomposition isolates the essential part of the
Jacobian of a surface pencil. The preceding lemmas place that factor
inside the Jacobian of a surface to which the restricted hypothesis
applies, while the numerical Tate--BSD comparison transfers the
conclusion back to the original surface.
\begin{enumerate}
\item Apply numerical amplification over \(k\), then the
conjugate-product transfer, to obtain the Tate assertion on
\(\mathcal D(F)\) for every finite \(F/k\).
\item Choose a classical Lefschetz pencil after a finite extension
and verify ordinary nodes, including in characteristic two, so
that its generic Jacobian is semistable.
\item Use Yuan's decomposition into an ample-Hodge factor and a
constant factor, and realize the former inside the generic
Jacobian of a surface in \(\mathcal D(F)\).
\item Pass from actual fixed-class Tate to numerical BSD, then to
the isogeny factor and back to the initial generic Jacobian.
\item Apply the numerical comparison to the initial pencil,
push through the blowup, and take a divisor norm from \(F\) to \(k\).
\end{enumerate}

\begin{proof}[Proof of Theorem~\ref{thm:ch04-surface-original-field-tate-reduction}]
The first statement immediately implies the second. Assume the
second statement.
Lemma~\ref{lem:ch04-surface-numerical-amplification}, applied over \(k\),
gives \(T_\ell(X/k)\) for every \(X\in\mathcal D(k)\).
Lemma~\ref{lem:ch04-surface-finite-extension-transfer} consequently
gives \(T_\ell(X/F)\) for every finite \(F/k\) and every
\(X\in\mathcal D(F)\).

"""
text=head+amp+after_amp+transfer+after_transfer+model+before_main+main+r"\end{proof}"+"\n"
text=text.replace(r"\cite[",r"\citep[")
for before,after in {
 "eq:ch04surf-K2":"eq:ch04-surface-canonical-square",
 "eq:ch04surf-c2":"eq:ch04-surface-second-chern-number",
 "eq:ch04surf-slope":"eq:ch04-surface-slope-difference",
 "eq:ch04surf-pg":"eq:ch04-surface-geometric-genus",
}.items():
    text=text.replace(before,after)

# Structural checks enforce the requested production gates without compiling.
labels=re.findall(r"\\label\{([^}]+)\}",text)
if len(labels)!=len(set(labels)):
    raise ValueError("Duplicate label")
formal=re.findall(r"\\begin\{(theorem|lemma|proposition|corollary|remark)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}",text)
if len(formal)!=4 or sum(kind=="theorem" for kind,_ in formal)!=1 or sum(kind=="lemma" for kind,_ in formal)!=3:
    raise ValueError("Expected one labeled theorem and three labeled lemmas")
for kind,label in formal:
    prefix={"theorem":"thm","lemma":"lem","proposition":"prop","corollary":"cor","remark":"rem"}[kind]
    if not label.startswith(prefix+":ch04-surface-"):
        raise ValueError("Unstable result-label prefix")
outlines=re.findall(r"\\proofidea(.*?)\\begin\{proof\}",text,re.S)
counts=[len(re.findall(r"\\item\b",block)) for block in outlines]
if len(outlines)!=4 or any(n<3 or n>7 for n in counts):
    raise ValueError("Every long proof must have a 3--7-step mechanism outline")
if len(re.findall(r"\\begin\{proof\}",text))!=4 or text.count(r"\end{proof}")!=4:
    raise ValueError("Unbalanced proof environments")
if r"\paragraph{Theorem.}" in text or re.search(r"\\cite(?:\[|\{)",text):
    raise ValueError("Old theorem or citation syntax remains")
if not text.startswith("% Integrated-format") or r"\chapter{" not in text:
    raise ValueError("Book chapter structure missing")
if "has already been covered by Step~2" in text or "Step~3 produces" in text:
    raise ValueError("Obsolete procedural cross-reference remains")
known_keys={
 "CH04surfPoonen2004","CH04surfTate1966","CH04surfUlmer2014","CH04surfYuan2021",
 "CH04surfEGAIII","CH04surfSGA1","CH04surfSGA2","CH04surfSGA6","CH04surfSGA7I","CH04surfSGA7II"
}
used=set()
for group in re.findall(r"\\cite[pt](?:\[[^\]]*\])?\{([^}]+)\}",text):
    used.update(k.strip() for k in group.split(","))
if not used.issubset(known_keys):
    raise ValueError("Unknown citation key")
if DEST.exists():
    raise FileExistsError("Prior candidate preserved; refusing to overwrite "+str(DEST))
DEST.parent.mkdir(parents=True,exist_ok=True)
with DEST.open("x",encoding="utf-8",newline="\n") as stream:
    stream.write(text)
digest=hashlib.sha256(DEST.read_bytes()).hexdigest()
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
receipt={
 "utc":utc,
 "candidate":str(DEST),
 "bytes":DEST.stat().st_size,
 "sha256":digest,
 "source":str(source),
 "source_sha256":expected,
 "complete_mathematical_proof_v2_sha256":"decf37a0a91d986f34e9f08dd956a1e936290565998f84afe60dadb79f179dda",
 "post_checkpoint_authorization":"Root authorized this candidate after the complete immutable snapshot at 2026-12-06 02:19:21.901581 UTC.",
 "changes":["Book chapter structure","One theorem and three lemmas in existing environments","Stable descriptive labels","Mechanism and 3--7-step outline for each long proof","Natbib citep syntax and exact primary locators","Explicit Yuan credit and precise method description","Clarified conditional Tate descent in amplification and generic connectedness of the cover"],
 "formal_results":[{"environment":kind,"label":label} for kind,label in formal],
 "outline_step_counts":counts,
 "all_labels":labels,
 "citation_keys":sorted(used),
 "structural_checks":"PASS",
 "preparation_note":"The first preparation program stopped before writing the candidate because an overly broad check also matched the legitimate Yuan Step 2 citation. The narrowly scoped check was corrected in the preserved v2 program.",
 "compiled":False,
 "compile_policy":"No compilation attempted, as root instructed.",
 "prior_candidates_preserved":True,
 "active_wrapper_edited":False,
 "active_bibliography_edited":False,
 "masters_edited":False,
 "source_isolation":{
   "inherited_alternative_proof_read":False,
   "new_non_worker_project_text_reads":[
     {"path":str(ROOT/"PREAMBLE.tex"),"line":1,"text":r"\documentclass[11pt,openany]{book}","scope":"Authorized style declaration only"},
     {"path":str(ROOT/"PREAMBLE.tex"),"line":58,"text":r"\newcommand{\proofidea}{\par\smallskip\noindent\textit{Proof mechanism.}\ }","scope":"Authorized style declaration only"},
     {"path":str(ROOT/"records"/"history"/"ch03_before_pending_surface_placement"/"PREAMBLE.tex"),"line":57,"text":r"\newcommand{\proofidea}{\par\smallskip\noindent\textit{Proof mechanism.}\ }","scope":"The same narrowly scoped declaration search also returned this historical style declaration; no surrounding text read"}
   ],
   "unchanged_independent_source_and_exposure_records":True
 }
}
REC.mkdir(parents=True,exist_ok=True)
record=REC/"ch04_surface_primaryonly_integrated_candidate_receipt_v1.json"
payload=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
if record.exists():
    raise FileExistsError("Refusing to overwrite receipt")
record.write_bytes(payload)
print(payload.decode(),end="")
