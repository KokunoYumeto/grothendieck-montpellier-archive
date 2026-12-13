#!/usr/bin/env python3
"""Accept one fresh full reconstruction without rewriting its earlier verdict or freezes."""
from pathlib import Path
import csv, datetime, hashlib, json
R=Path(__file__).resolve().parents[1]; D=R/'records'; I=D/'independent'; BASE=R.parents[1]
eid='E:VOL_III_D_SCHEMES:theorem-proartinian-lifting'
actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
worker='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/proartinian_lifting_isolated'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t'); return rd.fieldnames,list(rd)
def write(p,fs,rs):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fs,delimiter='\t');w.writeheader();w.writerows(rs)
rp=I/'PROARTINIAN_LIFTING_ISOLATED_ROOT_COMPARISON_RECEIPT.json'
ap=D/'APPROVED_PROARTINIAN_LIFTING_ISOLATED_RECONSTRUCTION.json'
assert not rp.exists() and not ap.exists()
names={
 'PROARTINIAN_LIFTING_ISOLATED_INITIAL.md':'f0df24ca1734eabe7fee3e73287d98d8b88e9a66510bbfe75acc3ba826901060',
 'PROARTINIAN_LIFTING_ISOLATED_PROOF.md':'2806657f4c2e81654f1aecfa06bd9fbdc014978ec0ad1500e22deebb6eb525b1',
 'PROARTINIAN_LIFTING_ISOLATED_EXPOSURE_RECEIPT.json':'957b7a870f0163181f890bac7f71a6bba15e81775b5f785d1de2079ec6bceec5',
 'PROARTINIAN_LIFTING_ISOLATED_COMPARISON.md':'abe3b27c6a613051a0b9565b0616e35638aa74e0d9a9cf875478175918968cfe',
 'PROARTINIAN_LIFTING_ISOLATED_COMPARISON_RECEIPT.json':'1745035a3818c5da32654846891dc5064d2efb9915f772d6b90bc052fd892d79',
 'PROARTINIAN_LIFTING_ISOLATED_COMPARISON_INPUTS.json':'c7872222604e82f2da9faceb9d286cd34fd3b1551f036090969e545b5631f7db',
 'PROARTINIAN_LIFTING_ISOLATED_COMPARISON_EVENTS.jsonl':'431468190a24925a5b476f7af27a6ee7cf9bc7bf17b20522757289d7331b7602',
 'PROARTINIAN_LIFTING_ROOT_PRETARGET_DERIVATION.md':'97a8ea4bf8f91af37106a5cb6a4f44549f3a9d87b5f3646bac874cfac2c2c898'}
for n,h in names.items(): assert sha(I/n)==h,n
def mathbody(name):
    return (I/name).read_text().split('## Statement and conventions',1)[1].split('The argument is complete at the exact stated scope.',1)[0]
assert mathbody('PROARTINIAN_LIFTING_ISOLATED_INITIAL.md')==mathbody('PROARTINIAN_LIFTING_ISOLATED_PROOF.md')
comp=I/'PROARTINIAN_LIFTING_ISOLATED_ROOT_COMPARISON.md'
control=D/'PROARTINIAN_LIFTING_CONTROL.json'
assert sha(control)=='dcc9a7a35fb0b7f047cef7ec7afcd7e8b02079a9712da45d6656b5bf9ece1aca'
assert not json.loads(control.read_text())['adverse_non_square_zero']['difference_is_derivation']
fi,inv=read(R/'INVENTORY.tsv');fa,adj=read(D/'ADJUDICATIONS.tsv');fw,state=read(D/'WORK_STATE.tsv');_,human=read(D/'HUMAN_ENTRY_CENSUS.tsv')
a=next(x for x in adj if x['row_id']==eid);x=next(x for x in inv if x['row_id']==eid);h=next(x for x in human if x['row_id']==eid)
assert a['mathematical_status']==x['status']=='proved' and h['whole_entry_tier']=='a'
assert x['statement']==x['place']=='' and x['printed_label']=='not printed'
old=dict(a);now=datetime.datetime.now(datetime.timezone.utc).isoformat()
target=BASE/'inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers/ega/VOL_III_D_SCHEMES_papers_deligne.tex'
primary=[]
for n in ['Bergman_page2.txt','Bergman_page3.txt','Bergman_page4.txt','Bergman2011.pdf']:
    p=BASE/'work/ega_lifting_review'/n
    primary.append({'path':str(p.relative_to(BASE)),'sha256':sha(p)})
receipt={'checked_at':now,'who':actor,'independent_worker':worker,'exact_rows':[eid],
 'outcome':'Complete exact statement-only reconstruction and full later root comparison accepted; no added hypotheses.',
 'proof_record':'records/independent/PROARTINIAN_LIFTING_ISOLATED_PROOF.md','proof_sha256':names['PROARTINIAN_LIFTING_ISOLATED_PROOF.md'],
 'comparison_record':str(comp.relative_to(R)),'comparison_sha256':sha(comp),
 'independent_initial_freeze_utc':'2026-12-10T05:41:10Z','independent_freeze_utc':'2026-12-10T05:42:27Z',
 'first_worker_target_proof_exposure_utc':'2026-12-10T05:45:15Z','first_worker_human_lookup_utc':'2026-12-10T05:46:40Z',
 'initial_snapshot_separately_preserved':True,'mathematical_body_identical_initial_to_final':True,
 'mathematical_body_sha256':'6b68c20396678a95ec7c8f98c28c695e21b926836452302e014bec905917d622',
 'exposure_boundary':'Only the statement packet before the complete initial and final proofs. All target and primary-human exposure occurred after both freezes. Exact initial read time was not observed.',
 'frozen_artifact_hashes':names,
 'root_full_reading':'Entire322-line proof; initial header/ending and verified identical mathematical body; complete114-line exposure receipt; complete177-line post-freeze report and its entire receipt; exact indexed target and statement packet; finite-control result.',
 'root_current_target_reading':{'path':str(target.relative_to(BASE)),'sha256':sha(target),'first_target_proof_exposure_utc':'2026-12-10T05:45:52Z','scope':'Lines20–145, including exact main statement and complete lifting proof; collateral Tor and field exposure belongs to root only.'},
 'root_pretarget_candidate_boundary':'Abstract and statement were already read. Worker candidate message was received before root candidate bytes were written. The root candidate is not a strict statement-only proof. First observed file hash05:43:47UTC; file mtime not used as freeze time.',
 'root_human_reading':{'source':'George M. Bergman, Continuity of homomorphisms on pro-nilpotent algebras, Illinois J.Math.55(3),749–770, issue2011; author PDF copyright2013','primary_url':'https://math.berkeley.edu/~gbergman/papers/pro-np2.pdf','scope':'Full held extracted printed pages750–752: Definition1; Lemma2 statement/proof; Lemma3 statement and labelled proof sketch; collateral Lemma4 through partial sketch. No fresh original-image collation.','reader':actor,'artifacts':primary,'role':'Exact human general-module and arbitrary-product compactness antecedent; isolated proof already frozen before lookup.'},
 'historical_human_access':'Existing EGA, erratum, Deligne-scan, nilpotence and Cohen readings retained with their original readers in APPROVED_SCHEMES_CORE_HUMAN_PLACEMENTS_01.json; not counted as fresh here.',
 'control_record':str(control.relative_to(R)),'control_sha256':sha(control),
 'control_scope':'28728 exact finite derivation identities; known three-lift case; finite directed diamonds; nonsquare-zero difference and midpoint failures. No infinite theorem certificate.',
 'variant_boundary':'SA23-D-3 requires the intended discrete/open pro-Artinian convention. No variant proof or status is accepted through this record.',
 'historical_adjudication_preserved':{k:old[k] for k in ['mathematical_status','proof_record','proof_sha256','comparison_record','comparison_sha256','recorded_at','event_id']},
 'mathematical_status_changed':False,'strict_progress_review_movement':False,'whole_entry_tier':'a',
 'human_expert_review':'none recorded','formal_certificate':'none','printed_admission':False}
rp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
extra=' Additional full strict statement-only reconstruction: '+worker+', final freeze05:42:27UTC on10December2026; complete initial bytes retained before all source lookup. Separate complete root comparison '+now+'. The original EGA statement and withdrawal retain their exact human credit; Bergman supplies the general-module compactness antecedent. No novelty or human expert review claim.'
a['credited_to']+=extra;x['credited_to']+=extra
x['checks']+=' Strict isolated pro-Artinian reconstruction and full later root comparison '+now+'; records/independent/PROARTINIAN_LIFTING_ISOLATED_ROOT_COMPARISON_RECEIPT.json; definition-based finite controls in PROARTINIAN_LIFTING_CONTROL.json. All previous events retained.'
x['reason']+=' Fresh full reconstruction at the exact arbitrary-directed open-quotient scope accepted; original verdict and proof bindings unchanged.'
a['remaining_admission_work']='Entire strict isolated reconstruction and subsequent source-aware comparison accepted. Whole-volume provenance, chapters and printed admission remain pending. No abbreviated-variant status propagated.'
for s in state:
    if s['row_id']==eid:s['current_run_mathematical_check']+='; full isolated pro-Artinian root comparison '+now+' (prior event retained)'
for k in ['mathematical_status','proof_record','proof_sha256','comparison_record','comparison_sha256','recorded_at','event_id']: assert a[k]==old[k]
placement={'eid':eid,'whole_entry_tier':'a','checked_statement_scope':h['checked_scope'],'human_source_keys':h['human_source_keys'],'human_exact_locations':h['human_exact_locations'],'human_component_tiers':h['human_component_tiers'],
 'whole_statement_search':h['whole_statement_search']+' Additional fresh isolated reconstruction and later Bergman comparison retain the original human statement, withdrawal and compactness credit.',
 'who':h['original_reader']+'; additional root comparison: '+actor,'prior_human_placement_evidence':h['evidence'],'additional_human_access_receipt':str(rp.relative_to(R)),'printed_admission':False}
approval={'root_approved_at':now,'root_reader':actor,'root_review_completed':True,'exact_rows':[eid],'human_placements':[placement],'root_comparison_receipt':str(rp.relative_to(R)),'root_comparison_receipt_sha256':sha(rp),'prior_adjudication_before_metadata_addition':old,'mathematical_status_changed':False,'strict_progress_review_movement':False,'printed_admission':False}
ap.write_text(json.dumps(approval,ensure_ascii=False,indent=2)+'\n')
write(R/'INVENTORY.tsv',fi,inv);write(D/'ADJUDICATIONS.tsv',fa,adj);write(D/'WORK_STATE.tsv',fw,state)
for p in [rp,ap,comp]:p.chmod(0o444)
print(json.dumps({'accepted_at':now,'exact_rows':1,'status_changed':False,'receipt_sha256':sha(rp),'comparison_sha256':sha(comp),'approval_sha256':sha(ap)},indent=2))
