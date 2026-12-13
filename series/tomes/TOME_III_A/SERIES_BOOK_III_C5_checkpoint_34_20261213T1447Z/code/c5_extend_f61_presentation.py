#!/usr/bin/env python3
"""Add the checked normalization identity and shared abstract to the draft."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, zipfile
A=Path(__file__).resolve().parents[1]
W=A.parent.parent
R=A/'records/C5_root/f61'
P=A/'records/C5_workers/a_fresh/f61/monograph_proposal'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
out=R/'NORMALIZATION_PRESENTATION_INTEGRATED.json'
assert not out.exists()
correction=r"""
\subsection{Changing the averaged coordinate}
\label{subsec:aq-average-normalization}

An earlier divided coordinate has the form
\cite[\S6]{C5AInitialDegreeSeven2026}
\[
 \rho_\eta(g)=
 \frac{v_3(g)-\eta(\lambda_3(g)-1)}3
 \quad(g\in H),\qquad \eta\in\mathbb Z_3,
\]
where the subscript \(3\) denotes the \(3\)-adic projection.
It is a continuous crossed homomorphism of weight \(\lambda_3\).
Average its two conjugates on \(H\), and extend with value zero on \(j\):
\[
 \mathcal B_\eta(g)=\frac{\rho_\eta(g)+\rho_\eta(jgj)}2
 \quad(g\in H),\qquad
 \mathcal B_\eta(hj^\epsilon)=\mathcal B_\eta(h).
\]
Division by two is integral in \(\mathbb Z_3\). The extension has
weight \(\kappa_3\), by the same semidirect-product calculation as
\eqref{eq:aq-full-crossed-law}. Set
\[
 L_\kappa(g)=\frac{\kappa_3(g)-1}3 .
\]
This is a continuous crossed homomorphism of weight \(\kappa_3\);
it vanishes on \(j\).

\begin{lemma}[Renormalizing the averaged coordinate]
\label{lem:aq-average-normalization}
For every \(\eta\in\mathbb Z_3\), the \(3\)-adic projection of the
full-group lift satisfies the exact identity
\begin{equation}\label{eq:aq-average-correction}
 \mathcal T_3=2\mathcal B_\eta-2(1-\eta)L_\kappa .
\end{equation}
In particular the right side is independent of \(\eta\), and its
reduction modulo three is \(\gamma_7\circ\lambda\).
\end{lemma}

\begin{proof}\proofanchor{lem:aq-average-normalization:proof}
On \(H\), both \(g\) and \(jgj\) have multiplier \(\lambda_3(g)\).
Substituting the definitions therefore gives
\[
\begin{aligned}
 2\mathcal B_\eta(g)-2(1-\eta)L_\kappa(g)
  &=\frac{v_3(g)+v_3(jgj)-2(\lambda_3(g)-1)}3\\
  &=\rho_3(g)+\rho_3(jgj)
   =\mathcal T_3(g).
\end{aligned}
\]
Both sides extend with value zero on \(j\) and weight \(\kappa_3\),
so the equality holds on \(G=H\rtimes\langle j\rangle\).
Its reduction is given by \eqref{eq:aq-full-reductions}.
\end{proof}

For comparison, the unmodified average has reduction
\[
 \mathcal B_\eta\bmod3
   =2\gamma_7\circ\lambda+(1-\eta)\gamma_0\circ\lambda .
\]
This follows from \eqref{eq:aq-average-correction}, since
\(L_\kappa\bmod3=\gamma_0\circ\lambda\).
The identity compares algebraic crossed homomorphisms in the fixed
marking. Identifying one of them with the Kummer cocycle of a specified
algebraic number additionally requires its tangential comparison.

"""
p=A/'chapters/01_arithmetic_quotient.tex'
before=sha(p);text=p.read_text()
anchor=r'\subsection{The finite integer certificates}\label{subsec:aq-certificates}'
assert text.count(anchor)==1
p.write_text(text.replace(anchor,correction+anchor))
shared=A/'TOME_SHARED.tex'
before_shared=sha(shared)
t=shared.read_text();assert t.count(r'\tableofcontents')==1
shared.write_text(t.replace(r'\tableofcontents','\\input{abstract.tex}\n\\tableofcontents'))
abstract=A/'abstract.tex';assert not abstract.exists()
abstract.write_text('\\chapter*{Abstract}\n\\phantomsection\\label{front:abstract}\n\\addcontentsline{toc}{chapter}{Abstract}\n'+(P/'ABSTRACT_INSERT_PROPOSAL.tex').read_text())
bib=A/'TOME_references.bib';before_bib=sha(bib)
with bib.open('a') as f:f.write(r"""
% Received AI source: complete bounded source-body comparison recorded.
@unpublished{C5AInitialDegreeSeven2026,
  author = {{GPT-6 Astra (OpenAI), ChatGPT Pro mode}},
  title = {A Punctured Degree-Seven Construction, with a Remaining Relative Character},
  year = {2026},
  month = dec,
  note = {4 December 2026, Sections 4--6. Unpublished mathematical record},
  annote = {Verified against the complete supplied 298-line source.
    The present use is its literal divided-coordinate definition;
    no arithmetic tangential calibration is adopted from it}
}
""")
source_members=[
 ('background/ag_inputs/F61/odd_restriction_20261204/degree7_candidate/02_FIRST_PRODUCING_PROOF.md','40c06651117b0270287262e364f35310d848a1b3c14cd689f3d329d1cc39e187',298),
 ('background/ag_inputs/F61/odd_restriction_20261204/degree7_candidate/04_EPSILON_STATUS_AND_INTEGRAL_VARIANT.md','2679a87f4d3003348445bf49e4bb95ec358f71971b2873d292c79cbd5e326e2e',107)]
with zipfile.ZipFile(W/'upload/TOME_III_A(4).zip') as z:
 for n,h,l in source_members:
  b=z.read(n);assert hashlib.sha256(b).hexdigest()==h and len(b.decode().splitlines())==l
now=datetime.now(timezone.utc).isoformat()
obj=dict(identity='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
 recorded_at_utc=now,source_before_sha256=before,source_after_sha256=sha(p),
 new_label='lem:aq-average-normalization',
 mathematical_source=str(R/'CALIBRATION_REPAIR.tex'),
 mathematical_source_sha256=sha(R/'CALIBRATION_REPAIR.tex'),
 earlier_nonwriter_review=str(A/'records/C5_workers/a_source_map/f61_calibration_review/NONWRITER_REVIEW.json'),
 exact_new_text=correction,
 shared_driver_before_sha256=before_shared,shared_driver_after_sha256=sha(shared),
 abstract_sha256=sha(abstract),bibliography_before_sha256=before_bib,bibliography_after_sha256=sha(bib),
 additional_actual_root_source_reading=[dict(member=n,sha256=h,lines=[1,l]) for n,h,l in source_members],
 reading_scope='Both complete sources actually displayed and read after the first comparison receipt. This confirmation is not an invented opening time. The prior receipt correctly described the earlier smaller scope.',
 old_four_proofs_unchanged=True,independent_reconstruction_credit=0,
 novelty_claimed=False,arithmetic_Kummer_identification_claimed=False,
 new_text_nonwriter_confirmation_pending=True,
 chapter_admission=False,build_required=True)
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'receipt':str(out),'sha256':sha(out),'source_sha256':sha(p),'at_utc':now}))
