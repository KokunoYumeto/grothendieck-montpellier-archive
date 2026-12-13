#!/usr/bin/env python3
"""Record root acceptance of the frozen independent main-statement proof."""
from pathlib import Path
import csv, datetime, hashlib, json
R=Path(__file__).resolve().parents[1]; D=R/'records'; I=D/'independent'
BASE=R.parents[1]
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:
        q=csv.DictReader(f,delimiter='\t');return q.fieldnames,list(q)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        q=csv.DictWriter(f,fieldnames=fields,delimiter='\t');q.writeheader();q.writerows(rows)
out=I/'HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json'
supplement=D/'APPROVED_HENSELIAN_A_ISOLATED_HUMAN_SUPPLEMENT.json'
assert not out.exists() and not supplement.exists()
proof=I/'HENSELIAN_A_ISOLATED_REPROOF.md'
assert sha(proof)=='094c1891ba7243a14f26a1c0f37f64e4a133b66583ff5869545fde60c4f6eaba'
assert sha(I/'HENSELIAN_A_STATEMENT_ONLY_PACKET.md')=='1752e9667fce26668f5ece3580086e990c1d838db7f1c46f0647e4d0ee40cc2f'
assert sha(I/'HENSELIAN_A_ISOLATED_STRUCTURAL_STRESS_TEST.md')=='bdca9c6c63c01c399e66a448d955762fb11e45a47c704bb9150b675bc1d40552'
fa,adj=read(D/'ADJUDICATIONS.tsv');fi,inv=read(R/'INVENTORY.tsv');ii={x['row_id']:x for x in inv}
ids=[x['row_id'] for x in adj if x['row_id'].endswith(':theorem-noetherian-henselian-comparison')]
assert len(ids)==4
changes=[]
for a in adj:
    if a['row_id'] not in ids:continue
    x=ii[a['row_id']]
    changes.append({'row_id':a['row_id'],'before_remaining_admission_work':a['remaining_admission_work'],
                    'before_credit':a['credited_to'],'before_human_source_placement':a['human_source_placement'],
                    'before_inventory_checks':x['checks']})
    a['remaining_admission_work']='The exact main-statement-only reconstruction requirement is satisfied by the isolated frozen proof and post-freeze root comparison HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json. Whole-volume provenance, final attribution, written proof and printed admission remain pending. Other auxiliary labels and the separate counterexample retain their own checks.'
    a['credited_to']+=' Independent alternative geometric reconstruction: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/henselian_a_reproof_isolated. Human inputs additionally include Chow\'s lemma (Stacks 0202), proper-image descent (03GN), the parameter theorem (00KQ), proper henselian sections (0A0C), torsion approximation (03SA), and Haine–Holzschuh–Wolf Definition1.9 and Corollaries2.31,2.34. Same-worker structural stress test additionally uses Stein factorization (03GX) and the finite-algebra idempotent criterion (09XI). Exact readers and limits in the frozen proofs and root comparison. Existing Grothendieck, Pippi, Nagata and other credits remain.'
    a['human_source_placement']+=' Alternative independent proof components recorded in APPROVED_HENSELIAN_A_ISOLATED_HUMAN_SUPPLEMENT.json; whole-entry access tier unchanged.'
    x['credited_to']=a['credited_to']
    x['checks']+=' Independent re-proof frozen 2026-12-10T03:31:47Z and source-aware post-freeze root comparison: records/independent/HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json. Filename-only exposure is precisely recorded; no target-proof content was seen before the freeze.'

human=[
 ('inputs/TOME_I_A/stacks/limits.tex','3071–3134','Chow finite-type lemma 0202, full displayed statement/proof and nearby refinements; upstream Noetherian proof read separately by independent worker'),
 ('inputs/TOME_I_A/stacks/morphisms.tex','10054–10081','Proper-image descent 03GN, full statement and proof'),
 ('inputs/TOME_I_A/stacks/algebra.tex','14521–14603','Local parameter/dimension proposition 00KQ, complete statement and proof'),
 ('inputs/TOME_I_A/stacks/etale-cohomology.tex','18168–18213;12216–12276','Proper henselian set comparison 0A0C and preceding connectedness proof; torsion approximation 03SA and full printed proof'),
 ('inputs/TOME_I_A/library/HaineHolzschuhWolf2024/content/background.tex','50–105','Definition1.9 with torsion-lisse convention and closure remark'),
 ('inputs/TOME_I_A/library/HaineHolzschuhWolf2024/content/classical_basechange_to_nonabelian_basechange.tex','518–568','Corollaries2.31,2.34 and Notation2.33, complete printed statements/proofs')
]
readings=[{'path':p,'sha256':sha(BASE/p),'lines_read':lines,'scope':scope,'actual_reader':WHO} for p,lines,scope in human]
targets=[
 ('inputs/TOME_I_A/volumes/VOL_III_D_SCHEMES/VOL_III_D_SCHEMES_papers_stage2/papers/henselian/VOL_III_D_SCHEMES_papers_henselian.tex','85–141;380–540','Full current main statement, definitions, local-curve and horizontal-properness arguments, complete main spaces proof and closed-point criterion'),
 ('inputs/TOME_I_A/field/hexagon/2612.00026v2/grothendiecks_henselian_comparison_question.tex','274–294;347–489','Earlier abelian proper-comparison proof, local-curve and horizontal-properness proof, main abelian proof and closed-point criterion; not the full stronger current source')
]
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
obj={'checked_at':now,'who':WHO,'type':'targeted proof check after strict independent re-proof',
     'outcome':'Accepted full exact main-statement packet; no added hypothesis or unresolved gap found.',
     'independent_worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/henselian_a_reproof_isolated',
     'proof_record':'records/independent/HENSELIAN_A_ISOLATED_REPROOF.md','proof_sha256':sha(proof),
     'comparison_record':'records/independent/HENSELIAN_A_ISOLATED_ROOT_COMPARISON.md','comparison_sha256':sha(I/'HENSELIAN_A_ISOLATED_ROOT_COMPARISON.md'),
     'freeze_sha256':sha(I/'HENSELIAN_A_ISOLATED_REPROOF_FREEZE.json'),
     'stress_test_sha256':sha(I/'HENSELIAN_A_ISOLATED_STRUCTURAL_STRESS_TEST.md'),
     'stress_test_receipt_sha256':sha(I/'HENSELIAN_A_ISOLATED_STRUCTURAL_STRESS_TEST_FREEZE.json'),
     'control_receipt_sha256':sha(D/'HENSELIAN_A_CLOPEN_CONTROL.json'),
     'exact_rows':ids,'human_readings':readings,
     'web_numbering_check':{'url':'https://arxiv.org/pdf/2304.00938v2','refs':['turn995857081view1','turn695657808view2','turn695657808view3']},
     'target_readings':[{'path':p,'sha256':sha(BASE/p),'lines_read':lines,'scope':scope} for p,lines,scope in targets],
     'source_variant_binding_sha256':sha(D/'HENSELIAN_A_VARIANT_BINDINGS.tsv'),
     'metadata_changes':changes,'historical_proof_hashes_and_verdicts_unchanged':True,
     'printed_admission':False,'strict_progress_review_movement':False,
     'independence_boundary':'Filename/title-only exposure, no target construction or proof content before the independent freeze; complete exposure log frozen with proof. Root comparison is source-aware.'}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
supp={'recorded_at':now,'who':WHO,'exact_rows':ids,'human_readings':readings,
      'accepted_reproof_receipt':'records/independent/HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
      'accepted_reproof_receipt_sha256':sha(out),'whole_entry_tiers_unchanged':True,
      'additional_human_source_keys':'Stacks0202; Stacks03GN; Stacks00KQ; Stacks0A0C; Stacks03SA; HHW2024; Stacks03GX; Stacks09XI',
      'actual_readers':'Root readings itemized; independent worker original and stress-test readings itemized in the frozen records. No transfer of a reading claim between readers.',
      'strict_progress_review_movement':False,'printed_admission':False}
supplement.write_text(json.dumps(supp,ensure_ascii=False,indent=2)+'\n')
write(D/'ADJUDICATIONS.tsv',fa,adj);write(R/'INVENTORY.tsv',fi,inv)
print(json.dumps({'accepted_main_occurrences':len(ids),'receipt_sha256':sha(out),'supplement_sha256':sha(supplement)},indent=2))
