"""Retain the frozen statement-first audit and independently rerun arithmetic."""
from pathlib import Path
from datetime import datetime, timezone
import csv
import hashlib
import json
import shutil

B = Path('/workspace/scratch/296bc080f52a')
R = B / 'work/TOME_V'
W = R / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
credit = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

proof = B / 'agent_work/abelian_lift_equivalence_reproof.md'
manifest = B / 'agent_work/abelian_lift_equivalence_reproof.freeze.json'
program = B / 'agent_work/abelian_lift_f5_character_control.py'
output = B / 'agent_work/abelian_lift_f5_character_control.json'
assert sha(proof) == '07c768a82ecbdd92a6edb04f9235823fd0da524aa906647ff1dd3db65d2af0ad'
assert sha(program) == '7567df067f0b92cf8d6866d6056886bc0b6d5c7f082ad70e65b042501d831494'
assert json.loads(manifest.read_text())['assessment_complete'] is True
worker = json.loads(output.read_text())
root = W / 'c8_abelian_lift_point_control.json'
assert sha(root) == worker['root_output_sha256']
assert worker['root_result_agreement'] is True
assert all(all(row['checks'].values()) for row in worker['comparison'])

copies = []
for src, name in [
    (proof, 'c8_abelian_lift_equivalence_reproof.md'),
    (manifest, 'c8_abelian_lift_equivalence_reproof.freeze.json'),
    (program, 'c8_abelian_lift_f5_character_control.original.py'),
    (output, 'c8_abelian_lift_f5_character_control.json'),
]:
    dst = W / name
    if dst.exists():
        # The exact live proof bytes were retained at CP05 before the freeze.
        assert src == proof and dst.read_bytes() == src.read_bytes(), dst
    else:
        shutil.copyfile(src, dst)
    copies.append(dict(source=str(src.relative_to(B)), retained=str(dst.relative_to(R)),
                       bytes=dst.stat().st_size, sha256=sha(dst)))

note = W / 'c8_abelian_lift_root_comparison.md'
assert not note.exists()
note.write_text(r'''# Complete abelian-lift audit: root reading and comparison

Credit: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8.

## Frozen derivation

We read all 785 lines of the frozen 37,530-byte worker assessment and its
freeze manifest. Its SHA256 is
`07c768a82ecbdd92a6edb04f9235823fd0da524aa906647ff1dd3db65d2af0ad`;
the recorded freeze is 2026-12-14T21:19:31Z. The freeze occurred before
the worker read the target proof or Appendix B, canonical project proofs,
or another worker's derivation. The worker had read the listed human
primary sources. Its automatic third-party search exposures are separately
recorded in the frozen assessment. We preserve that exact scope.

We checked the finite-level inverse through the crystalline filtration and
Serre--Tate deformation equivalences, the compatible formal inverse, and
the full faithfulness of the algebraic functor through the completion
bijection for Hom. We checked the Poincare-dual identification, inverse,
annihilator transport and double-annihilator return; the polarization
criterion and its rational alternating-form formulation; the construction
of the compatible ample line bundles from the lifted polarization; and
the resulting projective algebraization with its object and arrow
inverses. We also checked dimensions zero and one and the explicit nested
residue-ball construction for every fixed special fiber in dimension at
least two. No completed source disposition is registered by this reading
record alone: the whole publication and source comparison still receive
their own recorded reading before integration.

## Actual root primary-source reading

In addition to the exact primary scopes already recorded for the one-place
Frobenius proposition, we have now actually viewed Lan's revised thesis,
printed pages 26, 27, 58 and 71. These include the dual/Poincare definitions,
the identity for the line bundle pulled back by \((\mathrm{id},\lambda)\),
the equivalence between polarization and ampleness of that line bundle,
the formal polarized algebraization proof, and the statement about
projectivity over a noetherian normal base. The last statement cites
Raynaud XI.1.13; we have not directly inspected that cited volume.

We also actually viewed EGA III.1 printed page 158, completing the proof
of Theorem 5.4.5 begun on the already viewed page 157, and Messing printed
pages 171, 172 and 173. The latter give the formal equivalence and the
polarization step used in the algebraization of the canonical lift.
The source PDFs remain identified by their stored SHA256 values.

The attempted combined display of Lan pages 26 and 27 immediately before
the context handoff was truncated and supplied no reading credit. We then
opened and read those pages individually. Every page listed above was
actually displayed and read; no whole-book inspection is claimed.

The target Panny--Robert--Sferlazza printed pages 12, 13, 35, 36 and 37
were actually viewed by the root before the worker freeze. Consequently
the root's explicit two-curve construction is source-exposed. It supplies
no additional independent statement-first freeze. The worker received
that construction only after its own assessment had been frozen.

## Independently rerun finite arithmetic

We read the complete 183-line independent program and all 197 lines of its
output. The worker ran it at 2026-12-14T21:24:47.301890+00:00. It obtains
the fiber cardinalities from Euler quadratic characters, computes the
discriminants from \(c_4,c_6\), and calculates Frobenius root ratios in
explicit quadratic fields using exact rational coordinates. These methods
are independent of the root's pair enumeration and direct discriminant
formula. Every compared coefficient, fiber cardinality, total, trace,
discriminant, characteristic polynomial and ratio trace agrees.

The point counts are \(8,9\), the Weierstrass discriminants are
\(64,-496\), the Frobenius discriminants are \(-16,-11\), and the
root-ratio traces are \(-6/5,-1/5\). The programs establish these finite
equalities. The geometric Hom vanishing, the exact duality maps, and the
crystalline obstruction \(5/d_2\ne0\) are established by the written
proofs and are not outputs of either finite program.

The root's original JSON records `independently_reexecuted: false` as of
its own earlier execution. We preserve that historical output unchanged;
this later record and the worker output record the completed rerun.
The retained `.original.py` is the exact executed worker source and keeps
its original `agent_work`-relative paths. Its path provenance is explicit;
we have not silently changed the executed program bytes.
'''.replace('Serre--Tate', 'Serre–Tate').replace('Panny--Robert--Sferlazza', 'Panny–Robert–Sferlazza'))

events_path = R / 'CHECK_EVENTS.tsv'
with events_path.open(newline='') as f:
    reader = csv.DictReader(f, delimiter='\t')
    fields, events = reader.fieldnames, list(reader)
new_events = [
    dict(statement_id='abelian-lift-equivalence-audit', date=now,
         who=credit + '; /root', type='targeted proof check',
         outcome='Entire 785-line frozen statement-first assessment and manifest read and checked; exact finite/formal inverses, fully faithful algebraic functor, polarizable essential image, and all-dimension nonimage construction checked. New actual native primary scopes: Lan 26,27,58,71; EGAIII.1 158; Messing171–173. Root is source-exposed. Publication and source-finding registration remain pending their complete review. Scope: records/work_in_progress/c8_abelian_lift_root_comparison.md.'),
    dict(statement_id='abelian-lift-explicit-f5-arithmetic', date=now,
         who=credit + '; /root/abelian_lift_equivalence; /root',
         type='independent computation',
         outcome='Worker independently executed quadratic-character, c4/c6 and exact quadratic-field computations at 2026-12-14T21:24:47.301890+00:00; all finite data agree with root pair enumeration. Root read all 183 program lines and 197 output lines. Executed program SHA256 7567df067f0b92cf8d6866d6056886bc0b6d5c7f082ad70e65b042501d831494. Finite arithmetic only; geometric argument checked in written proofs. Both historical outputs preserved unchanged.'),
]
assert not any(e.get('statement_id') == 'abelian-lift-explicit-f5-arithmetic' for e in events)
for e in new_events:
    events.append(e)
    e['record_at'] = f'CHECK_EVENTS.tsv:{len(events)+1}'
with events_path.open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fields, delimiter='\t', extrasaction='ignore')
    writer.writeheader()
    writer.writerows(events)

record = dict(utc=now, credit=credit, copies=copies, events=new_events,
              proof_read_complete=True, finite_arithmetic_independently_rerun=True,
              publication_integrated=False, source_finding_registered=False)
(W / 'c8_abelian_lift_audit_retention.json').write_text(json.dumps(record, indent=2) + '\n')
state_path = W / 'c8_current_state.json'
state = json.loads(state_path.read_text())
state['utc'] = now
state['counts']['CHECK_EVENTS'] = len(events)
state['last_checkpoint'] = state['checkpoint_saved']
state['last_checkpoint_saved_utc'] = state['checkpoint_saved_utc']
state['active_work'][1] = 'Complete frozen abelian-lift audit and independently rerun explicit F5 arithmetic; full publication/source comparison in preparation'
state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n')
plan = R / 'TOME_PLAN.md'
text = plan.read_text()
old = 'The full cited abelian-lift equivalence is undergoing its own statement-first audit, with a separate explicit root two-curve construction and an independently pending arithmetic check. The arbitrary-projector weighted-density assertion is being reconstructed separately. Neither unfinished source assessment is assigned a verdict by this checkpoint.'
new = 'The full cited abelian-lift equivalence now has a complete frozen statement-first assessment with exact finite/formal inverses and an exact polarizable algebraic image. The root has read that assessment in full; a separate explicit two-curve construction has received an independent arithmetic rerun. Its publication and full source comparison are being prepared. The arbitrary-projector weighted-density assertion is being reconstructed separately. Their complete source dispositions are registered only with the corresponding checked publication texts.'
assert old in text
plan.write_text(text.replace(old, new, 1))
print(json.dumps(record, indent=2))
