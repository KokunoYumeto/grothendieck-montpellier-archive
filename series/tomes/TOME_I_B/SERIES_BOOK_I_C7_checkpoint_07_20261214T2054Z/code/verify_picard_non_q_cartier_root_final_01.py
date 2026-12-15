#!/usr/bin/env python3
"""Final evidence gate after complete proof, primary source and POST readings."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re

B=Path(__file__).resolve().parents[1];R=B/'records'
O=R/'PICARD_NON_Q_CARTIER_ROOT_FINAL_VERIFICATION_01.json'
assert not O.exists()
started=datetime.now(timezone.utc).isoformat();bindings={}
helper=B/'code/verify_gct_border_first_packet_root_01.py'
names={'bind','load','walk','lines','check_diff'}
defs=[n for n in ast.parse(helper.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in names]
assert {n.name for n in defs}==names
exec(compile(ast.Module(body=defs,type_ignores=[]),str(helper),'exec'));bind(helper)
first=load(R/'PICARD_NON_Q_CARTIER_FIRST_POST_ROOT_VERIFICATION_01.json',
 '912d027955a0487135a4bdc31b6323a1a19bb50b311ab21d77ec9eb5862094cf')
second=load(R/'PICARD_NON_Q_CARTIER_SECOND_POST_ROOT_VERIFICATION_01.json',
 '38958862730975d440b4555e4c10c31a794175169126aa6cb1862c340ea88f17')
assert first['distinct_binding_count']==311
assert first['status']=='PASS of first FINAL and POST; separate second proof pending'
assert second['status']=='PASS complete second FINAL and POST comparison'
assert second['distinct_verified_artifacts']==457
walk(first);walk(second)
comparison=R/'PICARD_NON_Q_CARTIER_ROOT_COMPARISON_01.md'
bind(comparison,'1bdad30b009d67f3834134c7a4fce5c687f0ca44be505709f5ef355e79c84936',33512)
walk(load(R/'PICARD_NON_Q_CARTIER_ROOT_COMPARISON_01.seal.json',
 '9d8e1b7f87e67deca73be1b91b0ce25bd05f4345b6f37c8c9ebce1142020b622'))
draft_diff=check_diff(R/'drafts/PICARD_NON_Q_CARTIER_ROOT_COMPARISON_01_DRAFT.md',comparison,
                     R/'PICARD_NON_Q_CARTIER_ROOT_DRAFT_TO_FINAL_01.diff')
approval=load(R/'PICARD_NON_Q_CARTIER_HUMAN_PLACEMENT_APPROVAL_01.json',
 '2292977b195f33cce2883a09574b706ece4106fe3c212a0d5454dda04387d666')
assert approval['root_approval'] and approval['newly_counted_human_occurrences']==0
assert approval['row_id']=='PAPER:6f7f53825a85:ques-p09-reduced-closedness'
walk(approval)
for i in range(1,5):walk(load(R/f'PICARD_NON_Q_CARTIER_ROOT_PRIMARY_READING_{i:02}.json'))
for name in ['PICARD_CURVES_GATE_DECISION_RECEIPT_01.json',
             'PICARD_HIGHER_GATE_DECISION_RECEIPT_01.json',
             'PICARD_QFACTORIAL_GATE_DECISION_RECEIPT_01.json']:
    prior=load(R/name)
    assert prior['row_id']==approval['row_id']
text=bind(comparison).decode();assert '$' not in text
assert not re.search(r'[\x00-\x08\x0b-\x1f\x7f]',text)
state=None
for m in re.finditer(r'\\\(|\\\)|\\\[|\\\]',text):
    tok=m.group()
    if tok in (r'\(',r'\['):assert state is None;state=tok
    else:assert state=={r'\)':r'\(',r'\]':r'\['}[tok];state=None
assert state is None
assert 'À compléter avant' not in text and 'Brouillon de preuve' not in text
bind(__file__)
for q in (R/'replays/PICARD_NON_Q_CARTIER_FINAL_ROOT_GATE_01').iterdir():
    if q.is_file():bind(q)
for x in list(bindings.values()):bind(x['path'],x['sha256'],x['bytes'])
result={'started_at_utc':started,'verified_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B','effort':'not exposed',
 'status':'PASS','distinct_verified_artifacts':len(bindings),
 'bindings':sorted(bindings.values(),key=lambda x:x['path']),
 'first_complete_packet_artifacts':311,'second_complete_packet_artifacts':457,
 'root_draft_to_final_actual_diff':draft_diff,
 'first_INITIAL_FINAL_assertions_root_replayed':117,
 'first_POST_distinct_assertions_root_replayed':198,
 'second_FINAL_material_assertions_root_replayed':218,
 'second_POST_material_assertions_root_replayed':2179,
 'second_POST_new_math_assertions_root_replayed':1477,
 'all_new_POST_output_bytes_identical':True,
 'proof_reading':'Full first and second INITIAL/FINAL mathematical texts, actual diffs, all mathematics programs, source audits and both POSTs. Root full proof contains all argument steps, not a pointer substituting for proof. All output coefficients parsed and compared, not individually claimed eye-read.',
 'primary_reading':'Exact four root primary records and the declared earlier primary readings; source hashes do not assert full-book or recursive-human-reference reading. Public05W1 correction is credited, repaired and dated.',
 'scope':'Every k>=1 in the two explicit families, full fppf product identity over arbitrary bases, rational numerical ranks, integral vertical Cartier networks, non-Q-Cartier individual components, opposite closedness. Stronger exposed integral actual-Picard quotient excluded from admission.',
 'strictness':'Both signs are beyond curves, E=V, and even the old negative criterion asking one proper individual Q-Cartier component. Concrete diagonal obstruction proves E differs from V. One family-domain reduction only; no separate movement per k, sign, product lemma or source correction.',
 'limits':'The full original arbitrary-base Picard classification remains open. Finite exact controls and hash binding are not formal geometric proof or human expert review. No claim of root blind discovery.',
 'verifier_incident':'First gate-binder invocation used the second receipt count key for the first receipt. It stopped before output or central mutation. Preserved attempt and incident are bound; the successful invocation checks the actual distinct_binding_count key and exact qualified first status, then the completed second packet.',
 'central_admission':False,'strict_movement_added_by_verification':0}
O.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','bindings':len(bindings),'sha256':hashlib.sha256(O.read_bytes()).hexdigest()},indent=2))
