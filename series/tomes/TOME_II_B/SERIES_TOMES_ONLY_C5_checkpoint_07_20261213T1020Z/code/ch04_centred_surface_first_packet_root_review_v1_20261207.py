"""Retain the complete literal first proof and its separately exposed refinement."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,shutil
R=Path(__file__).resolve().parents[1]
S=R.parent/'offline_exact_20261207/centred_surface_fresh_reproof'
D=R/'records/CH04_CENTRED_SURFACE_FIRST_INDEPENDENT_PACKET_REVIEW_V1_20261207'
assert not D.exists()
def now():return datetime.now(timezone.utc).isoformat()
def fp(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'bytes':p.stat().st_size,'sha256':h.hexdigest()}
start=now()
expected={'derivation.md':'4d08e2fec0fdca74e790599af894f409bd4f15555af26cf093b68340eb39484d',
'exposure_ledger.json':'8a48c7a04eafdf853946f1bf21284904018ce6658dd2706961b95aab529a00dc',
'exact_check.py':'b222b0612e06b6f42a2aada8e71552930ae2f6b83eaa423b6f4ee79b75752d59',
'exact_check_results.json':'5d72838ec71bc308e9b3253809409c9a7e11c82730ad5528a2dfa70193ffc0ca',
'freeze_manifest.json':'e05e7c03f2c599bcdcb675e875dbbecee8d08f7db0385cd9d598e012a3665a96',
'SHA256SUMS':'c5c9a5b54b575b5c946ab40ab3fe55f490b7ff143f1dd39303b818f5fad44436',
'comparison_audit.md':'dd613d7d487bb7b122d83ff3bdf34cf9ab9aa2421e17b1964c0320484c191505',
'centred_nef_six_steps.tex':'d7934d7e0a717a803c15edd48fd7ef071fbce106719e3ac9a71358290f775ed1',
'post_freeze_exposure_ledger.json':'556ec266beb2469f4d49e826d058912e015d26c4c69e06317ee2d87a6e9535ba',
'post_freeze_manifest.json':'084aaa05af2f8f444a562a274e0efb41d5fbd87a707b09d341f1fb12a87e638f',
'POST_FREEZE_SHA256SUMS':'363d7f4e76282a6b712f914be6e58c40be568e14c8e15579019eedc4e3d4f327'}
for n,h in expected.items():assert fp(S/n)['sha256']==h
for n in ('freeze_manifest.json','post_freeze_manifest.json'):
 for q in json.loads((S/n).read_bytes())['files']:assert fp(S/q['file'])=={'bytes':q['bytes'],'sha256':q['sha256']}
for n in ('SHA256SUMS','POST_FREEZE_SHA256SUMS'):
 for line in (S/n).read_text().splitlines():
  h,f=line.split(maxsplit=1);assert fp(S/f.lstrip('*'))['sha256']==h
D.mkdir();rows=[]
for n in expected:
 q=D/'literal_worker_packet'/n;q.parent.mkdir(exist_ok=True);shutil.copy2(S/n,q)
 assert fp(q)==fp(S/n);rows.append({'source':str(S/n),'retained':str(q.relative_to(R)),**fp(q)})
review={'actual_started_utc':start,'actual_completed_utc':now(),
'target':'IDX-07871 / thm-axes-centred-surface-markings',
'model':'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed',
'root_read_scope':'All351 first-proof lines; all200 original exposure lines; complete6897-byte exact program and2386-byte result; full13448-byte comparison audit;193-line9045-byte candidate; complete post-freeze ledger and both manifests. An initially truncated combined read was not counted; bounded subsequent reads completed the scope.',
'mathematical_acceptance':['Rational algebraic degreewise inverse and tensor divisor splitting, with all cross terms.','Exact actual-quotient model h²(h+u), marked line d(u−h), invariant Hilbert vector and geometric trace.','Full residual cohomology and algebraic projectors; degree2|S| shift and exponent2|J|−a, including empty active set.','Strict positivity only for interior parameters; all residual tensor classes retained without factorwise algebraicity.','Exposed finite-number-field determinant bridge and primitive-signature transport complete the centred-nef implication relative to established actual realization, dimensions and ambient Hodge scope.'],
'first_independent_proof_limit':'The literal first freeze leaves the chosen Weil-to-complex comparison along arbitrary real parameters implicit. It is not retrospectively described as an explicit independently complete parameter proof. Its structural/exterior/sector derivation is separately accepted, and its literal text/exposure remain unchanged.',
'subsequent_refinement':'The explicit parameter bridge was written after inherited/public source comparison and a short root summary. It is an exposed targeted completion, not a new independent reproof.',
'independent_complete_parameter_gate':'A separate fresh statement-only worker is active with accepted statements only, including finite-number-field comparison scope. Its result has not been read or accepted.',
'distinct_source_methods':'Common-model, nonsupersingular, cube and square final signs follow the previously accepted stronger all-ample theorem. This packet does not independently reconstruct their distinct graph/model/square proofs.',
'source_comparison':['The cubic prefix is exactly h²(h+u) under u=3e, with the corresponding t²/3 normalization.','The same extension already occurs as the first step of the accepted whole-middle construction. No novelty is claimed.','The source already retained full residual complements. The present completion replaces its residual coefficient-separation step by full-cohomological injectivity under the accepted all-weight theorem.'],
'finite_control_scope':'Root read the entire exact program and literal successful result, including wrong-sign and missing-residual controls. Root has not rerun it in this receipt; finite tests do not establish the universal result.',
'new_primary_source':'Prendergast-Smith2012 Theorem4.3p256, arbitrary algebraically closed field§1p244, opened and read by root and worker separately after first freeze; no actual screenshot pixels claimed.',
'public_candidate_disposition':'Mathematics accepted as an exposed candidate; publication requires final labels, explicit classical citation, premise cross-references, proof mechanism/outline, independent parameter gate and both-edition review.',
'retained_files':rows,'canonical_inventory_or_events_changed':False,'chapter4_admitted':False}
p=D/'ROOT_MATHEMATICAL_SCOPE_REVIEW_V1.json';p.write_text(json.dumps(review,indent=2)+'\n')
print(json.dumps({'actual_completed_utc':review['actual_completed_utc'],'retained_files':len(rows),'review':fp(p),'independent_parameter_gate':'pending','chapter4_admitted':False},indent=2))
