#!/usr/bin/env python3
"""Bind the root's completed reading of a partial reconstruction; no verdict edit."""
from pathlib import Path
import datetime, hashlib, json, re
R=Path(__file__).resolve().parents[1]
W=R.parents[1]
I=R/'records/independent'
S=W/'work/sa12_third'
stem='SA12_THIRD_STATEMENT_ONLY_'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
expected={
 'INITIAL_DERIVATION.md':'fbc9298dcd02890ee1f62db2e027cd8f21f548310514029fcfbf9b5ae42dab67',
 'FINAL_DERIVATION.md':'47a559e091d53dd205035653d87b6319dfaa4beae80ef6c330fde88084bf2169',
 'EXPOSURE_RECEIPT.md':'3c8584a386e8f55f162c5624b4b7f902d4f8570379bbbdd72817bcb7dddc3c1f',
 'HUMAN_SOURCE_RECEIPT.md':'c58e648481e359612a1b87c9e76b7ced2189eb0ccec3053ddbbb32882d042fd9'}
for name,h in expected.items():assert sha(I/(stem+name))==h,name
source_expected=dict(re.findall(r'\| `([^`]+\.json)` \| `([a-f0-9]{64})` \|',(I/(stem+'HUMAN_SOURCE_RECEIPT.md')).read_text()))
source_expected.update({
 'search_01_raw.json':'30cf94eaaa9e565ff644d623d840b397eed132c6de4d804eaa57babd24205cc2',
 'search_02_raw.json':'03325f3a8388ac798144d770a38990a2d0ce7c4addaf205a6d16a8d24bf67042',
 'search_03_raw.json':'fcf902c8b54b024daafa5aeb1688e2c287b18578da65b5c3f13b69fcbe342f8a',
 'human_open_07_curve_purity.json':'9a63140d0a793320169c7ecef7dcc38272458bff0e49dc88c464f8f9660909cd'})
for name,h in source_expected.items():assert sha(S/name)==h,name
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
review=r'''# Root review of the third SA12 statement-only reconstruction

The root read the complete initial derivation, the complete final derivation,
the exposure receipt, the human-source receipt and the final freeze receipt.
This review accepts the record as an honest partial reconstruction. It does
not accept a proof of the full main statement and does not alter a central
mathematical status, a human-source placement or an inherited main gate.

## What the argument establishes

The initial argument treats the projective compactification. A smooth complete
intersection curve avoids the bad codimension-two locus and is transverse to
the good boundary. The tame local normal form and purity make the normalized
pullback regular along the chosen curve. Connectedness of the projective
pullback then yields a connected cover of the open curve. The same curve works
for every permitted cover, so the induced map of tame curve groups reaches
the full fixed-boundary quotient. Tame curve finite generation finishes that
case. The complete-intersection hypothesis required by the Esnault--Kindler
erratum is retained. The initial proof and its nonprojective obstruction were
written before any outside source reading.

The post-source record also distinguishes characteristic zero, empty boundary,
and regular higher-codimension boundary cases. Their cited human statements
are described with the worker's actual read limits. Root does not relabel the
worker's source reading as its own new original-paper reading.

## Remaining obstruction

For an arbitrary proper nonprojective normal compactification in positive
characteristic, a projective modification can introduce a divisor over a
higher-codimension singular boundary centre. The original fixed-boundary
tameness does not impose tameness there. Thus the projective argument cannot
simply be pulled back along Chow's modification. Alterations and local
pro-nilpotent finite-generation results do not supply the missing full-group
claim. There is no proof or counterexample for the full statement in this
attempt. This is an obstruction to this proof, not a declaration that the
mathematical question is open in the literature.

The recorded gate is the same one already present after the earlier projective
attempt. It is not a strictly smaller reduction. The separate source-aware
proper-case audit previously accepted by root is not refuted or erased by a
later reconstruction failing to reproduce it.

## Independence and provenance

Initial freeze: 2026-12-10 06:44:08 UTC. Only the supplied statement had been
read. Accidental search-result exposure at 06:44:48 and 06:46:03 displayed
AI target metadata, portions of statements, and methodological pointers.
Those exposures followed the initial freeze. They are explicitly retained;
no full AI proof was opened by this worker. The final freeze at 06:58:31 is
therefore source-assisted and still incomplete. The initial remains an
unexposed partial attempt. Neither is a completed independent full-main proof.

All five own records and the documented raw retrieval hashes are bound in
the accompanying receipt. Raw retrievals remain outside the deliverable
tree; a hash check does not assert that screened-out text was displayed or
read. No formal certificate or human expert review is claimed.
'''
rp=I/(stem+'ROOT_REVIEW.md')
assert not rp.exists()
rp.write_text(review+'\nActual root record time: '+stamp+'.\n');rp.chmod(0o444)
own=[]
for name in list(expected)+['FINAL_FREEZE_RECEIPT.md']:
 p=I/(stem+name);own.append({'path':str(p.relative_to(R)),'sha256':sha(p),'bytes':p.stat().st_size})
record={'checked_at':stamp,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
 'worker':'/root/sa12_third_statement_only','root_full_read_scope':[a['path'] for a in own],
 'root_review':str(rp.relative_to(R)),'root_review_sha256':sha(rp),
 'own_artifacts_verified':own,
 'source_capture_hashes_verified':[{'path':str(S/name),'sha256':h} for name,h in source_expected.items()],
 'initial_freeze_utc':'2026-12-10T06:44:08Z','final_freeze_utc':'2026-12-10T06:58:31Z',
 'initial_exposure':'statement only; unexposed partial reconstruction',
 'final_exposure':'source-assisted after disclosed accidental AI search excerpts; no full target proof opened',
 'full_main_independent_reconstruction_accepted':False,
 'mathematical_status_change':False,'strict_progress_review_movement':False,
 'scope':'Projective case reconstructed; general proper nonprojective positive-characteristic case unresolved in this attempt.',
 'literature_open_claim':False,'earlier_source_aware_proof_refuted':False,
 'main_gate_strictly_reduced':False,'new_accepted_occurrences':0,
 'formal_certificate':False,'human_expert_review':'none recorded','printed_admission':False}
p=I/(stem+'ROOT_REVIEW_RECEIPT.json');assert not p.exists()
p.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');p.chmod(0o444)
print(json.dumps({'checked_at':stamp,'root_receipt':str(p),'root_receipt_sha256':sha(p),
 'root_review_sha256':sha(rp),'verified_source_captures':len(source_expected),'accepted_full_main':False},indent=2))
