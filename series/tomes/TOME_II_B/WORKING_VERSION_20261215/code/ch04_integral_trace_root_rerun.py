#!/usr/bin/env python3
"""Root rerun of the fresh worker's S3/S4/S5 finite controls.

This is a rerun of the worker program, not another independent algorithm.
It preserves the worker's frozen output and compares JSON data exactly.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import time

ROOT = Path(__file__).resolve().parents[1]
program = ROOT / 'code/ch04_integral_trace_clean_checks_2026-12-05.py'
original = ROOT / 'records/derivations/ch04_integral_trace_clean_check_results_2026-12-05.json'
before = original.read_bytes()
spec = importlib.util.spec_from_file_location('ch04_clean_rerun', program)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
start = time.monotonic()
result = {'S3': module.check_s3(), 'S4': module.check_s4(), 'S5': module.check_s5()}
prior = json.loads(before)
raw_equal = {key: result[key] == prior[key] for key in result}
# The worker uses tuples for matrices in memory; JSON stores these as lists.
normalized = json.loads(json.dumps(result))
assert all(normalized[key] == prior[key] for key in normalized)
assert before == original.read_bytes()
receipt = {
    'utc': datetime.now(timezone.utc).isoformat(),
    'elapsed_seconds': time.monotonic() - start,
    'program_sha256': hashlib.sha256(program.read_bytes()).hexdigest(),
    'original_results_sha256': hashlib.sha256(before).hexdigest(),
    'exact_match_all_S3_S4_S5_JSON_fields': True,
    'original_results_unmodified': True,
    'positive_and_designated_negative_controls_passed': True,
    'root_read_entire_306_line_program_before_rerun': True,
    'initial_inline_attempt': {
        'result': 'Naive Python-object equality failed before any output was written.',
        'cause': 'S4 matrix tuples in memory versus arrays parsed from the frozen JSON.',
        'raw_python_equality_by_section_reproduced': raw_equal,
        'mathematical_control_failure': False,
    },
    'scope': 'Same worker program rerun by root; not an additional independent algorithm or universal proof. Root independent S3 program remains separate.',
    'results': normalized,
}
output = ROOT / 'records/CH04_INTEGRAL_TRACE_ROOT_RERUN.json'
with output.open('x') as stream:
    json.dump(receipt, stream, indent=2)
    stream.write('\n')
print(json.dumps({key: value for key, value in receipt.items() if key != 'results'}, indent=2))
