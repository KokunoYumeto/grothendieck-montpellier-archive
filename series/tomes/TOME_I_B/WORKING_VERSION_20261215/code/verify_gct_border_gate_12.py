#!/usr/bin/env python3
"""Root final binding after full even-border proofs, POST reading and exact replay."""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re,tarfile
B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_EVEN_BORDER_SECOND_REVIEW_17_POST_01'
RAW=Path('/workspace/scratch/318630248380/work/gct_even_border_second_review_17/post17')
bindings={};started=datetime.now(timezone.utc).isoformat()
helper=B/'code/verify_gct_border_first_packet_root_01.py'
functions=[n for n in ast.parse(helper.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in {'bind','load','walk','lines','check_diff'}]
exec(compile(ast.Module(body=functions,type_ignores=[]),str(helper),'exec'),globals())
second=load(R/'GCT_BORDER_SECOND_PACKET_ROOT_VERIFICATION_01.json','73a702478976f761dd735cdf6ab661291d0f0a0fb47a98e5f4a58daf347171d3')
assert second['distinct_verified_artifacts']==536;walk(second)
seal=load(P/'POST_FREEZE.json','e32b04b22c86c3a6a787df8aeae8ce4419f6beac98ef604e782ff5534201be80');walk(seal)
assert seal['total_files']==20
names={'POST_FREEZE.json'}
for row in seal['files']:
 p=Path(row['path']);assert p.parent==P and not p.stat().st_mode&0o222;names.add(p.name)
assert len(names)==20 and not (P/'POST_FREEZE.json').stat().st_mode&0o222
for line in bind(P/'SHA256SUMS').decode().splitlines():
 h,n=line.split('  ',1);assert Path(n).name==n;bind(P/n,h)
walk(load(P/'SOURCE_BINDINGS.json'))
walk(load(P/'OPENING_RECEIPT.json'))
walk(load(P/'MATERIAL_RESULTS.json'))
walk(load(R/'GCT_BORDER_SECOND_POST_ROOT_FREEZE_CHECK_01.json','881353c656c2e03a4527e307473943ff5115343fcd89a8ff92a153d3ac11265a'))
archive=RAW/'POST17.tar';bind(archive,'04c36bc9846f00a25d072acad5baae9b8f86129a7de5e80a37b829c06e61792b')
with tarfile.open(archive) as tar:
 assert set(tar.getnames())==names
 for name in names:assert tar.extractfile(name).read()==bind(P/name)
original=bind(P/'MATHEMATICAL_RESULTS.json','c77399edd6ad7ab62f39626f08ee3f6eb7512af589978f78ee3f63a133cae71d')
replayed=R/'replays/GCT_BORDER_SECOND_POST_ROOT_MATHEMATICAL_01.json'
assert original==bind(replayed);replayed.chmod(0o444)
validator=R/'replays/GCT_BORDER_SECOND_POST_ROOT_VALIDATOR_01.json'
v=load(validator,'af66339d8f6127216e7f353ea0a24b515090d017751defb2c86ada7605164295')
assert v['all_checks_passed'] and v['check_count']==556 and all(x['passed'] for x in v['checks'])
assert v['replay'] is None;validator.chmod(0o444);walk(v)
mathematics=json.loads(original)
assert mathematics['all_assertions_passed']
assert mathematics['whole_joint_kernels']['weight_spaces']==283
assert mathematics['whole_HW_spaces']['distinct_controls']==18
assert len(mathematics['block_moment_normalizations']['all_129_normalizations'])==129
ar=mathematics['witness_and_characters'];a=ar['own_fresh_ambient_calculation'];w=ar['own_fresh_all_filters']
assert a['multiplicity']==17948594672198410475317
assert len(ar['all_1344_three_way_comparisons'])==1344
assert all(ar['first_39_predicates'].values()) and all(ar['root_34_predicates'].values())
diff_record=load(P/'DIFF_VALIDATION.json');walk(diff_record);diffs=[]
for row in diff_record['comparisons']:
 result=check_diff(Path(row['before']['path']),Path(row['after']['path']),Path(row['actual_diff']['path']))
 assert all(result[k]==row[k] for k in ['hunks','added','removed']);diffs.append(result)
comparison=R/'GCT_ROOT_GATE_COMPARISON_12.md';text=bind(comparison).decode();assert '$' not in text
assert not any(ord(c)<32 and c not in '\n\t' for c in text)
stack=[];delimiters={'inline':0,'display':0}
for m in re.finditer(r'(?<!\\)\\([()\[\]])',text):
 c=m[1]
 if c in '([':assert not stack;stack.append(c);delimiters['inline' if c=='(' else 'display']+=1
 else:assert stack and stack.pop()==('(' if c==')' else '[')
assert not stack
for name in ['GCT_GATE_DECISION_RECEIPT_11.json','PICARD_CURVES_GATE_DECISION_RECEIPT_01.json','PICARD_HIGHER_GATE_DECISION_RECEIPT_01.json','PICARD_QFACTORIAL_GATE_DECISION_RECEIPT_01.json']:bind(R/name)
bind(Path(__file__));bind(helper)
for row in list(bindings.values()):bind(row['path'],row['sha256'],row['bytes'])
result={'started_at_utc':started,'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS','gate_ready_for_root_decision':True,'central_admission':False,
 'distinct_binding_count':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
 'root_read_scope':'Full first proof and six mathematical programs with declared corrected copies previously read. Full second FINAL and actual changes previously read. Full second POST report, differences, sources, exposure log and its mathematical comparison, material audit and validator now read. Truncated report sections7-9 reread separately. New cross-text diffs regenerated/applied exactly; no claim of visually reading every diff line. Large JSON parsed and exact spaces reconstructed, not prose-read.',
 'two_second_FINAL_math_replays_byte_exact':True,'second_POST_mathematical_replay_bytes':len(original),
 'second_POST_mathematical_replay_sha256':hashlib.sha256(original).hexdigest(),
 'second_POST_validator_checks':556,'whole_joint_weight_spaces':283,'whole_HW_controls':18,
 'all_1344_terms_compared':True,'normalization_comparisons':129,'actual_new_diffs':diffs,
 'witness':{k:w[k] for k in ['m','n','d','lambda','mu']},'ambient_multiplicity':a['multiplicity'],
 'H5':787,'H_tail':487,'H_border':484,'permanent_multiplicity':'unknown',
 'uniform_proof':'For s>=2 and K=2s+2 the complete translation kernel consists of a0^(d-2) Sym^K W if n>=K and d>=2, and is zero otherwise. Only full highest-weight type (nd-K,K,0,0) can lose one copy. The combined rho+ threshold and strict witness add one necessary filter.',
 'qualified_independence':'Three reconstructions share older TAIL and human imports. New root preproof precedes first BORDER proof/code; second INITIAL/FINAL precede first BORDER and new root proof/code. Statements, witness and prior histories were exposed and retained. s1 classification checked by second author only after exposure.',
 'source_limitations':'Human seed certificate not rerun; existing actual primary scopes preserved. KL unqualified sufficiency excluded. Index/escape corrections not movement. No human referee or Lean certificate.',
 'latex_delimiters':delimiters,'old_gels_unchanged':True,'one_strict_movement_if_admitted':True}
out=R/'GCT_BORDER_ROOT_FINAL_VERIFICATION_12.json';assert not out.exists()
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444)
print(json.dumps({'status':'PASS','bindings':len(bindings),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'comparison_sha256':hashlib.sha256(comparison.read_bytes()).hexdigest(),'diffs':diffs},ensure_ascii=False))
