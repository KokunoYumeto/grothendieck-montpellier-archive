#!/usr/bin/env python3
"""Recompute requested source provenance; preserve every existing receipt."""
from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1]
receipt=R/'records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION.json'
frozen=R/'records/CH03_BLIND_KS_PRIMARY_IMPORTS.json'
paths=[Path('/tmp/ch03_blind_ks_rizov_ks_2006.pdf'),R.parent/'tmp_sources/ch03_blind_ks_imports/papers/rizov_ks_2006.pdf']
computed=[{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in paths]
claimed=json.loads(receipt.read_text())['primary_source_sha256']['RizovKS2006v1']
import_source=next(x for x in json.loads(frozen.read_text())['source_records'] if x['id']=='RizovKS2006v1')
result={'created_utc':datetime.now(timezone.utc).isoformat(),'request':'Parent requested a correction receipt for a suspected 65-character Rizov hash; recomputation establishes that no correction to the frozen receipt is necessary.','prior_receipt':'records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION.json','prior_receipt_sha256':hashlib.sha256(receipt.read_bytes()).hexdigest(),'computed_sources':computed,'recorded_value':claimed,'recorded_length':len(claimed),'frozen_import_value':import_source['sha256'],'all_values_equal':all(x['sha256']==claimed==import_source['sha256'] for x in computed),'resolution':'The exact SHA-256 includes the substring 9756b5ca and is 64 characters. Removing the 5, as proposed in the parent message, would give an incorrect 63-character string. All existing receipts remain byte-identical.','varesco_primary_receipt':'records/CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json','varesco_exposure':'Parent supplied the exact bounded source-opening receipt path; no independent source reopening claimed.','production_changes':False}
assert result['all_values_equal'] and len(claimed)==64
(R/'records/CH03_BLIND_KS_GEOMETRIC_PROVENANCE_CONFIRMATION.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
