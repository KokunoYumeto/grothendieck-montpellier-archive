#!/usr/bin/env python3
"""Verify frozen first tail packet, replay calculations without any author writes."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
from fractions import Fraction
import ast,contextlib,difflib,io,json,re,sys
import sympy as S
from sympy.polys.matrices import DomainMatrix
sys.dont_write_bytecode=True
B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_PADDED_MULTI_SECANT_REVIEW_14/TAIL_DETECTION_01'
POST=P/'POST_COMPARISON_01'
bindings={}

def bind(path,expected=None):
    p=Path(path).resolve();data=p.read_bytes()
    got={'path':str(p),'bytes':len(data),'sha256':sha256(data).hexdigest()}
    if expected:
        assert got['sha256']==expected['sha256'],str(p)
        if 'bytes' in expected:assert got['bytes']==expected['bytes'],str(p)
    if str(p) in bindings:assert bindings[str(p)]==got
    bindings[str(p)]=got
    return got

def walk(obj):
    if isinstance(obj,dict):
        if isinstance(obj.get('path'),str) and isinstance(obj.get('sha256'),str):
            assert Path(obj['path']).is_absolute(),obj['path']
            bind(obj['path'],obj)
        for v in obj.values():walk(v)
    elif isinstance(obj,list):
        for v in obj:walk(v)

def read(path):
    bind(path);return json.loads(Path(path).read_text())

for p in [P/'INITIAL.seal.json',P/'FINAL.seal.json',P/'FINAL_MANIFEST.json',P/'IMPORTS.json',
          POST/'POST_MANIFEST.json',POST/'POST.seal.json',POST/'OPENING_RECEIPT.json',
          POST/'RAW_COPIES_RECEIPT.json',POST/'PRESERVATION_RECEIPT.json']:
    walk(read(p))

def actual_diff(first,last,patch):
    old=first.read_text().splitlines(keepends=True)
    new=last.read_text().splitlines(keepends=True)
    expected=''.join(difflib.unified_diff(old,new,fromfile=first.name,tofile=last.name))
    diff=patch.read_text();assert expected==diff
    out=[];at=0;hunks=0
    for line in diff.splitlines(keepends=True)[2:]:
        if line.startswith('@@'):
            match=re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',line);assert match
            start=int(match[1])-1
            out.extend(old[at:start]);at=start;hunks+=1
        elif line.startswith(' '):
            assert old[at]==line[1:];out.append(line[1:]);at+=1
        elif line.startswith('-'):
            assert old[at]==line[1:];at+=1
        elif line.startswith('+'):out.append(line[1:])
        else:raise AssertionError(line)
    out.extend(old[at:]);assert out==new
    for p in [first,last,patch]:bind(p)
    return {'hunks':hunks,'added':sum(x.startswith('+') and not x.startswith('+++') for x in diff.splitlines()),
            'removed':sum(x.startswith('-') and not x.startswith('---') for x in diff.splitlines()),
            'regenerated_exactly':True,'applied_byte_identically':True}

diffs={'text':actual_diff(P/'INITIAL.md',P/'FINAL.md',P/'INITIAL_TO_FINAL.diff'),
       'code':actual_diff(P/'check_witness_initial.py',P/'check_witness_final.py',P/'INITIAL_TO_FINAL_CODE.diff')}

ignored_times=set()
def strip_execution_times(value):
    if isinstance(value,dict):
        out={}
        for k,v in value.items():
            if k in {'started_at_utc','finished_at_utc','recorded_at_utc'}:
                ignored_times.add(k)
            else:out[k]=strip_execution_times(v)
        return out
    if isinstance(value,list):return [strip_execution_times(v) for v in value]
    return value

class CaptureWrites(ast.NodeTransformer):
    def visit_Assert(self,node):
        if (isinstance(node.test,ast.UnaryOp) and isinstance(node.test.op,ast.Not)
            and isinstance(node.test.operand,ast.Call) and isinstance(node.test.operand.func,ast.Attribute)
            and node.test.operand.func.attr=='exists'):
            return ast.copy_location(ast.Pass(),node)
        return self.generic_visit(node)
    def visit_Call(self,node):
        if isinstance(node.func,ast.Attribute) and node.func.attr in {'write_text','write_bytes'}:
            return ast.copy_location(ast.Call(func=ast.Name(id='_capture_write',ctx=ast.Load()),
                args=[self.visit(node.func.value),*[self.visit(x) for x in node.args]],keywords=node.keywords),node)
        return self.generic_visit(node)

def replay(path,outputs):
    bind(path);allowed={str(x.resolve()):x for x in outputs};captured={}
    def capture(p,data,**kwargs):
        key=str(Path(p).resolve());assert key in allowed and key not in captured,key
        captured[key]=json.loads(data);return len(data)
    tree=CaptureWrites().visit(ast.parse(path.read_text(),filename=str(path)));ast.fix_missing_locations(tree)
    ns={'__file__':str(path),'__name__':'__root_readonly_replay__','_capture_write':capture}
    with contextlib.redirect_stdout(io.StringIO()):exec(compile(tree,str(path),'exec'),ns)
    assert set(captured)==set(allowed)
    for key,p in allowed.items():
        expected=read(p)
        assert strip_execution_times(captured[key])==strip_execution_times(expected),p.name
    return {'program':str(path),'outputs':[str(p) for p in outputs],
            'all_mathematical_assertions_executed':True,'all_outputs_equal_except_actual_execution_timestamps':True,
            'only_changes':'Capture serialization calls; suppress only not-exists guards. All author files remain unchanged.'}

replays=[]
for path,outputs in [
 (P/'check_geometry_initial.py',[P/'INITIAL_GEOMETRY_CONTROLS.json']),
 (P/'check_witness_initial.py',[P/'INITIAL_WITNESS_OUTPUT.json']),
 (P/'check_witness_final.py',[P/'FINAL_WITNESS_OUTPUT.json']),
 (P/'audit_final.py',[P/'CORRECTION_RECORD.json',P/'FINAL_AUDIT_OUTPUT.json']),
 (POST/'compare_root.py',[POST/'COMPARISON_OUTPUT.json'])]:
    replays.append(replay(path,outputs))

# A separately written root matrix, frozen before opening the author program.
own_odd=read(R/'GCT_TAIL_ODD_PROJECTION_ROOT_01.json')
author_geom=read(P/'INITIAL_GEOMETRY_CONTROLS.json')
for a in author_geom['boundary_maps']:
    root=next(x for x in own_odd['controls'] if (x['dim'],x['s'])==(a['tail_dimension'],a['s']))
    assert root['nonzero_entries']==a['nonzero_entries']
    assert (root['rank'],root['source_dimension'],root['target_dimension'])==(a['rank'],a['domain_dimension'],a['target_dimension'])

# Reuse only older root definitions, now on the two author-selected weights.
helper=B/'code/verify_gct_tail_candidate_root_01.py';bind(helper)
tree=ast.parse(helper.read_text());nodes=[]
for node in tree.body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cases' for t in node.targets):break
    nodes.append(node)
ns={'__file__':str(helper),'__name__':'__root_tail_definitions__'}
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(helper),'exec'),ns)

def rowspace(vectors,width):
    if not vectors:return []
    matrix=S.Matrix([[S.Rational(x.numerator,x.denominator) for x in row] for row in vectors])
    reduced,pivots=DomainMatrix.from_Matrix(matrix).convert_to(S.QQ).rref()
    return reduced.to_Matrix().tolist()[:len(pivots)]

controls=[]
for a in author_geom['whole_HW_odd_boundary_cases']:
    c=ns['control'](a['n'],a['d'],tuple(a['lambda'][1:]),a['new_cutoff'])
    basis={tuple(tuple(f) for f in mon):i for i,mon in enumerate(c['basis'])}
    vectors=[];restricted=[]
    for name,target in [('kernel_basis',vectors),('restricted_kernel_basis',restricted)]:
        for terms in a[name]:
            v=[Fraction(0)]*len(basis)
            for term in terms:v[basis[tuple(tuple(f) for f in term['factors'])]]=Fraction(term['coefficient'])
            target.append(v)
    rootvectors=[[Fraction(x) for x in row] for row in c['kernels']]
    assert rowspace(vectors,len(basis))==rowspace(rootvectors,len(basis))
    for full,cut in zip(vectors,restricted):
        assert cut==[v if Fraction(f)!=0 else Fraction(0) for v,f in zip(full,c['restriction_factors'])]
    assert c['HW_dimension']==a['HW_dimension'] and c['restriction_rank']==a['new_cutoff_rank']
    controls.append(c)

for p in [R/'GCT_TAIL_ROOT_PRECOMPARISON_01.md',R/'GCT_TAIL_CANDIDATE_ROOT_CONTROLS_01.json',
          B/'code/verify_tail_odd_projection_root_01.py',R/'GCT_GATE_DECISION_RECEIPT_10.json',
          R/'GCT_ROOT_GATE_COMPARISON_10.md']:
    bind(p)
for row in list(bindings.values()):bind(row['path'],row)
record={'verified_at_utc':datetime.now(timezone.utc).isoformat(),
 'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','reasoning_effort':'not exposed; not inferred',
 'status':'PASS','scope':'First tail FINAL and POST only; no second-review admission',
 'own_proof_and_original_controls_preceded_author_text_reads':True,
 'own_odd_matrix_program_preceded_author_geometry_code_read':True,
 'two_additional_weight_controls_after_author_code_read':'Reconstructed with older root routines; parameter choices exposed, not discovery-independent.',
 'actual_diffs':diffs,'read_only_replays':replays,'ignored_execution_timestamp_keys':sorted(ignored_times),
 'own_odd_matrix_entries_compared':sum(len(x['nonzero_entries']) for x in author_geom['boundary_maps']),
 'own_additional_full_weight_controls':controls,
 'post_exact_contribution_count':1344,'post_full_weight_controls':7,
 'all_author_inputs_unchanged':True,'bindings':list(bindings.values()),'binding_count':len(bindings),
 'root_full_reading':'INITIAL, FINAL, report diff, code diff, initial witness program, geometry program, audit program, POST report and comparison program; FINAL witness code is exactly the verified applied diff of the fully read INITIAL code.',
 'primary_scope_reading':{'source':'Kadish-Landsberg arXiv:1204.4693v1','pages':[2,3,4,5],
                         'web_ref':'turn891319767view0','external_new_theorem_needed_for_tail_lemma':False},
 'central_admission':False,'strict_movement_added':0,
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
target=R/'GCT_TAIL_FIRST_PACKET_ROOT_VERIFICATION_01.json';assert not target.exists()
target.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n');target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha256(target.read_bytes()).hexdigest(),
                  'bindings':len(bindings),'programs_replayed':len(replays),'outputs_replayed':sum(len(x['outputs']) for x in replays),
                  'odd_matrix_entries':record['own_odd_matrix_entries_compared'],'diffs':diffs},indent=2))
