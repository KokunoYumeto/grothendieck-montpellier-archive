#!/usr/bin/env python3
"""Retain the reviewed fixed-corpus measurement packet without production changes."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil

BASE = Path('/workspace/scratch/5bf771930fc0')
ROOT = BASE / 'TOME_II_B'
SRC = BASE / 'offline_exact_20261206/s1/post_return_20261206T2319Z/checkpoint27_v32_bounded_measurement_v1_20261207'
DST = ROOT / 'records/CHECKPOINT27_BOUNDED_SOLID_MEASUREMENT_SOURCE_REVIEW_V1_20261207'
CENSUS = 'FINAL_MEASUREMENT_PREPARATION_CENSUS_V1.json'

def ident(path):
    raw = path.read_bytes()
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'mode': path.stat().st_mode & 0o777}

def main():
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    assert not DST.exists(), 'Refuse to replace an earlier retention.'
    census = json.loads((SRC / CENSUS).read_text())
    assert ident(SRC / CENSUS)['sha256'] == '22d69c1bf418496431661ede8a3a58a9a513e05e0970c575f345c87499bc0a2e'
    expected = {r['path']: {k:r[k] for k in ('bytes','sha256','mode')} for r in census['entries']}
    expected[CENSUS] = ident(SRC / CENSUS)
    actual_paths = {str(p.relative_to(SRC)) for p in SRC.rglob('*') if p.is_file()}
    assert actual_paths == set(expected)
    assert not any(p.is_symlink() for p in SRC.rglob('*'))
    for path, row in expected.items():
        assert ident(SRC / path) == row, path
    DST.mkdir(parents=True)
    target = DST / 'source_packet'
    shutil.copytree(SRC, target)
    for path, row in expected.items():
        assert ident(target / path) == row, path
    approval = {
        'status': 'APPROVED_FOR_EXACT_EXTERNAL_MEASUREMENT_ONLY',
        'actual_started_utc': started,
        'actual_retained_and_approved_utc': dt.datetime.now(dt.timezone.utc).isoformat(),
        'reviewer': 'root; GPT-6 Astra (OpenAI), ChatGPT Pro; TOME_II_B; no human verification',
        'source_read_scope': 'Root fully read all 489 lines of the frozen measurement source before compaction, then fully read the exact input/decision plan in this continuing turn. The source and plan identities are checked below.',
        'source': expected['code/measure_cp27_v31_corpus_solid_v1_20261207.py'],
        'plan': expected['MEASUREMENT_INPUT_AND_DECISION_PLAN_V1.md'],
        'census': expected[CENSUS],
        'retained_packet': str(target.relative_to(ROOT)),
        'retained_files': len(expected),
        'review_findings': [
            'The measurement binds the exact rejected v31 corpus and precise 299 additions plus nine exclusions; it is not a new production freeze.',
            'Root accepts bounded native probes, exact original-stream reproduction, full input/member/EOF checks, independently decoded candidates, and refusal to raise inherited memory limits.',
            'Conditional direct-removal credit is not established by excluding a known postfailure prefix. Every final credit must be justified by the actual production census.',
            'Later pointed PDFs, history, source, metadata and about 2.27 MB of new rendered PNGs lie outside this measured corpus and consume future reserve.',
            'No archive, source installation, canonical master update, cold replay or durable checkpoint is authorized or claimed by this measurement approval.',
            'The actual measurement command and runtime must be recorded separately; this retention does not claim that an encoder has run.'
        ],
        'production_gate': 'Fresh exact census, reviewed production source, stable master/PDF/checker gates, actual hard size gate, complete verification, cold replay and durable save remain necessary.'
    }
    out = DST / 'ROOT_SOURCE_AND_PLAN_APPROVAL_V1.json'
    with out.open('x') as stream:
        json.dump(approval, stream, indent=2); stream.write('\n'); stream.flush(); os.fsync(stream.fileno())
    print(json.dumps({'retention': str(DST), 'approval': ident(out), 'files': len(expected)}))

if __name__ == '__main__':
    main()
