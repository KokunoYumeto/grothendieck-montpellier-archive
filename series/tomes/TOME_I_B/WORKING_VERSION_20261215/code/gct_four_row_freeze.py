#!/usr/bin/env python3
"""Freeze this isolated proof package after all saved-matrix checks have passed."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json

root=Path('/workspace/scratch/318630248380')
base=root/'SERIES_BOOK_I/TOME_I_B/records/independent'
code=root/'SERIES_BOOK_I/TOME_I_B/code'
initial=base/'GCT_FOUR_ROW_ISOLATED_INITIAL.md'
expected='f2fdda08e95ef0eb1dfdae1dd51a9a01c49591beab16e4053466551cd90bd602'
assert hashlib.sha256(initial.read_bytes()).hexdigest()==expected
verification=json.loads((base/'GCT_FOUR_ROW_ISOLATED_CERTIFICATE_VERIFICATION.json').read_text())
expected_sizes={3,4,5}|set(range(17,35))
assert set(verification['certificate_sizes'])==expected_sizes
assert {x['n'] for x in verification['reconstructed_from_stored_matrices']}==expected_sizes
assert all(x['result']=='PASS' for x in verification['reconstructed_from_stored_matrices'])
assert verification['all_stored_pivot_products_verified'] is True
for entry in verification['files']:
    assert hashlib.sha256(Path(entry['path']).read_bytes()).hexdigest()==entry['sha256']

stamp=datetime.now(timezone.utc).isoformat()
draft=base/'GCT_FOUR_ROW_ISOLATED_FINAL_DRAFT.md'
final=base/'GCT_FOUR_ROW_ISOLATED_FINAL.md'
receipt=base/'GCT_FOUR_ROW_ISOLATED_FINAL_FREEZE.txt'
assert not final.exists() and not receipt.exists()
s=draft.read_text(encoding='utf-8')
s=s.replace('# Four-row multiplicity attack: FINAL candidate','# Four-row multiplicity attack: FINAL\n\nFreeze UTC: '+stamp)
s=s.replace('The original selected-size certificates are:',
    'Every listed three-jet Jacobian was reconstructed from its saved full integer matrices and compared with its stored Jacobian hash, exact rank, pivot sequence, and selected nonzero minor. The reconstruction used no PRNG regeneration. All 21 checks passed. The verification record is `GCT_FOUR_ROW_ISOLATED_CERTIFICATE_VERIFICATION.json`.\n\nThe selected-size certificates are:')
assert 'The target implication is not proved or refuted.' in s
assert 'post-initial AI-snippet-exposed; not blind' in s
assert s.count('\\(')==s.count('\\)') and s.count('\\[')==s.count('\\]')
assert '$' not in s
b=s.encode('utf-8')
with final.open('xb') as f:f.write(b)
final.chmod(0o444)
hash_value=hashlib.sha256(b).hexdigest()
with receipt.open('x',encoding='utf-8') as f:
    f.write(f'FINAL_PATH={final}\nUTC={stamp}\nSHA256={hash_value}\nBYTES={len(b)}\nSTATUS=INCOMPLETE_TARGET; PRECISE_REMAINING_GATE_PROVED\nEXPOSURE=POST_INITIAL_AI_SNIPPET_EXPOSED_NOT_BLIND\nINITIAL_SHA256={expected}\n')
receipt.chmod(0o444)
draft.unlink()
manifest_path=base/'GCT_FOUR_ROW_ISOLATED_MANIFEST.json'
assert not manifest_path.exists()
paths=sorted([p for p in base.glob('GCT_FOUR_ROW_ISOLATED_*') if p.is_file() and p!=manifest_path]+list(code.glob('gct_four_row_*.py')))
manifest={'created_utc':stamp,'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','target_status':'unresolved','initial_status':'statement-only, frozen before source reading','final_status':'post-initial AI-snippet-exposed, not blind','certified_three_jet_sizes':sorted(expected_sizes),'remaining_gate':'n<N(m); d>=6; length(lambda)=4; lambda4>=c(n)+1; lambda1>=d(n-m)+c(m)+1; c(r)=3 for 17<=r<=34 and c(r)=1 otherwise in the target range','files':[]}
for p in paths:
    b0=p.read_bytes()
    manifest['files'].append({'path':str(p),'bytes':len(b0),'sha256':hashlib.sha256(b0).hexdigest()})
mb=json.dumps(manifest,indent=2).encode('utf-8')
with manifest_path.open('xb') as f:f.write(mb)
manifest_path.chmod(0o444)
print(receipt.read_text())
print('MANIFEST_PATH='+str(manifest_path))
print('MANIFEST_SHA256='+hashlib.sha256(mb).hexdigest())
print('MANIFEST_FILES='+str(len(paths)))
