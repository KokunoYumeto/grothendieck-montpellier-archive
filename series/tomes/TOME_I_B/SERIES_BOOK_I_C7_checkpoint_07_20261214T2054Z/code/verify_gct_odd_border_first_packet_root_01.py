#!/usr/bin/env python3
"""Finalize the first odd-border audit; independent second proof still required."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re
B=Path(__file__).resolve().parents[1];R=B/'records';P=R/'independent/GCT_TAIL_K2S3_RESEARCH_18';Q=P/'POST_COMPARISON_01'
bindings={};started=datetime.now(timezone.utc).isoformat()
helper=B/'code/verify_gct_border_first_packet_root_01.py'
functions=[n for n in ast.parse(helper.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in {'bind','load','walk','lines','check_diff'}]
exec(compile(ast.Module(body=functions,type_ignores=[]),str(helper),'exec'),globals())
for name,h in [('INITIAL.seal.json','379bc726f225419307e71700daa4563b06bc51af0810c9abdfff81978eaf9297'),('FINAL.seal.json','63e7a6fc0aa5eb4e254a00ead9b1771b92082406adba1cddab0c1899edd32324'),('FINAL_FREEZE_RECEIPT.json','ce487edf20d507daf4f857706435bf619fb9206f179427ae4248eb2a6f072912'),('FINAL_MANIFEST.json','5860497a905855e92db8240fe7abf1059aa95830a99167412bf789a9c6b89a1e'),('POST_COMPARISON_01/POST.seal.json','7ef288147af05eff0bf61fb22c00238431d835a83c29ecec88c409dc1d1e3cd3'),('POST_COMPARISON_01/POST_FREEZE_RECEIPT.json','c9444c819f693b38790c6945f5150fab849582b620ffef4813d817e73d83680e'),('POST_COMPARISON_01/POST_MANIFEST.json','fb4a12f6114ae4931445019146463fdd0d6da08121665b838613e1b2d3aed2c7')]:walk(load(P/name,h))
for folder in [P,Q]:
 for p in sorted(folder.iterdir()):
  if p.is_file():
   assert not p.stat().st_mode&0o222,p
   raw=bind(p)
   if p.suffix=='.json':walk(json.loads(raw))
foundation=load(R/'GCT_BORDER_ROOT_FINAL_VERIFICATION_12.json','aa0dc7ff57f0026c56cae987cdf79f67585dabb5abd9e25f9231d8117d6e7451');walk(foundation)
for name,h in [('GCT_ODD_BORDER_ROOT_PRECOMPARISON_01.md','1b3fb983fd00015ff78fb3eec2f85b31aab1d8e67e10619133a1ed487d6c5347'),('GCT_ODD_BORDER_ROOT_CONTROLS_01.json','70cfc3d8f98bb5b291cb85aa92365be6f304481df1af7e4b0d573bcf158f0fce'),('GCT_ODD_BORDER_FIRST_FREEZE_ROOT_CHECK_01.json','91f491a659e3460a18eb448c9c6eed8bb381dd3fc080b1daba41f6d12bf14c15'),('GCT_ODD_BORDER_FIRST_ROOT_CROSSCHECK_01.json','69fd70ae78d8b5f4c4efd9c9dee63e40ed5c70e5ed98d1302a8fea5c4225b151'),('GCT_ODD_BORDER_FIRST_POST_ROOT_FREEZE_CHECK_01.json','3b9a9a2ccf3faa491fc96addaee0e2026c62519f666e52c277a7a8542bbdc9ad')]:
 raw=bind(R/name,h)
 if name.endswith('.json'):walk(json.loads(raw))
first=load(R/'GCT_ODD_BORDER_FIRST_PACKET_ROOT_REPLAY_01.json','b21d27edc8711259fc9a5348e79aff8be05b8aff46da21469e690a2da1c93784');walk(first)
post=load(R/'GCT_ODD_BORDER_FIRST_POST_ROOT_REPLAY_01.json','74b03148e63134fbfb71c4c61ca9f6553aade8791477e9dbf8bc2c11cb32957d');walk(post)
assert first['status']=='PASS' and post['status']=='PASS'
def norm(x):
 if isinstance(x,dict):return {k:norm(v) for k,v in x.items() if k not in {'started_at_utc','finished_at_utc'}}
 if isinstance(x,list):return [norm(v) for v in x]
 return x
for row in post['replays']:
 assert norm(load(row['original_output']['path']))==norm(load(row['replay_output']['path']))
assert len(post['replays'])==2
changes=check_diff(P/'INITIAL.md',P/'FINAL.md',P/'INITIAL_TO_FINAL.diff')
assert (changes['hunks'],changes['added'],changes['removed'])==(3,205,9)
a=bind(P/'INITIAL.md').decode();b=bind(P/'FINAL.md').decode()
assert a[a.index('## 2.'):a.index('## 11.')]==b[b.index('## 2.'):b.index('## 11.')]
assert a[a.index('## Annexe A'):]==b[b.index('## Annexe A'):]
counters=load(Q/'EXPLICIT_COUNTERLINES_OUTPUT.json')
assert [x['number_of_nonzero_monomials'] for x in counters['explicit_counterline_comparisons']]==[31,44]
assert [x['explicit_vector_equals_root_line_times'] for x in counters['explicit_counterline_comparisons']]==['6864','4']
witness=load(R/'GCT_ODD_BORDER_ROOT_CONTROLS_01.json');assert all(witness['checks'].values())
assert witness['ambient_multiplicity']==18579710288860733649565
for name in ['replay_gct_odd_border_first_packet_root_01.py','replay_gct_odd_border_first_post_root_01.py','compare_gct_odd_border_first_root_controls_01.py','verify_gct_odd_border_root_controls_01.py']:bind(B/'code'/name)
bind(Path(__file__));bind(helper)
for row in list(bindings.values()):bind(row['path'],row['sha256'],row['bytes'])
result={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS of first odd-border packet and POST; separate second reconstruction pending','central_admission':False,'strict_movement_added':0,'distinct_binding_count':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),'actual_initial_final_diff':changes,'entire_initial_proof_and_44_term_annex_unchanged':True,'four_first_math_programs_replayed':True,'two_POST_math_programs_replayed':True,'all_nonclock_replay_fields_equal':True,'root_original_control_count':10,'whole_first_HW_cross_comparisons':9,'all_1344_contributions_compared':True,'explicit_counterline_scales':{'hook_31_terms':'6864','quartic_44_terms':'4'},'witness':witness['witness'],'ambient_multiplicity':witness['ambient_multiplicity'],'permanent_multiplicity':'unknown','qualified_root_reading':'Full INITIAL with annexe read before full new FINAL audit sections11-15; now entire real INITIAL-FINAL diff read, regenerated and reapplied, unchanged sections2-10 and annexe byte-compared. Full four mathematical programs, FINAL sources and exposure already read. Full POST report read; both POST comparison programs now fully read and replayed. Large JSON controls compared programmatically; no visual reading of every JSON line claimed. Root preproof declares statement and proposed cubic route exposure before first code/proof.','scope':'Uniform cubic reduction for s>=2,K=2s+3 yields full HW injectivity if lambda4>0. No finer cubic classification admitted. Next even-border counterexample only s2. Independent second proof required before admission.','source_qualification':'Bound earlier primary imports retain actual reading scopes; seed certificate not replayed, Iarrobino visual limits retained, KL unqualified sufficiency excluded.'}
p=R/'GCT_ODD_BORDER_FIRST_PACKET_ROOT_VERIFICATION_01.json';assert not p.exists();p.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');p.chmod(0o444)
print(json.dumps({'status':result['status'],'bindings':len(bindings),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'diff':changes}))
