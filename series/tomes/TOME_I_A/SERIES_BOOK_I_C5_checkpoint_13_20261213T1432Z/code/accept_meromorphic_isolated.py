#!/usr/bin/env python3
"""Append the accepted independent main-statement check without altering prior proofs."""
from pathlib import Path
import csv,datetime,hashlib,json
R=Path(__file__).resolve().parents[1];D=R/'records';I=D/'independent';BASE=R.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        q=csv.DictReader(f,delimiter='\t');return q.fieldnames,list(q)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        q=csv.DictWriter(f,fieldnames=fields,delimiter='\t');q.writeheader();q.writerows(rows)
out=I/'MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json';assert not out.exists()
eid='E:VOL_III_D_SCHEMES_papers:thm-meromorphic-realization'
proof=I/'MEROMORPHIC_ISOLATED_REPROOF.md';comparison=I/'MEROMORPHIC_ISOLATED_ROOT_COMPARISON.md'
assert sha(proof)=='044b1fe71962862becaaf9b0e1b2982bc2fea5d083adce630f4de4e887be0c81'
assert sha(I/'MEROMORPHIC_MAIN_STATEMENT_ONLY_PACKET.md')=='683727d0032c3003546ac564ddb86b191f9609d5de941ddc60907d61f0b99464'
fa,adj=read(D/'ADJUDICATIONS.tsv');fi,inv=read(R/'INVENTORY.tsv')
a=next(x for x in adj if x['row_id']==eid);i=next(x for x in inv if x['row_id']==eid)
before={'remaining_admission_work':a['remaining_admission_work'],'credited_to':a['credited_to'],'inventory_checks':i['checks']}
a['remaining_admission_work']='The exact single-main-statement independent reconstruction is accepted after the separate post-freeze root comparison. Complete prior-source search, whole-volume provenance and written/printed admission remain pending. The support criterion and Cartier-germ formula retain their separate proof checks. The old finite-witness control sentence remains separately corrected.'
a['credited_to']+=' Additional isolated single-main-statement reconstruction: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/meromorphic_reproof_isolated, frozen 2026-12-10T03:46:28Z; subsequent source-aware comparison by /root. Foundational human localization, affine-stalk and reducedness passages were independently read and precisely logged. Prior Lê, Kleiman, EGA/Stacks and inherited AI credits remain; no novelty or formal-verification claim.'
i['credited_to']=a['credited_to']
i['checks']+=' Strict single-main-statement independent re-proof and post-freeze root comparison in records/independent/MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json. No target proof or auxiliary statement was seen by that worker before freezing.'
human=[]
for p,loc,scope in [
    ('inputs/TOME_I_A/stacks/algebra.tex','1035–1145','Localization definitions, universal property and complete proof; injectivity for regular denominators; nonzero localization lemma.'),
    ('inputs/TOME_I_A/stacks/schemes.tex','600–690;2140–2187','Affine stalk and structure-sheaf construction; reducedness criterion and complete printed proofs.')]:
    human.append({'path':p,'sha256':sha(BASE/p),'lines_read':loc,'scope':scope,'actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'})
target='inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers/meromorphic/VOL_III_D_SCHEMES_papers_meromorphic.tex'
obj={'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root',
     'type':'targeted proof check after independent single-main-statement reconstruction',
     'outcome':'Accepted every feature of the exact arbitrary-local-ring embedded-localization realization; no gap or added hypothesis found.',
     'independent_worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/meromorphic_reproof_isolated',
     'exact_rows':[eid],'proof_record':'records/independent/MEROMORPHIC_ISOLATED_REPROOF.md','proof_sha256':sha(proof),
     'comparison_record':'records/independent/MEROMORPHIC_ISOLATED_ROOT_COMPARISON.md','comparison_sha256':sha(comparison),
     'freeze_receipt_sha256':sha(I/'MEROMORPHIC_ISOLATED_REPROOF_FREEZE.json'),
     'target_reading':{'path':target,'sha256':sha(BASE/target),'lines_read':'18–105','scope':'Definitions and main assertion, complete realization construction and proof. Neighboring support and Cartier material visible to root after the independent freeze.'},
     'human_readings':human,'source_map_sha256':sha(D/'HUMAN_SCHEMES_CORE_ENTRY_MAP.tsv'),
     'metadata_before':before,'historical_proofs_hashes_verdicts_unchanged':True,
     'whole_entry_tier':'d, unchanged','human_expert_review':'none recorded','formal_certificate':'none',
     'printed_admission':False,'strict_progress_review_movement':False,
     'exposure_boundary':'Initial main statement and definitions only. Named human Stacks reads afterward. Filename-only human-directory inventory disclosed no target argument. All actual content exposure and times frozen with proof; root comparison is source-aware.'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
write(D/'ADJUDICATIONS.tsv',fa,adj);write(R/'INVENTORY.tsv',fi,inv)
print(json.dumps({'accepted_rows':1,'receipt_sha256':sha(out),'proof_sha256':sha(proof),'comparison_sha256':sha(comparison)},indent=2))
