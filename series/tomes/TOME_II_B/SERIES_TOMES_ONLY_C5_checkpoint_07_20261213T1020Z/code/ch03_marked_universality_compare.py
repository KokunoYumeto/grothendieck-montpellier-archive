#!/usr/bin/env python3
"""Compare the frozen later local reconstruction without admitting the global theorem."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json

R=Path(__file__).resolve().parents[1]
CH=R/'chapters/03_surface_zero_cycles.tex'
H=R/'records/HISTORY_CH03_BEFORE_MARKED_UNIVERSALITY_SCOPE.tex'
O=R/'records/CH03_MARKED_UNIVERSALITY_ROOT_COMPARISON.json'
assert not H.exists() and not O.exists()
def sha(b):return hashlib.sha256(b).hexdigest()
before=CH.read_bytes()
assert sha(before)=='562ece8e6cee46142d55b0ec6c6e26b93902ced3a9d0f9a699834de19d313bde'
s=before.decode()
changes=[]
def replace(old,new,why):
    global s
    assert s.count(old)==1,(why,s.count(old))
    s=s.replace(old,new)
    changes.append({'why':why,'before':old,'after':new})
replace(r'''A finite polynomial in Chern characters of universal point ideals
and their derived duals, line and tangent classes, and equality
diagonals on''',r'''A finite polynomial in Chern characters of universal point ideals
and their derived duals, the named line classes
\(K,L_1,L_2,T,H\), surface tangent classes, and equality
diagonals on''','Make the named-line and surface-tangent scope explicit; the actual fiber expression already has this scope.')
replace(r'''has, after pushforward retaining two specified surface factors,
a universal expression as a finite rational sum of pushes of''',r'''has, after pushforward along the structural factor projections
retaining two specified surface factors, a universal expression
as a finite rational sum of pushes of''','Exclude arbitrary output-changing proper maps; only factor projections occur in the argument.')
replace(r'''degree-\(k\) Chern character by \((-1)^k\), introducing no new
type of class.''',r'''degree-\(k\) Chern character by \((-1)^k\), introducing no new
type of class. Equivalently, the graph dual is
\[
 R\mathcal Hom(j_*\mathcal L,\mathcal O)
 \simeq j_*(\mathcal L^{-1}\otimes\rho^*\omega_X^{-1})[-2].
\]
The even shift introduces no K-theory sign; the canonical inverse
accounts for the determinant of the graph normal bundle.''',"Retain the independent reconstruction's explicit derived-dual convention alongside the Chern-character parity method.")
replace(r'''After the finite degree truncation, every factor in the
integrand has the required form, or is a surface push of such a
form.''',r'''Truncate only after retaining every source degree that can reach
ordinary codimension two under the subsequent pushforwards.
Every factor then has the required form, or is a surface push of
such a form. Euler factors use the total derived K-class: their
constant weight powers depend on Euler characteristics, not on
the ranks of separate cohomology sheaves.''','Make source-degree truncation and total-derived-rank dependence explicit.')
replace(r'''so the selected \(c_*\) is zero. Effectivity was not used in this
formal recursion; it enters only in realizing a term geometrically.''',r'''so the selected \(c_*\) is zero at these empty lengths. Here a
connection includes every path through the additional surface slots.
For example,
\(p_{12*}(\Delta_{13}\Delta_{23})=\Delta_{12}\), although no direct
edge joins the outputs. Empty-length vanishing makes no assertion
at positive lengths. Effectivity was not used in the formal
recursion; it enters only in realizing a term geometrically.''','State the exact empty-length boundary and an indirect-path control, with no positive-length vanishing claim.')
attempt=R/'records/derivations/ch03_blind_surface_local_universality_first_attempt.md'
exposure=R/'records/derivations/ch03_blind_surface_local_universality_exposure_receipt_2026-12-05.json'
assert sha(attempt.read_bytes())=='81212f1b9b6c92305308e6758f2b5c1458fd2f7f4bf01755a29cf18d294821d4'
assert sha(exposure.read_bytes())=='ec4bb694f79821a1fafe72da0a00be66095c257be492b14183d39b03e4c8c247'
controls=R/'records/CH03_MARKED_GRAPH_ROOT_CONTROLS.json'
assert json.loads(controls.read_text())['all_passed']
H.write_bytes(before)
CH.write_text(s)
record={
 'at_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root; TOME_II_B',
 'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','human_check':False,
 'before_sha256':sha(before),'after_sha256':sha(CH.read_bytes()),
 'independent_local_attempt_sha256':sha(attempt.read_bytes()),'exposure_receipt_sha256':sha(exposure.read_bytes()),
 'root_read':'All 865 lines, in bounded ranges 1--250,251--530,531--865; no truncated display treated as a full reading.',
 'comparison':'The separately derived relative nested-Hilbert induction, graph excess and formal output-connectivity selection agree with the candidate proof at its actual surface recipe. The output-changing-map, arbitrary-bundle, individual-cohomology and premature-truncation controls delimit generalizations; they do not refute the actual fiber expression.',
 'primary_inputs':[{'key':'CH03-BlochEGL1999','locator':'Section 1 equations (3)--(6), pp.4--5; Lemma1.1 p.5; Proposition2.2 pp.6--7','scope':'The first two give nested geometry and the exact ideal sequence. Tangent K-classes support the optional stronger local statement; the printed sufficient statement requires only surface tangent classes.'},{'key':'CH03-BlochFogarty1968','locator':'Theorem2.4 p.517; Lemma2.5 pp.517--518','scope':'Point-Hilbert smoothness, separately verified by the bounded primary audit.'},{'key':'BCE-BorelSerre1958','locator':'Section7 p.113','scope':'GRR only for the smooth products and regular residual graphs used here.'}],
 'controls':{'path':str(controls.relative_to(R)),'sha256':sha(controls.read_bytes()),'graph_equalities':760,'positive':6,'negative_detected':7},
 'changes':changes,
 'main_theorem_status':'The unsuccessful strict statement-only A/B first attempts remain unsuccessful. This later auxiliary reconstruction closes the local two-output universality gate; it is not a main-theorem reproof or chapter admission.',
 'next_separate_task':'Actual determinant/fixed obstruction maps and arbitrary-base rank-one factorization, again from auxiliary statements without a project-proof exposure.'
}
O.write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'at_utc':record['at_utc'],'after_sha256':record['after_sha256'],'receipt_sha256':sha(O.read_bytes())},indent=2))

