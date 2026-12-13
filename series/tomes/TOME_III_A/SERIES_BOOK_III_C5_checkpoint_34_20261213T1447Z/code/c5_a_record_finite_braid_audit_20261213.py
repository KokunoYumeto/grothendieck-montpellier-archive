"""Record one actual bounded root proof check; preserve every mathematical status."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, os, tempfile

A = Path(__file__).resolve().parents[1]
D = A / 'records/C5_root/finite_braid_dependency_review_20261213'
P = A / 'records/C5_workers/cubic_beta_finite_audit_native_ab_20261213'
sha = lambda data: hashlib.sha256(data).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
csv.field_size_limit(10**9)
assert not D.exists()
proof = P / 'FINITE_MOD8_SOURCE_AUDIT.tex'
freeze = P / 'FINITE_AUDIT_FREEZE.json'
assert sha(proof.read_bytes()) == 'd2d25682dae880e16c955553bc3315916ed17c71a27ce8c28fcc954b8c266b1f'
assert sha(freeze.read_bytes()) == 'f1fd249fa40ed396a111d1e4b7f9f7d1e5a7dfb13caf037ea6feecbc95d1902f'
assert len(proof.read_text().splitlines()) == 339
source = Path('/workspace/library-files/SERIES_BOOK_III_C5_auxiliary/global_companion_equality_source_context_20261213/relative_gate_reductions.tex')
assert sha(source.read_bytes()) == 'e724fd5bc8483e8525b4cf2df3536dc608de1f8a832edef5e176a05d2adbc57a'

reviewed_at = now()
review = {
    'reviewed_at_utc': reviewed_at,
    'actor': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
    'type': 'source-aware targeted proof check, bounded dependency',
    'proof_sha256': sha(proof.read_bytes()),
    'proof_actual_complete_read': 'All339 lines, in complete bounded outputs1–180 and181–339; complete freeze receipt also read.',
    'previous_source_exposure': 'Root previously read relative_gate_reductions.tex1–177 and companion_kummer_equality.tex1–290 after its own earlier125-line freeze. This check is source-aware and supplies no new independent procedure.',
    'verified_steps': [
        r'The quotient imposing \(c=a\) has the stated three-strand presentation, since \((aba)^4=(ab)^6\). Thus \(\Pi\) is the closed normal closure of \(t=ca^{-1}\).',
        r'Abelianizing the braid relations gives \(Ae=e\), \(Be=e-f\), \(Af=e+f\), \(Bf=f\). Their span is closed, stable under the generators and their inverses, and contains all conjugates of \(t\), so it is the entire abelianization.',
        r'The displayed affine representation satisfies all braid relations and the central relation: the only translation identity is \(Le_1=e_1+ULe_1\), and \(I+S+S^2+S^3=0\). It sends \(t,w\) to the two standard translations. The resulting left inverse proves that there are no additional linear relations, including profinite torsion relations.',
        r'Direct multiplication gives \([U^2,L^2]=5I\) modulo \(8\), a central element of order two. Every continuous commutator word therefore evaluates to a scalar on these inputs. The two other inputs have commuting linear parts \(-U^{-2},U^2\) and commute with \(a\). Their commutator-word value is a translation fixed by \(U\), so it commutes with \(c\). All three substituted generator images are unchanged.',
        r'Forgetting sends the two inputs of \(P_f\) to the commuting pair \((uv)^3u^{-2},u^2\). This proves the claimed compatibility and homology preservation whenever the actual actions have the stated generator formulas; the note does not assert an action for an arbitrary formal pair.',
        r'An actual upper-unipotent intertwiner that commutes with \(L\) modulo \(8\) has zero upper-right entry there. The existence and exact intertwining property of that frame are explicitly retained construction interfaces, not conclusions of this calculation.',
        r'The continuous crossed derivative kills the second commutator subgroup and has \(d([x,y])=1-\omega\). Hence its scalar \(1-(\omega-1)d(f)\) equals the specified coefficient-two beta specialization. This does not identify the beta scalar with the corrected cubic frame.'
    ],
    'boundary': r'The finite marked hexagonal intertwining, its rotation normalization and sign/Kummer comparison remain unresolved. Neither the full integral comparison nor the global companion identity is accepted. No actual joint finite-image vanishing has been proved.',
    'verdict': 'PASS for the stated finite affine/homology dependency calculation only',
    'new_independence': 0,
    'native_status_change': False,
}

old = (A / 'INVENTORY.tsv').read_bytes()
physical = io.StringIO(old.decode(), newline='').readlines()
reader = csv.reader(io.StringIO(old.decode(), newline=''), delimiter='\t')
fields = next(reader); previous = reader.line_num
header = ''.join(physical[:previous]).encode(); rows = []; records = []
for cells in reader:
    assert len(cells) == 22
    rows.append(dict(zip(fields, cells)))
    records.append(''.join(physical[previous:reader.line_num]).encode())
    previous = reader.line_num
assert header + b''.join(records) == old and len(rows) == 10511
index = next(i for i, row in enumerate(rows) if row['row_id'] == 'A-9b97d354672a8ccf6b46')
before = rows[index].copy(); row = before.copy()
assert row['status'] == '' and row['source_id'] == 'E:GT_AFTER_H17:prop:lr-integral-cubic-beta'
event = dict(statement_id=row['source_id'], date=reviewed_at,
    who=review['actor'], type='targeted proof check',
    outcome='PASS for the coefficient-eight affine braid quotient and its homology interpretation; the native integral cubic-beta proposition remains undecided.',
    scope=r'Complete339-line source-aware audit checked. The rank-two profinite abelianization is derived from braid presentations, the displayed commutator-word action fixes its affine quotient modulo \(8\), and an actual normalized upper-unipotent intertwiner reduces to the identity. The beta specialization agrees with the earlier compact-cover derivative. Actual-action construction interfaces are retained; finite marked hexagonal equivariance and rotation/sign-Kummer normalization are not proved. No status or new independence is supplied.',
    record=str((D / 'ROOT_PROOF_REVIEW.json').relative_to(A)),
    check_id='C5-A-INTEGRAL-CUBIC-BETA-ROOT-FINITE-01')
checks = json.loads(row['checks'])
assert isinstance(checks, dict) and not any(e['check_id'] == event['check_id'] for e in checks['this_run'])
checks['this_run'].append(event)
row['checks'] = json.dumps(checks, ensure_ascii=False, separators=(',', ':'))
row['processing_state'] = r'Actual bounded proof check of the finite affine braid/homology calculation recorded. The native integral comparison remains undecided: marked finite hexagonal equivariance and rotation/sign-Kummer normalization are unresolved.'
assert all(row[k] == before[k] for k in fields if k not in ['checks', 'processing_state'])
buf = io.StringIO(newline=''); writer = csv.DictWriter(buf, fields, delimiter='\t', lineterminator='\n'); writer.writerow(row)
old_raw = records[index]; records[index] = buf.getvalue().encode(); new = header + b''.join(records)
ec = (A / 'CHECK_EVENTS.tsv').read_bytes()
er = csv.DictReader(io.StringIO(ec.decode(), newline=''), delimiter='\t'); events = list(er); ef = er.fieldnames
assert len(events) == 281 and len(ef) == 8 and set(ef) == set(event)
assert not any(e['check_id'] == event['check_id'] for e in events)
buf = io.StringIO(newline=''); writer = csv.DictWriter(buf, ef, delimiter='\t', lineterminator='\n'); writer.writerow(event)
new_ec = ec + buf.getvalue().encode()
D.mkdir(parents=True)
(D / 'BEFORE_NATIVE_RECORD.tsv').write_bytes(old_raw)
(D / 'ROOT_PROOF_REVIEW.json').write_text(json.dumps(review, ensure_ascii=False, indent=2) + '\n')
(D / 'CHECK_EVENT.json').write_text(json.dumps(event, ensure_ascii=False, indent=2) + '\n')
assert (A / 'INVENTORY.tsv').read_bytes() == old and (A / 'CHECK_EVENTS.tsv').read_bytes() == ec
def atomic(path, data):
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix='.finite-braid-')
    try:
        with os.fdopen(fd, 'wb') as f: f.write(data); f.flush(); os.fsync(f.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary): os.unlink(temporary)
actual = now()
try:
    atomic(A / 'INVENTORY.tsv', new)
    atomic(A / 'CHECK_EVENTS.tsv', new_ec)
except BaseException:
    atomic(A / 'INVENTORY.tsv', old); atomic(A / 'CHECK_EVENTS.tsv', ec)
    raise
receipt = dict(actual_integrated_at_utc=actual, completed_at_utc=now(), actual_actor='/root',
    row_id=row['row_id'], changed_fields=['checks','processing_state'], status_before='', status_after='',
    unchanged_other_inventory_raw_records=len(rows)-1, all_source_statement_bytes_preserved=True,
    inventory_before_sha256=sha(old), inventory_after_sha256=sha(new),
    checks_before_sha256=sha(ec), checks_after_sha256=sha(new_ec),
    inventory_rows=len(rows), CHECK_rows=len(events)+1, new_proved_entries=0, new_independence=0,
    mathematical_review_sha256=sha((D/'ROOT_PROOF_REVIEW.json').read_bytes()),
    source_or_PDF_or_chapter_admission_changed=False)
(D / 'INTEGRATION.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
print('receipt_sha256', sha((D / 'INTEGRATION.json').read_bytes()))
