#!/usr/bin/env python3
"""Admit three precisely checked aliases; preserve all source and first records."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, shutil

B = Path(__file__).resolve().parents[1]
S = B / 'records/C3_FINMON_RECONCILIATION_03'
G = B / 'records/C3_FINMON_GLOBAL_SECOND_CHECK'
R = B / 'records/C3_FINMON03_PHASE2_ADMISSION'
A = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
N = datetime.now(timezone.utc).isoformat()
ids = ['B-01131', 'B-01161', 'B-01162']

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read(p):
    with p.open(newline='') as f:
        z = csv.DictReader(f, delimiter='\t')
        return z.fieldnames, list(z)

def write(p, fields, rows):
    shutil.copy2(p, R / (p.name + '.before'))
    with p.open('w', newline='') as f:
        z = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        z.writeheader()
        z.writerows(rows)

assert not R.exists()
assert sha(S/'FINAL_MANIFEST.sha256') == '87ed2391985089c054098d7aed9bfb72af6e9c51995c968c4f8dd351e88dff3e'
for line in (S/'FINAL_MANIFEST.sha256').read_text().splitlines():
    h, name = line.split(None, 1)
    assert sha(S/name.strip().lstrip('*')) == h
expected_second = {
    'SECOND_CHECK.tex': '8fda8d304574210739fa2ad1c3cd0835ef88847bab902990a7071ccb9bb8295b',
    'READ_SCOPE.json': '7248026e3a79def4ca572576c6f671aa5553d2446e7a7f8be0c01386d64a9235',
    'VERDICTS.tsv': '182982d0b4ae2f718f42ba59f44cf55fe2a0a77b90d39bddef579a61fa24d387',
    'SEAL.json': 'f234b0c8cd38026c31e2fb6dc2f7b48fc9888810808f6d258fcd6a0700c8c9f9',
}
for name, h in expected_second.items():
    assert sha(G/name) == h
scope = json.loads((G/'READ_SCOPE.json').read_text())
for event in scope['read_events']:
    assert sha(B.parent.parent/event['path']) == event['sha256']

fields, rows = read(B/'INVENTORY.tsv')
_, candidates = read(S/'INVENTORY_CANDIDATE.tsv')
event_fields, events = read(B/'CHECK_EVENTS.tsv')
diff = []
presentation = []
for rid in ids:
    old = next(r for r in rows if r['row_id'] == rid)
    new = next(r.copy() for r in candidates if r['row_id'] == rid)
    assert old['status'] == '' and new['status'] == 'proved'
    for key in ('statement', 'reason'):
        if '\\\\' in new[key]:
            presentation.append(dict(row_id=rid, field=key, before=new[key]))
            new[key] = new[key].replace('\\\\', '\\')
    new['processing_state'] = 'Individually adjudicated at the exact source scope; existing printed proofs, no new numbered statement or TeX core change.'
    if rid == 'B-01131':
        new['place'] = 'Chapter4; complete type and colimit proofs at lem:all-type-order, lem:all-type-action, prop:cofinal-filtered, prop:diagram-actual and par:all-type-signed'
        new['checks'] += ' Root complete proof review: original F_types.tex1–220; printed paths.tex1–194 and1383–1443, cofinal.tex237–399, diagrams.tex241–284, strict_retractions.tex69–149; exact index and action-control receipt. The finite action rerun was performed by the source worker, not root. Completed '+N+'.'
        outcome = 'Full source and printed proof check: allocation contraction, exact numerical monotonicity and opposite variance, integral non-totality witness, sequential homotopy-colimit comparison, and the two distinct finite-presentation hypotheses. The bounded action rerun remains explicitly source-exposed and mod-two only. See records/C3_FINMON03_PHASE2_ADMISSION/ROOT_REVIEW.tex.'
    else:
        new['checks'] += ' Source-exposed second full proof check by /root/cover_statement_independent completed2026-12-12T10:31:41.478282Z; exact ranges and unchanged input hashes in C3_FINMON_GLOBAL_SECOND_CHECK. Root read that complete report and both exact candidates, source maps and relevant earlier cardinal bookkeeping; this is not a claim that root freshly re-read every cited full input. Admission review completed '+N+'.'
        if rid == 'B-01161':
            new['place'] = 'Chapter4; cor:relations-original with prop:relations-descend, prop:split-bounded-tests, thm:lg-kt and lem:lg-epi'
            outcome = 'Complete original and printed proofs checked by the named second worker: original filtered index, canonical descent, entire functor categories including noninvertible intertwiners, disconnected tests before components, acyclic cancellation and actual ind-inverse. Root reviewed the complete second-check argument and exact claim. No new blind FIRST or fresh primary-human-source review.'
        else:
            new['place'] = 'Chapter4; full all-subcomplex proof of thm:lg-kt and prop:lg-acyclic, with prescribed-cardinal bookkeeping in records/C3_FINMON_RECONCILIATION_03/SHORT_STEPS.tex'
            outcome = 'Complete original and printed construction checked by the named second worker: prescribed infinite cardinal retained, at-most-cardinal cells and group size, exactly-cardinal simple acyclic vertex groups, exact kernel normal closure and simultaneous annihilation in every smaller target. Root reviewed the complete second-check argument and exact claim. Not deduced from the weaker fixed-target headline alone; no regularity or strict group-size bound is assumed.'
        events.append(dict(statement_id=rid, date='2026-12-12T10:31:41.478282+00:00', who=A+'; /root/cover_statement_independent', type='source-exposed second proof check', outcome=outcome, original_statement_id=old['source_id']))
    events.append(dict(statement_id=rid, date=N, who=A+'; root', type='targeted proof check' if rid=='B-01131' else 'proof-check admission review', outcome=outcome, original_statement_id=old['source_id']))
    diff.append(dict(before=old, after=new))
    rows[rows.index(old)] = new

review = r'''\section*{Root admission review of three FINMON aliases}
This admission changes three original inventory decisions and no numbered theorem or TeX core file. The source-exposed reconciliation and its immutable historical proof-field checks remain unchanged. The source candidates used doubled backslashes in their LaTeX-valued statement and reason fields; the admitted fields use ordinary single-backslash LaTeX. The exact presentation-only transformation is recorded separately.

\subsection*{B-01131: types and colimits}
Root read the complete relevant original arguments in \texttt{F\_types.tex}, lines 1--220, and the printed proofs in \texttt{paths.tex}, 1--194 and 1383--1443; \texttt{cofinal.tex}, 237--399; \texttt{diagrams.tex}, 241--284; and \texttt{strict\_retractions.tex}, 69--149. The exact source index and candidate were checked. The finished root reads from before checkpoint07 are explicitly reused; no fictitious new reading time is assigned to them.

An allocation is a strictly increasing list of positions of the required signs. A transformation has the positive-coordinate and negative-coordinate inequalities in opposite directions. Coordinatewise minima stay allocations. Replacing coordinates in order supplies monotone endomorphisms and a finite signed zigzag from the identity to a constant; the empty allocation case is included. This proves categorical contractibility when the mapping category is nonempty. Both endpoint preservation and numerical monotonicity are necessary for the maps of types; the folding counterexample explains why one cannot drop the latter. The opposite category is the finite signed-order category, and concatenation and interval pushouts give the stated substitutions, including the empty word.

The two positive inclusions into the sign pattern $+-+$ cannot be coequalized by a sign-preserving monotone map: its intervening negative point prevents equality. This proves failure of filteredness with the correct opposite convention. For failure of total asphericity, the representable element category has an initial object. Its disjoint connected upper subsets of equal pairs and pairs separated by a negative sign produce an actual union of nerves when two copies are glued. Mayer--Vietoris gives integral $H_1\cong\mathbb Z$. The source-collage argument then gives the required failure of the total-asphericity criterion. This is a geometric integral argument, not an inference from the finite mod-two test.

For an actual sequential diagram, the filtered Grothendieck construction maps to the colimit by a weak equivalence: at each simplicial degree the relevant element-category fibres are filtered and contractible, and the realization comparison is natural. This assertion does not depend on a false filteredness assertion about all types. Finitely many object images suffice for increasing full subcategories; arbitrary filtered diagrams require finitely many arrow data, compositions, naturality equations and equality witnesses. Those give the separate finite-morphism hypothesis and the corresponding component comparison. The auxiliary diagram statement agrees with the complete printed proof.

The historical finite action control has $30$ objects, $499$ arrows and $94\,404$ composable triples; all triples satisfy associativity, and its first $\mathbb F_2$ Betti number is $1$. Root read the worker's exact rerun receipt and byte-identity claim against the historical output. The rerun is attributed to the exposed source worker; root did not rerun it in this admission. It is not a new independent algorithm or a universal finite-enumeration proof.

\subsection*{B-01161 and B-01162: global comparison and cardinal bound}
The source worker and the named second worker read the complete original and relevant printed proofs. Root read the entire sealed \texttt{SECOND\_CHECK.tex}, its full scope record, both exact candidates and reconciliation rows, and reused the prior complete cardinal-bookkeeping read. Root does not claim a fresh full reading of every ancestor or a fresh human-source review. The second worker's actual current-file range is \texttt{large\_groups.tex}, 1--134 and 310--566: line 566 is EOF. The stale requested endpoint 590 is not treated as an actual additional read.

For the prescribed infinite cardinal $\lambda$, a CW model with at most $\lambda$ cells admits the required simplicial model with at most $\lambda$ simplices by finite attaching approximations and countably many dimensional steps. The full all-subcomplex construction chooses simple acyclic groups $A_\sigma$ of size exactly $\lambda$. Its mapping-cylinder attachments and bar models use at most $\lambda$ cells. Monic graph-of-groups edge maps preserve asphericity and the all-subcomplex injection invariant. Finite words give $|G|\leq\lambda$.

Local coefficient systems from the target are constant over each simplex. Acyclicity, relative Mayer--Vietoris and the skeletal filtration prove the required isomorphisms for all such systems. Killing the normal closure $N$ of the $A_\sigma$ imposes precisely the triangle relations; higher simplex boundaries add no further relations after lower face groups have been killed. Thus $N$ is exactly the kernel of the specified map to $\pi_1W$. Every homomorphism to a group of size less than $\lambda$ kills every $A_\sigma$ by simplicity and cardinality, hence kills $N$. The same construction handles all such targets, including singular $\lambda$. There is no strict $|G|<\lambda$ bound and no need for regularity. Nonempty connectedness is retained explicitly. The fixed-target-bound headline alone would not prove this prescribed-cardinal statement; the complete construction and bookkeeping do.

For the global comparison, canonical localization descent identifies the presheaf with the colimit of actual homotopy classes. Acyclic resolutions with no small quotients force actions on every bounded stage to factor through the fundamental group. Surjectivity of that quotient also identifies all intertwining arrows, not only objects. Coproducts for disconnected tests are handled before components, with no interchange of an infinite product and a filtered colimit. The acyclic-map codiagonal is a weak equivalence, so restriction of homotopy classes is injective; equality is witnessed at a stage of the filtered colimit. Combining this injectivity with the bijective composite gives the fundamental-groupoid-unit bijection. The ind-morphism formula then constructs the inverse to the specified termwise unit on the original index. The infinite alternating fence verifies why invariance only on finite tests is insufficient.

These are checks and admissions of inherited complete proofs, without a new priority, human-expert-review or proof-assistant claim. Existing human citations and earlier independent derivation histories keep their exact recorded scope.
'''
R.mkdir()
write(B/'INVENTORY.tsv', fields, rows)
write(B/'CHECK_EVENTS.tsv', event_fields, events)
(R/'ROOT_REVIEW.tex').write_text(review)
(R/'INVENTORY_DIFF.json').write_text(json.dumps(diff, indent=2)+'\n')
(R/'LATEX_PRESENTATION_NORMALIZATION.json').write_text(json.dumps(dict(rule='Replace doubled backslashes by single backslashes only in new statement/reason fields; immutable candidates retained.', fields=presentation), indent=2)+'\n')
orig = [r for r in rows if r['source']=='index']
opened = lambda r:any(s in r['status'].lower() for s in ('open','partial'))
counts = dict(determinate=sum(bool(r['status']) and not opened(r) for r in orig), open_or_partial=sum(opened(r) for r in orig), pending=sum(not r['status'] for r in orig))
assert counts == dict(determinate=2981, open_or_partial=28, pending=1614)
receipt = dict(at_utc=N, attribution=A, source_rows=ids, numbered_added=0, core_changed=False, counts=counts, source_manifest_sha256=sha(S/'FINAL_MANIFEST.sha256'), second_check_files=expected_second, inventory_sha256=sha(B/'INVENTORY.tsv'), root_review_sha256=sha(R/'ROOT_REVIEW.tex'), new_human_review=False, new_independent_first=False, scope='Exact auxiliary type/colimit, original-index global comparison and prescribed-cardinal resolution aliases; all source scope and exposure distinctions retained.')
(R/'ADMISSION.json').write_text(json.dumps(receipt, indent=2)+'\n')
for name in ['README.md','REPORT.md','TOME_PLAN.md','OPEN_DECISIONS.md','NEW_AND_KNOWN.md']:
    p=B/name
    if not p.exists():
        continue
    text=p.read_text();cut=text.find('\n## ',1);cut=len(text) if cut<0 else cut
    top,rest=text[:cut],text[cut:]
    top=top.replace('2978 determinate, 28 open or partial, and 1617 pending','2981 determinate, 28 open or partial, and 1614 pending')
    p.write_text(top+rest)
entry='\n## Three FINMON aliases reconciled — '+N+'\n\nB-01131, B-01161 and B-01162 are proved at their exact source scopes by existing complete proofs and the named fresh exposed checks. No new numbered theorem or core change. Current original counts: 2981 determinate, 28 open or partial, 1614 pending. Exact root review and second-worker scopes: records/C3_FINMON03_PHASE2_ADMISSION and records/C3_FINMON_GLOBAL_SECOND_CHECK.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
    with p.open('a') as f:
        f.write(entry)
(R/'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in sorted(R.iterdir()) if p.is_file()))
print(json.dumps(receipt, indent=2))
