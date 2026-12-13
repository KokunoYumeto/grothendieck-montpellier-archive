#!/usr/bin/env python3
"""Bind actual bounded comparison readings and the consequences for the tome."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, zipfile

A=Path(__file__).resolve().parents[1]
W=A.parent.parent
R=A/'records/C5_root/f61'
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
target=R/'ROOT_SOURCE_COMPARISON_II.json'
assert not target.exists()
archive=W/'upload/TOME_III_A(4).zip'
sources=[
 ('background/ag_inputs/F61/odd_restriction_20261204/degree7_candidate/08_ORDER_NINE_PROOF_AND_FULL_GT_APPLICATION.md','4643039fdf1ef9454b7f803d90a32cef3c079fbe13388f62791135c302c62852',[109,269]),
 ('background/ag_inputs/F61/order9_root_first_20261204/FIRST_APPLICATION.md','8e22c37a7171d4ac9ffc9a05894035aaa28982f514ec70389f462a706def0458',[1,19]),
 ('background/ag_inputs/F61/order9_root_first_20261204/ROOT_ACCEPTANCE.md','dff88816c52dcf4578ce36e394386571934b7afaf5a40f76ec1d36ee4d65f0d8',[1,23]),
 ('background/ag_inputs/F61/odd_restriction_20261204/degree7_candidate/10_REVIEW_ROOT_SIMPLIFIED_APPLICATION.md','5114b569b7ab9ec693036a4bf7b0fc4cdca59d20e7bfa2c7c66cec979450e614',[1,83])]
bound=[]
with zipfile.ZipFile(archive) as z:
 for member,h,lines in sources:
  b=z.read(member);assert hashlib.sha256(b).hexdigest()==h
  bound.append(dict(member=member,sha256=h,bytes=len(b),root_actual_read_lines=lines))
now=datetime.now(timezone.utc).isoformat()
obj=dict(identity=who,recorded_at_utc=now,
 first_review_before_inherited_II=str(R/'ROOT_FIRST_REVIEW_II.json'),
 first_review_sha256=sha(R/'ROOT_FIRST_REVIEW_II.json'),
 first_review_sealed_at_utc='2026-12-12T12:24:52.897854+00:00',
 source_archive=str(archive),source_archive_sha256=sha(archive),
 actual_root_comparison_reads=bound,
 reading_time_scope='These source bodies were actually displayed and read after the first-review seal in the preceding active context. This receipt is recorded now and does not invent an exact opening time or reading duration.',
 combined_source_scope='The first 108 lines of the combined source had already been read during comparison I. With this subsequent interval the root has read that complete 269-line source.',
 not_personally_read_by_root=['Complete 298-line initial producing proof','Complete 107-line integral variant'],
 source_mapper_record=str(A/'records/C5_workers/a_source_map/f61_inherited_comparison/COMPARISON.json'),
 source_mapper_record_sha256=sha(A/'records/C5_workers/a_source_map/f61_inherited_comparison/COMPARISON.json'),
 decisions=dict(fresh_four_arguments='Accepted at exact declared scopes.',
   historical_statement='Retained as the same specified vanishing claim; no false-theorem conclusion.',
   historical_conditional_mechanism='The factorization and conjugate-inversion argument is valid when its arithmetic calibration is supplied.',
   literal_normalization='The old literal averaged cocycle in the fixed current marking needs an explicit change of cocycle. It is not reused as already calibrated.',
   repair='The exact algebraic correction in CALIBRATION_REPAIR.tex was accepted by the source-aware nonwriter; it does not assert tangential arithmetic Kummer identification.'),
 repair=str(R/'CALIBRATION_REPAIR.tex'),repair_sha256=sha(R/'CALIBRATION_REPAIR.tex'),
 repair_review=str(A/'records/C5_workers/a_source_map/f61_calibration_review/NONWRITER_REVIEW.json'),
 repair_review_sha256=sha(A/'records/C5_workers/a_source_map/f61_calibration_review/NONWRITER_REVIEW.json'),
 actual_root_repair_review_read='Complete 78-line correction and complete nonwriter JSON read.',
 independent_reconstruction_credit=0,original_sources_modified=False,
 global_novelty_search_completed=False)
target.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
report=A/'REPORT.md'
append=r"""

## Arithmetic section: actual proof decisions and their limits

The initial inventory contains 10,427 source-processing states, not 10,427
distinct theorems. Its extraction does not establish mathematical status or
personal source reading. The working plan routes the recorded arithmetic
material first; the other chapters remain unopened for mathematical work.

The uniform order-nine congruence was reconstructed by the root and frozen
before its inherited target proof was opened. A separate worker froze a
connected reconstruction of that congruence and the full-group inflation
statement at 12:10:46.079894 UTC. That procedure counts once; it is not two
independent procedures because it addresses two labels. The root's earlier
full-group attempt was incomplete and remains recorded as such.

The root's detailed review of the complete fresh derivation was sealed at
12:24:52.897854 UTC, before opening inherited target II. The source mapper's
first review was independently sealed at 12:22:21.040026 UTC, also before
that reviewer's inherited-II access. Both reviews passed at the declared
classical interfaces. They are source-aware reviews, not fresh re-proofs.
The source-aware monograph proposal was integrated into the canonical
arithmetic chapter at 12:42:05.524588 UTC. Its final credit bindings,
numbering and typesetting are separate operations; this timestamp does
not declare the chapter complete or admitted.

The proof gives exactly the normalized class
\[
\lambda^*(\gamma_0\smile\gamma_7+\beta\gamma_7)=0
 \quad\text{in }H^2_{\mathrm{cts}}
       (\widehat{\mathrm{GT}},\mathbb F_3).
\]
The two finite characters satisfy
\(\gamma_0(4)=1\), \(\gamma_7(2)=1\), and
\(\gamma_0(-1)=\gamma_7(-1)=0\). The Bockstein uses trivial
coefficients. The explicit full-group cochain has coboundary equal to
the displayed cup-product-plus-Bockstein cocycle. No conclusion about
every odd class or about the relative abelian obstruction follows from
this statement alone.

The original standard-library control, the root replay and the source
mapper replay each passed 506,424 assertions with ten expected rejected
negative controls. These are three executions with their actual operators
and timestamps; assertion counts are not counts of independent proofs.
The new normalization bridge passed 105 assertions with three rejected
negative controls. The root's additional source-aware implementation
checked all six integer certificates by 42-edge chain matrices, a
separately computed 14-edge period character and exact SymPy matrix
arithmetic: 187 assertions, six rejected changes of the finite-character
constant, completed at 12:43:32.944195 UTC. It imports the root's own
earlier chain implementation and no worker implementation. It supplies
another implementation check, without a new blind-reconstruction credit.

Universality comes from the displayed integer row identities and their
continuous extension to profinite coordinates. The finite sign models
do not enumerate the profinite group. The stronger-modulus negative
witness is only a solution of necessary linearized conditions and is
not asserted to lift to an exact profinite group solution. The root's
initial attempted negative control had winding zero and failed its
purpose; the retained replacement has winding \(-3\), satisfies the
weakened hypotheses, and fails the three-cycle identity.

## Correction of a received AI normalization

The received combined proof, Sections 1--2 and 6--7, contains the two
target statements and their historical acceptance. The source-aware
comparison preserves those records and distinguishes the valid
conditional deduction from its literal normalization in the present
marking. The current proof establishes the same vanishing by a direct
affine congruence; it needs no arithmetic tangential calibration.

For the literal earlier divided cocycle
\[
\rho_A(g)=\frac{v(g)-A(\lambda_3(g)-1)}3,
\qquad A\in\mathbb Z_3,
\]
its conjugate average satisfies
\[
B_A\bmod3=2\gamma_7\circ\lambda+(1-A)\gamma_0\circ\lambda.
\]
Thus the unmodified average does not have the announced reduction in
this marking. With the sign-normalized multiplier \(\kappa\), the
continuous crossed cocycle
\[
L=\frac{\kappa-1}{3},\qquad
B_{\mathrm{corr}}=2B_A-2(1-A)L
\]
is exactly the \(3\)-adic projection of the current symmetrized lift.
In particular \(B_{\mathrm{corr}}\bmod3=\gamma_7\circ\lambda\).
The full algebraic proof is in CALIBRATION_REPAIR.tex; the nonwriter
read all 78 lines and accepted it at 12:30:12.187258 UTC. This changes
the cocycle explicitly and does not supply an identification with a
particular arithmetic ninth-root or tangential Kummer cocycle.
Historical acceptances and source bytes have not been overwritten.

## Human-source errata

### About these errata

Our models read the sources they use line by line, and in doing so they often notice mathematical slips. We collect them here for the authors of these works, and for anyone working on these subjects, to look at if they wish; each says how far it has been checked.

Lochak and Schneps, *The Grothendieck--Teichmüller group and automorphisms
of braid groups* (1994), Section 3, author-PDF page 15, contains a
parenthetical description of the profinite braid-group abelianization
as free profinite abelian on two generators. The Artin relation gives
\(2a+b=a+2b\), hence \(a=b\); the abelianization is
\(\widehat{\mathbb Z}\). The central full twist maps to six, and
multiplication by six on \(\widehat{\mathbb Z}\) is injective. This
corrected argument preserves the central-power conclusion used in the
peripheral-conjugacy formula.

The root actually viewed author-PDF pages 13 and 15 and read the complete
extracted text of pages 12, 14 and 16. The source mapper and the section
writer have their own bounded reading records. This is a local check
of that parenthesis and its use; no complete-paper referee report or
comparison with the publisher's typeset PDF is claimed. The exact
author PDF is https://webusers.imj-prg.fr/~leila.schneps/Fls.pdf ,
SHA-256
5f9ff0383520fee5d7f9b89ad45292d89158f144c07e6ee4b6f174ef122a2ba3.

## First compilation attempt

The first attempt of each edition exited before creating a PDF because
the Lua font loader could not open its Unicode-script data file. Both
failed attempts and their complete standard output remain in the build
records. The input-path option imposed by the new driver was corrected
for the inspected runtime; shell escape remains disabled, output paths
remain restricted, and source, runtime and dependency hashes remain
checked. The earlier bibliography locator was also corrected from
Sections 2--4 to Sections 1--2 and 6--7 after checking the source headings.
No mathematical assertion changed. Subsequent build and actual page
review results must be recorded separately.

## Outstanding volume gates

The arithmetic chapter, the global inventory/provenance census, the
whole-tome referee report, two complete final readings, and final
two-edition typesetting are incomplete. A strict definitions-and-statements
packet for \(B=0\) was released to the next worker at
12:38:54.786330 UTC, with the coefficient-two kernel identified as a
proper subproblem. No progress is credited merely for that release.
No human or proof-assistant certification is claimed.
"""
with report.open('a') as f:f.write(append)
print(json.dumps({'comparison_receipt':str(target),'sha256':sha(target),
                  'report_sha256':sha(report),'recorded_at_utc':now}))
