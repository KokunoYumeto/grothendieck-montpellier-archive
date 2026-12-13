"""Retain reviewed recovery sources and separate independent source review.

No recovery, codec, archive, mathematical master or production freeze is run.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil, stat

R = Path(__file__).resolve().parents[1]
B = R.parent / 'offline_exact_20261206'
D = R / 'records/CHECKPOINT27_CP24_FRESH_RECOVERY_V4_SOURCE_REVIEW_20261207'
S1 = B / 's1/post_return_20261206T2319Z'
S2 = B / 's2/post_return_20261206T2319Z'

def now():
    return datetime.now(timezone.utc).isoformat()

def fp(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1048576), b''):
            h.update(b)
    return {'bytes': p.stat().st_size, 'sha256': h.hexdigest()}

assert not D.exists()
start = now()
D.mkdir()
packets = [
    ('source_v4', S1 / 'checkpoint27_cp24_loss_recovery_v4_20261207',
     'FINAL_RECOVERY_SOURCE_PACKET_CENSUS_V4.json',
     '648ba7a6769b923c8df1403a3fc47cb2cd84bf93dad4f7afa8fe8b8e1f84248a'),
    ('unchanged_v3', S1 / 'checkpoint27_cp24_full_replay_v3_20261207',
     'FINAL_V3_PACKET_CENSUS.json',
     'c18145db47681575cdf4ab5e1f47c35f66bbfc2a6f67e819f017a6376f92d229'),
    ('independent_review', S2 / 'cp24_fresh_recovery_v4_independent_review_v1_20261207',
     'FINAL_REVIEW_CENSUS_V1.json',
     '9532512566ba395697fdb56040d840367acabd71c1725d5483670e966faabc22'),
]
retained = []
for role, p, census_name, digest in packets:
    c = p / census_name
    assert fp(c)['sha256'] == digest
    census = json.loads(c.read_bytes())
    for row in census['files']:
        src = p / row['path']
        assert src.is_file() and not src.is_symlink()
        assert fp(src) == {k: row[k] for k in ('bytes', 'sha256')}
        assert stat.S_IMODE(src.stat().st_mode) == row['mode']
    for name in [x['path'] for x in census['files']] + [census_name]:
        src, dst = p / name, D / role / name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        assert fp(src) == fp(dst)
        retained.append({'original': str(src), 'retained': str(dst.relative_to(R)), **fp(dst)})

review = {
    'actual_started_utc': start,
    'actual_root_source_acceptance_utc': now(),
    'status': 'SOURCE_AND_METADATA_SCOPE_ACCEPTED_ACTUAL_RECOVERY_NOT_YET_RUN',
    'authorship': 'TOME_II_B; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; same-model work; no human verification',
    'root_full_source_reads': [
        {'role': 'V4 recovery source', 'bytes': 36592, 'sha256': '601ea0aee7d353eab0e087531f0c9b129addb9f1195a6a41a5f1c56d8069bce9', 'lines': 625},
        {'role': 'unchanged V3 full replay helper', 'bytes': 29942, 'sha256': 'b6a945a7f311bf5eca660d3be7e45489b60f9d2434a24a3d3a8d463ab6fda4d1', 'lines': 532}
    ],
    'root_full_metadata_reads': ['V4 complete plan and handoff', 'both V4 control/intake sources, outputs and execution receipts', 'V4 preparation chronology and full census', 'S2 final complete review, exact bindings, freeze receipt and census', 'V3 complete census'],
    'root_scope_limit': 'All three V4 diffs and the V3 earlier draft/control/plan packet are retained unchanged. S2 read all V4 diffs; root reviewed the entire current source bodies instead and does not claim to have reread every retained historical draft or diff.',
    'dependency_review': 'V1 structural helpers and V2 failure/status recorder retain their preceding full root and independent reviews and exact hashes. V4 loads unchanged function bodies under non-main names; V3 function globals are explicitly rebound only to fresh data paths. No old runtime intake or historical main is executed.',
    'accepted_source_mechanisms': [
        'Strict surviving original CP24 decode and full historical decode precede new skeleton and base derivation.',
        'All new bytes have new paths and execution times. No lost candidate, raw, base, full old attempt record or partial is claimed to survive.',
        'Compact assembly is fixed to the retained recipe/source map and exact old raw/candidate identities, with actual wait4 zero and no assembly or cleanup error required.',
        'Independent full compact decode and original reconstruction use decoded compact members plus immutable historical bases, never current mutable masters or the first decoded original as an oracle.',
        'The separately reconstructed original raw must reproduce every original XZ byte and exact EOF using the original 4 MiB profile; no second original XZ is written.',
        'Every phase writes separate actual observations, and after-checks bind all immutable inputs, modes and actual native implementations.',
        'The 1,644,246,489-byte preflight includes all simultaneous new retained binary outputs and reserve, with zero cleanup credit.',
        '192 MiB and 128 MiB limits are per-process address-space ceilings; the native encoder has its separate 160 MiB memory limit. There is no aggregate 192 MiB RSS claim.'
    ],
    'root_execution_order': 'Run the seven sequential recovery phases only after the current full dual TeX build has completed and current free disk is checked. No competing heavy job is authorized by this record.',
    'production_remaining': ['Actual seven-phase PASS and immutable after-checks', 'Root review and exact retained receipt bindings', 'Fresh v32 admitted sources and frozen mutable census', 'Actual archive fit and full six-stream plus source verification', 'Bounded archive-only cold replay', 'Durable checkpoint creation'],
    'root_reran_metadata_controls': False,
    'actual_recovery_or_archive_pass_claimed': False,
    'canonical_mathematical_files_changed': False,
    'retained_files': retained,
    'actual_completed_utc': now(),
}
q = D / 'ROOT_SOURCE_REVIEW_AND_EXECUTION_BOUNDARY_V1.json'
q.write_text(json.dumps(review, indent=2) + '\n')
print(json.dumps({'actual_completed_utc': review['actual_completed_utc'], 'retained_files': len(retained), 'receipt': fp(q)}))
