#!/usr/bin/env python3
"""Bind the complete FINAL06 reading, byte-exact replay and root comparison."""
from pathlib import Path
from datetime import datetime, timezone
import ast
import difflib
import hashlib
import json
import re

B=Path(__file__).resolve().parents[1]
R=B/'records'
P=R/'independent/PICARD_NON_Q_CARTIER_SECOND_REVIEW_06'
O=R/'PICARD_NON_Q_CARTIER_SECOND_FINAL_ROOT_VERIFICATION_01.json'
assert not O.exists()
started=datetime.now(timezone.utc).isoformat()
bindings={}
helper=B/'code/verify_gct_border_first_packet_root_01.py'
tree=ast.parse(helper.read_text())
names={'bind','load','walk','lines','check_diff'}
defs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
assert {n.name for n in defs}==names
exec(compile(ast.Module(body=defs,type_ignores=[]),str(helper),'exec'))
bind(helper)

for name in ['INITIAL_FREEZE.json','FINAL_FREEZE.json']:
    seal=load(P/name)
    for item in seal['payload']:
        bind(P/item['name'],item['sha256'],item['bytes'])
    item=seal['manifest'];bind(P/item['name'],item['sha256'],item.get('bytes'))
    for n in seal['readonly_files']:
        assert (P/n).stat().st_mode&0o222==0
        bind(P/n)
for n in ['INITIAL_SHA256SUMS','FINAL_SHA256SUMS']:
    for row in bind(P/n).decode().splitlines():
        h,name=row.split(maxsplit=1);bind(P/name.lstrip('*'),h)

sources=load(P/'SOURCE_BINDINGS.json');walk(sources)
for item in sources['local_sources']:
    raw=bind(item['path'],item['sha256'],item['bytes']).splitlines(keepends=True)
    for excerpt in item['excerpts']:
        assert bind(excerpt['path'],excerpt['sha256'],excerpt['bytes']) == b''.join(raw[excerpt['first_line']-1:excerpt['last_line']])
for n in ['FINAL_MATERIAL_VERIFICATION.json','OPENING_RECEIPT.json','HUMAN_AUDIT_OPENING.json']:
    walk(load(P/n))
text_diff=check_diff(P/'INITIAL.md',P/'FINAL.md',P/'INITIAL_TO_FINAL.diff')
code_diff=check_diff(P/'INITIAL_CHECKS.py',P/'FINAL_CHECKS.py',P/'INITIAL_TO_FINAL_CODE.diff')

replay=load(R/'replays/PICARD_NON_Q_CARTIER_SECOND_ROOT_01/MATERIAL_VERIFICATION.json',
            '765fb905ade6450fea8b112862804a7a1a7edb9a66d72c4fae318723c1198d21')
assert replay['status']=='PASS' and replay['assertions']==218
walk(replay)
for item in replay['replays']:
    original=P/(item['phase']+'_CALCULATIONS.json')
    assert bind(item['path'],item['sha256'],item['bytes'])==bind(original)
for folder in [R/'replays/PICARD_NON_Q_CARTIER_SECOND_ROOT_01',
    Path('/workspace/scratch/318630248380/work/picard_non_q_cartier_second_review_06/root_final_replay_01')]:
    for p in sorted(folder.rglob('*')):
        if p.is_file():bind(p)

for n in ['PICARD_NON_Q_CARTIER_SECOND_INITIAL_ROOT_FREEZE_CHECK_01.json',
          'PICARD_NON_Q_CARTIER_SECOND_FINAL_ROOT_FREEZE_CHECK_01.json',
          'PICARD_NON_Q_CARTIER_SECOND_ROOT_CROSSCHECK_01.json',
          'PICARD_NON_Q_CARTIER_ROOT_PRIMARY_READING_01.json',
          'PICARD_NON_Q_CARTIER_ROOT_PRIMARY_READING_02.json',
          'PICARD_NON_Q_CARTIER_ROOT_PRIMARY_READING_03.json',
          'PICARD_NON_Q_CARTIER_FIRST_POST_ROOT_VERIFICATION_01.json']:
    walk(load(R/n))
bind(B/'code/compare_picard_non_q_cartier_second_root_01.py')
cross=load(R/'PICARD_NON_Q_CARTIER_SECOND_ROOT_CROSSCHECK_01.json',
           '717ed133be59d4814e85e34b6034a3689cfdff49903a26044d1f121dad449cc9')
assert cross['status']=='PASS' and cross['all_incidence_entries_reconstructed_and_compared']==1926
assert len(cross['all_12_families'])==12
bind(__file__)
for item in list(bindings.values()):bind(item['path'],item['sha256'],item['bytes'])
record={
 'started_at_utc':started,'verified_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B','effort':'not exposed',
 'status':'PASS complete second FINAL06; separate POST06 still required before admission',
 'distinct_verified_artifacts':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
 'actual_text_diff':text_diff,'actual_code_diff':code_diff,
 'actual_material_verifier_replayed':True,'material_assertions':218,
 'both_mathematics_outputs_byte_identical':True,
 'all_12_common_families_compared':True,'all_incidence_entries_compared':1926,
 'reading':'Complete FINAL06; complete actual INITIAL-FINAL diff read in successive chunks after a first truncated view; entire INITIAL mathematics code and entire code diff, material verifier, FINAL builder, sources audit and exposure. Primary theorem scopes retained in separate exact reading records. No wholesale reading claim for every source-bound book.',
 'proof_agreement':'The functorial product decomposition holds on arbitrary bases by the open equalizer. Explicit etale Picard models yield the actual-Picard restriction kernel. The global vertical-divisor exact sequence proves all integral Cartier networks and non-Q-Cartier individual components for every k>=1. The first local node proof agrees. Both families have rational numerical defect2 and opposite closedness.',
 'scope_difference':'Second FINAL proves rational numerical ranks and integral vertical Cartier networks. It does not independently identify the stronger actual-Picard quotient Z[i] from first05 before exposure; no such claim is used in the proposed admission.',
 'corrections':'Projection wording and analytic-uniformization notation corrected visibly in FINAL. First06 primary capture did not reach the public05W1 diagram comment; the agent has declared a separate derived POST correction in progress. The valid open-diagonal theorem and root corrected argument are already checked, but the POST has not yet been reviewed.',
 'root_verifier_incident':'First metadata-binder attempt assumed the optional size field in the INITIAL manifest. It stopped before any receipt; the old attempt and incident are retained. The mandatory SHA256 and actual file size are both bound in this successful version. Mathematical replays and original files were unaffected.',
 'central_admission':False,'strict_movement_added':0,
}
O.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':record['status'],'bindings':len(bindings),
                  'sha256':hashlib.sha256(O.read_bytes()).hexdigest()},indent=2))
