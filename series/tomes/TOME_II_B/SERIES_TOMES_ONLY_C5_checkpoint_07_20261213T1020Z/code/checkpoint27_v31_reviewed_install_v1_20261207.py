"""Retain reviewed preparation/audits and install seven exact new sources; no archive phase."""
from pathlib import Path
import datetime, hashlib, json, os, shutil, stat

R = Path(__file__).resolve().parents[1]
W = R.parent
S1 = W / 'offline_exact_20261206/s1/post_return_20261206T2319Z'
S2 = W / 'offline_exact_20261206/s2/post_return_20261206T2319Z'
PREP = S1 / 'checkpoint27_v31_preparation_v1_20261207'
PACKETS = [
    (PREP, 'records/CHECKPOINT27_V31_SOURCE_PREPARATION_V1_20261207'),
    (S1 / 'checkpoint27_v31_minimal_schema_plan_v1_20261207', 'records/CHECKPOINT27_V31_MINIMAL_SCHEMA_PLAN_V1_20261207'),
    (S2 / 'checkpoint27_v31_four_source_review_v1_20261207T005459Z', 'records/CHECKPOINT27_V31_INDEPENDENT_FOUR_SOURCE_REVIEW_V1_20261207'),
    (S2 / 'checkpoint27_v31_helper_review_v1_20261207T010715Z', 'records/CHECKPOINT27_V31_INDEPENDENT_HELPER_REVIEW_V1_20261207'),
    (W / 'offline_exact_20261207/pointed_fibration_metadata_proposal_20261207T010725Z', 'records/CH04_POINTED_FIBRATION_UNAPPLIED_METADATA_PROPOSAL_V1_20261207'),
]
def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
def identity(p):
    assert p.is_file() and not p.is_symlink()
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''): h.update(b)
    return {'bytes': p.stat().st_size, 'sha256': h.hexdigest(), 'mode': stat.S_IMODE(p.stat().st_mode)}
def census(folder):
    result = {}
    for p in sorted(folder.rglob('*')):
        assert not p.is_symlink()
        if p.is_file(): result[p.relative_to(folder).as_posix()] = identity(p)
        else: assert p.is_dir()
    return result
def write_new(p, value):
    with p.open('x', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())
started = now()
assert identity(PREP / 'FINAL_PREPARATION_PACKET_CENSUS_V1.json')['sha256'] == '65260349490d0652bd80ebc821bd395374ab9fbfc7ab4ef277a84e958eb7cc6c'
assert identity(PACKETS[3][0] / 'FINAL_CENSUS_V1.json')['sha256'] == 'db4a54e63f7349c15025f19690eba8b8c2cf6ea01635716cd538fdece107e1a4'
assert identity(PACKETS[4][0] / 'CENSUS.json')['sha256'] == '1b5058120df3c26b1b773f6e4246e623a0b9bdcf9e4d6800188c3f4e74814d11'
copies = []
for source, target in PACKETS:
    before = census(source)
    destination = R / target
    assert not destination.exists()
    shutil.copytree(source, destination)
    assert before == census(destination) == census(source)
    copies.append({'source': str(source), 'destination': target, 'files': len(before),
                   'payload_bytes': sum(x['bytes'] for x in before.values()), 'entries': before})
expected = json.loads((PREP / 'REVIEWED_SOURCE_IDENTITIES_INPUT_V1.json').read_bytes())['reviewed_sources']
assert len(expected) == 7
installed = []
for row in expected:
    name = Path(row['path']).name
    source = PREP / ('helpers_v1/code' if '_v31_v1_' in name else 'successor_v2/code') / name
    assert all(identity(source)[k] == row[k] for k in ('bytes', 'sha256', 'mode'))
    target = R / row['path']
    assert not target.exists() and not target.is_symlink()
    shutil.copy2(source, target)
    assert identity(source) == identity(target)
    installed.append({'path': row['path'], **identity(target)})
approval = {
    'checkpoint': 27, 'reviewer': 'root', 'approved_for_execution': True,
    'actual_created_utc': now(), 'reviewed_sources': installed,
    'reviewer_identity': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B',
    'root_actual_read_scope': [
        'The complete four v30-to-v31 diffs were read before this installation, with bounded follow-ups resolving every truncated range.',
        'Both nonempty V1-to-V2 deltas were read in full; the other two producer deltas were empty. The two actual V1 conflicts and their corrections were reviewed.',
        'The complete separate four-source adverse review and V2 acceptance addendum were read. That reviewer read all four complete final bodies; root does not recast its own delta reading as a fresh full-body reading.',
        'Root read every line of the three final helper sources and the complete 3,979-byte metadata helper-control source, actual stdout and execution receipt.',
        'Root read the complete independent helper/state-schema review, the state/review schema, exact seven source tuples and complete launch/retention recipe.',
        'The previously reviewed v30 sources, V1 proposal, exact diffs, adverse findings, metadata controls, failed preparations and measured encodings remain retained.'
    ],
    'approved_scope': 'Execution of the exact reviewed freezer and individual preparation/writer/verification/cold phases after a fresh root state and actual final pause. Each dependent phase requires actual preceding success. No runtime, size, archive or cold success is asserted by this source approval.',
    'encoding_decision': 'Four physical streams, exact regenerated original logical CP24 container, exact regenerated nonlogical CP25 container; no logical-file omission. Fresh8, direct4, original-container4, recodedCP24-16 profiles remain distinct.',
    'independent_review_packets': [x['destination'] for x in copies if 'INDEPENDENT' in x['destination']],
    'mathematical_status': 'INCOMPLETE; Chapter 4 remains active and unadmitted.'
}
review_path = R / 'records/CHECKPOINT27_ROOT_SOURCE_REVIEW_V31_20261207.json'
write_new(review_path, approval)
receipt = {'actual_started_utc': started, 'actual_completed_utc': now(),
           'retained_packets': copies, 'installed_sources': installed,
           'source_approval': {'path': review_path.relative_to(R).as_posix(), **identity(review_path)},
           'pointed_metadata_status': 'Exact frozen nonapplying proposal retained without root semantic approval or application. Review gaps remain explicit for post-checkpoint work.',
           'production_phase_executed': False}
out = R / 'records/CHECKPOINT27_V31_REVIEWED_SOURCE_INSTALLATION_V1_20261207.json'
write_new(out, receipt)
print(json.dumps({'actual_completed_utc': now(), 'retained_packets': [
    {k: x[k] for k in ('destination', 'files', 'payload_bytes')} for x in copies],
    'installed_sources': installed, 'installation_receipt': identity(out)}, indent=2))
