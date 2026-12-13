#!/usr/bin/env python3
"""Record the exact isolated reconstruction while preserving the old verdict."""
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'records';I=D/'independent';BASE=R.parents[1]
eid='E:VOL_III_D_SCHEMES_papers:theorem-network-source'
actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
worker='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/network_source_isolated'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fs,rs):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fs,delimiter='\t');w.writeheader();w.writerows(rs)
rp=I/'NETWORK_SOURCE_ISOLATED_ROOT_COMPARISON_RECEIPT.json'
ap=D/'APPROVED_NETWORK_SOURCE_ISOLATED_RECONSTRUCTION.json'
assert not rp.exists() and not ap.exists()
names={
 'NETWORK_SOURCE_ISOLATED_PROOF.md':'d2bd349f4d9d240574026e7cca2e935f5934d989f62e2173f7d5b4ce3093901f',
 'NETWORK_SOURCE_ISOLATED_INITIAL_DERIVATION.md':'94a3846fe3c2349a8e333c8062ef8fe38357143a6a272ea6b0368a6fdb3173fd',
 'NETWORK_SOURCE_ISOLATED_EXPOSURE_RECEIPT.json':'37d7e6145de1d6fa4f3e2882a9b82242dc0489ecb14231617d2aa118612f0b92',
 'NETWORK_SOURCE_POSTFREEZE_COMPARISON_REPORT.md':'32d0234c264f8f1f051339bcf7fa2d833551ddd7d846f0559d2d45fb6c538ae0',
 'NETWORK_SOURCE_POSTFREEZE_EXPOSURE_RECEIPT.json':'5df54ef4e807e039af55b483940cd00698d3e55bd13e7b4dea509d5c70ccba64',
 'NETWORK_SOURCE_POSTFREEZE_TARGET_COMPARISON.json':'d23d0233ef0f328ce2465235adddcb3cbc2ebc02ac209377960498be796c20fc'}
for n,h in names.items():assert sha(I/n)==h,n
initial=(I/'NETWORK_SOURCE_ISOLATED_INITIAL_DERIVATION.md').read_text()
final=(I/'NETWORK_SOURCE_ISOLATED_PROOF.md').read_text()
assert initial.split('## Statement and notation',1)[1].split('## Completion of the initial derivation',1)[0].strip()==final.split('## Statement and notation',1)[1].split('## Frozen conclusion',1)[0].strip()
comp=I/'NETWORK_SOURCE_ISOLATED_ROOT_COMPARISON.md';control=D/'NETWORK_SOURCE_CONTROL.json'
assert comp.exists() and json.loads(control.read_text())['adverse_control']['required_failure_observed']
fi,inv=read(R/'INVENTORY.tsv');fa,adj=read(D/'ADJUDICATIONS.tsv');fw,state=read(D/'WORK_STATE.tsv');_,human=read(D/'HUMAN_ENTRY_CENSUS.tsv')
a=next(r for r in adj if r['row_id']==eid);x=next(r for r in inv if r['row_id']==eid);h=next(r for r in human if r['row_id']==eid)
assert a['mathematical_status']==x['status']=='proved' and h['whole_entry_tier']=='d'
assert x['statement']==x['place']=='' and x['printed_label']=='not printed'
old=dict(a);now=datetime.datetime.now(datetime.timezone.utc).isoformat()
target=BASE/'inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers/networks/VOL_III_D_SCHEMES_papers_networks.tex'
receipt={
 'checked_at':now,'who':actor,'independent_worker':worker,'exact_rows':[eid],
 'outcome':'Entire exact indexed theorem accepted after strict statement-only reconstruction and complete comparison; no added hypotheses.',
 'proof_record':'records/independent/NETWORK_SOURCE_ISOLATED_PROOF.md','proof_sha256':names['NETWORK_SOURCE_ISOLATED_PROOF.md'],
 'comparison_record':str(comp.relative_to(R)),'comparison_sha256':sha(comp),
 'independent_freeze_utc':'2026-12-10T05:29:08.194637Z','first_worker_target_exposure_utc':'2026-12-10T05:30:12.838587Z',
 'initial_snapshot_separately_preserved':True,'mathematical_body_identical_initial_to_final':True,
 'exposure_boundary':'Only statement packet before initial and final proofs; all primary-human and target material first opened after final freeze. Exact initial read timestamp was not observed and is not inferred.',
 'frozen_artifact_hashes':names,
 'root_full_reading':'Entire frozen proof; initial header and completion plus verified identical body; original exposure receipt; entire post-freeze report and receipt; complete exact raw and cleaned target statements; new finite-control result.',
 'root_current_target_reading':{'path':str(target.relative_to(BASE)),'sha256':sha(target),'ranges':'95–118 and275–331 reread for this comparison; earlier1–57,91–118,200–245,275–331 remain attributed to the preceding root review','boundary':'Exact statement and complete needed continuity, affine-target and joint proofs; no whole-paper reading claim.'},
 'human_primary_readings':[{'source':'Ferrand2004','locator':'All3pages and all printed proofs; Proposition3 p.3','reader':actor,'scope':'Earlier root full primary-text reading retained, not counted twice','root_ref':'turn314020886view0','boundary':'1966 original not inspected'},{'source':'The Stacks Project Authors','locator':'Lemma5.16.5,Tag0541','reader':actor,'scope':'Full current statement and printed proof','root_ref':'turn646035772view0'},{'source':'The Stacks Project Authors','locator':'Lemma5.19.10,Tag0542','reader':actor,'scope':'Full current statement and printed proof','root_ref':'turn646035772view1'}],
 'control_record':str(control.relative_to(R)),'control_sha256':sha(control),
 'control_scope':'702raw fractions;246753cross-multiplication/normalization comparisons;1404membership checks; correct known gluing and deliberately rejected residue-only family. Earlier nonreduced controls retained separately.',
 'historical_adjudication_preserved':{k:old[k] for k in ['mathematical_status','proof_record','proof_sha256','comparison_record','comparison_sha256','recorded_at','event_id']},
 'mathematical_status_changed':False,'strict_progress_review_movement':False,
 'whole_entry_tier':'d','human_expert_review':'none recorded','formal_certificate':'none','printed_admission':False}
rp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
extra=' Additional strict statement-only reconstruction: '+worker+', frozen05:29:08.194637UTC on10December2026, with preserved initial bytes and no source exposure before freeze; separate full root comparison '+now+'. Ferrand2004 Proposition3 is the exact human algebraic antecedent; the independent denominator route and generic-neighborhood continuity argument have separate method credit. No human expert review or priority claim.'
a['credited_to']+=extra;x['credited_to']+=extra
x['checks']+=' Strict isolated source-theorem reconstruction and complete root comparison '+now+'; records/independent/NETWORK_SOURCE_ISOLATED_ROOT_COMPARISON_RECEIPT.json; definition-based finite controls in NETWORK_SOURCE_CONTROL.json. Earlier check history remains.'
x['reason']+=' Fresh entire source-theorem reconstruction accepted at this exact scope; mathematical verdict unchanged.'
a['remaining_admission_work']='Entire strict isolated reconstruction and subsequent source-aware comparison accepted. Whole-volume provenance, complete chapters and printed admission remain pending.'
for s in state:
    if s['row_id']==eid:s['current_run_mathematical_check']+='; isolated source-theorem root comparison '+now+' (prior event retained)'
for k in ['mathematical_status','proof_record','proof_sha256','comparison_record','comparison_sha256','recorded_at','event_id']:assert a[k]==old[k]
placement={'eid':eid,'whole_entry_tier':'d','checked_statement_scope':h['checked_scope'],
 'human_source_keys':h['human_source_keys'],'human_exact_locations':h['human_exact_locations'],
 'human_component_tiers':h['human_component_tiers'],
 'whole_statement_search':h['whole_statement_search']+' The new isolated proof and subsequent Ferrand/Stacks comparison sharpen method attribution without a new claim that the compound theorem appears in one human source.',
 'who':h['original_reader']+'; additional root proof/source review: '+actor,
 'prior_human_placement_evidence':h['evidence'],'additional_human_access_receipt':str(rp.relative_to(R)),
 'whole_entry_tier_reason':'Existing compound-source criterion and human ingredients unchanged; fresh proof and exact reading boundaries appended.',
 'printed_admission':False}
approval={'root_approved_at':now,'root_reader':actor,'root_review_completed':True,'exact_rows':[eid],
 'human_placements':[placement],'root_comparison_receipt':str(rp.relative_to(R)),
 'root_comparison_receipt_sha256':sha(rp),'prior_adjudication_before_metadata_addition':old,
 'mathematical_status_changed':False,'strict_progress_review_movement':False,'printed_admission':False}
ap.write_text(json.dumps(approval,ensure_ascii=False,indent=2)+'\n')
write(R/'INVENTORY.tsv',fi,inv);write(D/'ADJUDICATIONS.tsv',fa,adj);write(D/'WORK_STATE.tsv',fw,state)
for p in [rp,ap,comp]:p.chmod(0o444)
print(json.dumps({'accepted_at':now,'exact_rows':1,'status_changed':False,'receipt_sha256':sha(rp),'comparison_sha256':sha(comp),'approval_sha256':sha(ap)}))
