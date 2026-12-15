#!/usr/bin/env python3
"""Re-execute GCT15 POST with all serialization captured in memory."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import ast,contextlib,io,json,sys,zipfile
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1];R=B/'records'
F=R/'independent/GCT_PADDED_MULTI_SECANT_SECOND_REVIEW_15';P=F/'POST_01'
bindings={}
def bind(p):
    p=Path(p);b=p.read_bytes();r={'path':str(p),'bytes':len(b),'sha256':sha256(b).hexdigest()}
    if str(p) in bindings:assert bindings[str(p)]==r
    bindings[str(p)]=r;return r
def check(p,x):
    r=bind(p);assert r['sha256']==x['sha256'],str(p)
    if 'bytes' in x:assert r['bytes']==x['bytes']
def load(p):bind(p);return json.loads(p.read_text())
freeze=load(P/'POST_FREEZE_RECEIPT.json')
for name,key in [('POST.md','post_sha256'),('ERRATA_TO_FINAL.md','errata_sha256'),
                 ('POST_OPENING_RECEIPT.json','opening_receipt_sha256'),('POST_MANIFEST.json','manifest_sha256'),('POST_FROZEN.zip','archive_sha256')]:
    assert bind(P/name)['sha256']==freeze[key]
assert freeze['post_sha256']=='04ed97dd976164102d155b8a61fc4446210e744c29c8533bda82534ff6e43870'
assert freeze['manifest_sha256']=='ac7b130f75e11c8502b8c845b0762d8a3adccd42ad4414c647759a50af94ad62'
manifest=load(P/'POST_MANIFEST.json')
for x in manifest['files']:check(P/x['path'],x)
with zipfile.ZipFile(P/'POST_FROZEN.zip') as z:
    assert z.testzip() is None
    assert set(z.namelist())=={x['path'] for x in manifest['files']}|{'POST_MANIFEST.json'}
    for name in z.namelist():assert z.read(name)==(P/name).read_bytes()
source=load(P/'POST_SOURCE_RECEIPTS.json')
expected={x['path']:x for x in source['files']}
for x in expected.values():
    check(Path(x['path']),x);check(Path(x['raw_copy']),x)
human=load(P/'POST_HUMAN_RECHECKS.json')
for x in human['sources']:
    assert bind(x['human_primary_file'])['sha256']==x['sha256']
    assert bind(x['raw_excerpt'])['sha256']==x['raw_excerpt_sha256']

path=P/'compare_post.py';tree=ast.parse(path.read_text(),str(path))
body=[];removed=[]
for node in tree.body:
    if isinstance(node,ast.FunctionDef) and node.name in ('output','capture'):
        removed.append(node.name);continue
    if isinstance(node,ast.Expr) and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Attribute) and node.value.func.attr=='mkdir':continue
    body.append(node)
assert set(removed)=={'output','capture'}
module=ast.Module(body=body,type_ignores=[]);captured={}
volatile={'started_at_utc','finished_at_utc','checked_at_utc','verified_at_utc','compared_at_utc','replayed_at_utc','started_utc','completed_utc','snapshot_utc'}
def stable(x):
    x=json.loads(json.dumps(x))
    if isinstance(x,dict):return {k:stable(v) for k,v in x.items() if k not in volatile}
    if isinstance(x,list):return [stable(v) for v in x]
    return x
ns={'__file__':str(path),'__name__':'root_post_read_only'}
def output(name,data):
    assert name not in captured
    assert stable(data)==stable(load(P/name)),name
    captured[name]=True
def capture(p):
    p=Path(p);assert str(p) in expected,str(p)
    check(p,expected[str(p)])
    # The historical snapshot metadata is retained as data, not asserted anew.
    ns['READS'][str(p.relative_to(B))]=expected[str(p)]
    return p.read_bytes()
ns.update(output=output,capture=capture)
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(module,str(path),'exec'),ns);ns['main']()
assert len(ns['READS'])==len(expected)==61
summary=load(P/'COMPARISON_SUMMARY.json')
assert summary['all_three_way_signed_terms']==5568
assert summary['kernel_space_comparisons']==9 and summary['variable_tau_matrix_comparisons']==6
for x in list(bindings.values()):check(Path(x['path']),x)
result={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'non exposé',
        'report_and_errata_fully_read':True,'comparator_fully_read':True,
        'replay_ast_sha256':sha256(ast.dump(module).encode()).hexdigest(),
        'only_serializers_and_source_copy_writers_replaced':True,
        'raw_mkdir_skipped':True,'all_mathematical_nodes_and_assertions_executed':True,
        'matched_post_outputs':sorted(captured),'volatile_timestamp_keys_ignored':sorted(volatile),
        'archive_crc_and_every_member_equal':True,'summary':summary,
        'differences_accounted_for':['Ikenmeyer literal composition scalar corrected without invalidating propagation',
          'CIM exact title corrected against original first page',
          'Negative-case pairing comparison flag means skipped, not unequal',
          'Kernel bases differ by normalization but complete spaces agree',
          'Branch edge signs are related by exact diagonal conjugacy'],
        'central_admission':False,'distinct_binding_count':len(bindings),
        'bindings':sorted(bindings.values(),key=lambda x:x['path']),
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
target=R/'GCT15_POST_ROOT_VERIFICATION_01.json';assert not target.exists()
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
print(json.dumps({'status':'PASS','record':bind(target),'bindings':result['distinct_binding_count'],'outputs':len(captured)},ensure_ascii=False,indent=2))
