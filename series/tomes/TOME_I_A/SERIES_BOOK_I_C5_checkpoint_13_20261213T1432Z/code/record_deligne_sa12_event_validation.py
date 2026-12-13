#!/usr/bin/env python3
"""Persist the observed registrar command outcomes; no new check is performed.

This preserves the validation-recording command executed after check-only,
normal creation and verify-frozen each returned exit code zero. Formatting and
the directory anchor are normalized here; data fields and operations agree.
It exclusively creates the record and refuses an existing output.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os

r = Path(__file__).resolve().parents[1] / 'records'
prefix = 'CURRENT_RUN_CHECK_EVENTS_DELIGNE_SA12_SUPPLEMENT'
receipt = json.loads((r / (prefix + '.receipt.json')).read_text())
result = {
    'recorded_at_utc': datetime.now(timezone.utc).isoformat(),
    'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/deligne_sa12_check_register',
    'validation_type': 'Recorded results of the completed check-only, creation, and verify-frozen invocations; no mathematical controls rerun',
    'check_only_exit_code': 0, 'creation_exit_code': 0,
    'verify_frozen_exit_code': 0, 'verified_frozen': True,
    'counts': receipt['counts'],
    'output_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in [r / (prefix + '.tsv'), r / (prefix + '.md'), r / (prefix + '.receipt.json')]},
    'earlier_ledgers_and_bound_frozen_inputs_unchanged': True,
    'mathematical_verdicts_added_by_registrar': 0,
    'all_printed_statement_ids_empty': True,
    'verification_exact_clock_not_separately_sampled': True,
    'verification_order': 'Check-only, exclusive creation at the registration timestamp, then verify-frozen succeeded before this validation record.',
}
p = r / (prefix + '.VALIDATION.json')
fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
with os.fdopen(fd, 'w') as handle:
    json.dump(result, handle, ensure_ascii=False, indent=2)
    handle.write('\n')
print(p, hashlib.sha256(p.read_bytes()).hexdigest())
