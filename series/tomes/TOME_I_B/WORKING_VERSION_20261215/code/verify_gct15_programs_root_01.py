#!/usr/bin/env python3
"""Replay fresh-reader programs without writes; compare full data to prior root controls."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from math import comb, prod
import ast
import contextlib
import io
import json
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import GF

sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parents[1]
REC = BASE/'records'
F = REC/'independent/GCT_PADDED_MULTI_SECANT_SECOND_REVIEW_15'
START = datetime.now(timezone.utc).isoformat()
bindings = {}
def bind(path):
    p = Path(path); b = p.read_bytes()
    out = {'path':str(p), 'bytes':len(b), 'sha256':sha256(b).hexdigest()}
    if str(p) in bindings:
        assert bindings[str(p)] == out
    bindings[str(p)] = out
    return out
def load(path):
    bind(path)
    return json.loads(Path(path).read_text())
def canonical(value):
    return json.loads(json.dumps(value))

# Every source program was read in full. Only write_text expressions are
# replaced. The original __file__, computations, main(), and assertions stay.
class CollectWrites(ast.NodeTransformer):
    def __init__(self):
        self.count = 0
    def visit_Expr(self, node):
        c = node.value
        if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and c.func.attr == 'write_text':
            self.count += 1
            return ast.copy_location(ast.Expr(value=ast.Call(func=ast.Name(id='capture_write',ctx=ast.Load()),
                        args=[c.func.value]+c.args, keywords=c.keywords)), node)
        return self.generic_visit(node)

def replay_program(name, expected_writes):
    path = F/'programs'/name
    transformer = CollectWrites()
    tree = transformer.visit(ast.parse(path.read_text(),str(path)))
    ast.fix_missing_locations(tree)
    captured = {}
    def capture_write(path, text, **kwargs):
        path = Path(path)
        assert str(path) not in captured
        if path.suffix == '.json':
            assert json.loads(text) == load(path), str(path)
        else:
            bind(path)
            assert text.encode() == path.read_bytes(), str(path)
        captured[str(path)] = {'bytes':len(text.encode()), 'identical_to_frozen_output':True}
        return len(text)
    ns = {'__file__':str(path), '__name__':'root_read_only_fresh_replay', 'capture_write':capture_write}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(tree,str(path),'exec'),ns)
        ns['main']()
    assert transformer.count == expected_writes and len(captured) == expected_writes
    return {'program':bind(path), 'replay_ast_sha256':sha256(ast.dump(tree).encode()).hexdigest(),
            'write_expressions_replaced':transformer.count, 'outputs':captured,
            'all_original_assertions_executed':True, 'frozen_writer_executed':False}

replays = [replay_program('exact_witnesses.py',2),
           replay_program('independent_controls.py',1),
           replay_program('audit_import_controls.py',2)]

root = load(REC/'GCT_PADDED_DEGREE_FIVE_ROOT_WITNESS_01.json')
fresh = load(F/'outputs/exact_witnesses.json')
root_by_d = {w['witness']['d']:w for w in root['witnesses']}
witness_comparisons = []
for w in fresh:
    rw = root_by_d[w['d']]
    for k in ('m','n','d','mu'):
        assert canonical(w[k]) == rw['witness'][k]
    assert w['lambda'] == rw['witness']['lambda_partition']
    assert Fraction(w['ambient']['value']) == rw['ambient_multiplicity']
    cycle_rows = {tuple(c['cycle_partition']):c for c in w['ambient']['cycle_contributions']}
    term_count = 0
    for rweight in rw['alternant_terms']:
        tails = rweight['alpha'][1:]
        total = Fraction(0)
        for term in rweight['cycle_terms']:
            own = cycle_rows[tuple(term['cycles'])]
            matches = [t for t in own['terms'] if t['tails'] == tails]
            assert len(matches) == 1
            t = matches[0]
            assert int(own['z']) == term['z']
            assert int(t['unsigned_numerator']) == Fraction(term['term'])*term['z']
            assert t['sign'] == rweight['sign']
            assert int(t['signed_numerator']) == int(t['unsigned_numerator'])*t['sign']
            total += Fraction(term['term'])
            term_count += 1
        assert total == rweight['weight_coefficient']
    assert term_count == 24*len(cycle_rows)
    rv = rw['values']
    scalar_map = {'Qm':'Qm','Qn':'Qn','t':'t','b2':'b2','C_star':'C_star',
                  'B_d':'full_degree_bound','B_half':'half_degree_bound','box':'B',
                  'c':'c','u_star':'u_star','S_star':'S_star','M_star':'M_star','H5':'H5','H6':'H6'}
    for fk,rk in scalar_map.items():
        assert w[fk] == rv[rk], (w['d'],fk)
    assert w['Npar']['minimum'] == rv['Npar']
    assert [{'v':x['v'],'value':x['value']} for x in w['Npar']['all']] == rv['Npar_table']
    assert {str(x['q']):x['threshold'] for x in w['H_table']} == rv['H5_table']
    for j, records in w['T'].items():
        for x in records['all']:
            assert x['p']+x['q'] == int(j)-2
            assert x['u']+x['v'] == w['lambda'][int(j)-1]-1
            expected = comb(w['m']+x['p'],x['p'])*comb(5-int(j)+x['u'],x['u'])
            expected += comb(w['m']+x['q'],x['q'])*comb(5-int(j)+x['v'],x['v'])-1
            assert expected == x['value']
        assert records['minimum'] == min(x['value'] for x in records['all']) == rv['T_minimizers'][j][0]
        minimizers = [[x['p'],x['q'],x['u'],x['v']] for x in records['minimizers']]
        assert min(minimizers) == rv['T_minimizers'][j][1:]
    assert all(w['checks'].values()) and all(rw['predicates'].values())
    witness_comparisons.append({'d':w['d'], 'exact_signed_cycle_contributions_equal':term_count,
                               'full_Npar_table_equal':len(w['Npar']['all']),
                               'all_T_table_values_recomputed':sum(len(x['all']) for x in w['T'].values()),
                               'H5_options_equal':len(w['H_table']),
                               'fresh_predicates_replayed':len(w['checks']),
                               'root_predicates_replayed_in_prior_record':len(rw['predicates']),
                               'ambient_multiplicity':rw['ambient_multiplicity'],
                               'permanent_multiplicity_computed':False})
assert sum(x['exact_signed_cycle_contributions_equal'] for x in witness_comparisons) == 5568

root_controls = load(REC/'GCT15_INITIAL_ROOT_CONTROLS_01.json')
fresh_controls = load(F/'outputs/independent_controls.json')
root_program = BASE/'code/verify_gct15_initial_root_controls_01.py'
tree = ast.parse(root_program.read_text(),str(root_program))
nodes = [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name == 'rref_kernel']
assert len(nodes)==1
ns = {'Fraction':Fraction}
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(root_program),'exec'),ns)
rank_and_kernel = ns['rref_kernel']
bind(root_program)

def compare_kernel(rc,fc,negative=False):
    n = rc['n']
    assert (n,rc['d'],rc['lambda_partition']) == (fc['n'],fc['d'],fc['lambda'])
    rb = [tuple(tuple(f) for f in mon) for mon in rc['basis']]
    fb = [tuple(sorted((n-sum(t),*t) for t in mon)) for mon in fc['basis']]
    assert len(rb)==len(set(rb))==len(fb)==len(set(fb))
    assert set(rb)==set(fb)
    index={m:i for i,m in enumerate(fb)}
    perm=[index[m] for m in rb]
    rv=[[Fraction(x) for x in v] for v in rc['kernels']]
    fv=[[Fraction(v[i]) for i in perm] for v in fc['kernel_columns']]
    rr,rann=rank_and_kernel(rv,len(rb))
    fr,fann=rank_and_kernel(fv,len(rb))
    assert rr==fr==rc['highest_weight_dimension']==fc['multiplicity'] and rann==fann
    assert rc['raising_rank']==fc['raising_rank']
    if not negative:
        assert rc['s']==fc['s']
        assert rc['restriction_rank']==fc['restriction_rank']==rr
        factors={row:Fraction(c) for row,c in zip(fc['kept_rows'],fc['pullback_factors'])}
        reordered=[factors.get(i,Fraction(0)) for i in perm]
        assert reordered==[Fraction(c) for c in rc['restriction_coefficients']]
        assert len(rc['forbidden_indices'])==fc['removed_weight_rows']
    else:
        assert rc['s']==fc['tested_smaller_s']==1
        assert rc['restriction_rank']==fc['smaller_restriction_rank']==0
    return {'n':n,'d':rc['d'],'lambda':rc['lambda_partition'],
            'same_entire_kernel_space_after_basis_identification':True,
            'kernel_dimension':rr,'root_method':'Fraction row elimination',
            'fresh_method':'SymPy DomainMatrix nullspace and modular rank',
            'pairing_coefficients_equal':not negative, 'negative_control':negative}

kernel_comparisons=[compare_kernel(r,f) for r,f in zip(root_controls['support_controls'],fresh_controls['highest_weight_controls'])]
assert len(kernel_comparisons)==5
kernel_comparisons.append(compare_kernel(root_controls['negative_control'],fresh_controls['lambda_second_part_countercontrol'],True))

def determinant_fraction(matrix):
    a=[[Fraction(x) for x in row] for row in matrix]
    result=Fraction(1)
    for k in range(len(a)):
        p=next((i for i in range(k,len(a)) if a[i][k]),None)
        if p is None:return Fraction(0)
        if p!=k:a[p],a[k]=a[k],a[p];result=-result
        pivot=a[k][k];result*=pivot
        for i in range(k+1,len(a)):
            multiplier=a[i][k]/pivot
            for j in range(k+1,len(a)):
                a[i][j]-=multiplier*a[k][j]
            a[i][k]=0
    return result

for case in fresh_controls['matrix_controls']['integer_cases']:
    expected=case['x0']**(len(case['matrix'])-case['s'])*sum(prod(x) for x in case['forms'])
    assert determinant_fraction(case['matrix'])==case['bareiss']==case['formula']==expected
assert len(fresh_controls['matrix_controls']['integer_cases'])==64

secant_comparisons=[]
for case in fresh_controls['secant_evaluation_controls']:
    p=case['prime']; rows=[]
    for sample in case['samples']:
        point=[0]*6
        for a,b in sample['factors']:
            values=[a[0]*b[0],a[1]*b[1],a[2]*b[2],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0],a[1]*b[2]+a[2]*b[1]]
            point=[(x+y)%p for x,y in zip(point,values)]
        assert point==sample['point']
        row=[prod(pow(x,e,p) for x,e in zip(point,m))%p for m in case['monomials']]
        assert row==sample['evaluation_row']
        rows.append(row)
    rank=DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(GF(p)).rank()
    assert rank==case['rank']==case['dimension']
    secant_comparisons.append({'degree':case['degree'],'branches':case['branches'],'prime':p,
                              'rank':rank,'rows':len(rows),'all_point_and_evaluation_coordinates_recomputed':True,
                              'root_rank_method':'SymPy DomainMatrix over GF(1009)',
                              'fresh_rank_method':'own incremental modular elimination'})

for item in list(bindings.values()):assert bind(item['path'])==item
record={'status':'PASS','started_at_utc':START,'verified_at_utc':datetime.now(timezone.utc).isoformat(),
        'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','effort':'non exposé ; aucune inférence',
        'exposure':'Root read fresh INITIAL in full and wrote its Fraction kernel controls before opening fresh programs or their JSON; root had already supplied the candidate and knew first-reader proofs. This record is an explicitly targeted comparison.',
        'read_only_replays':replays,'full_witness_comparisons':witness_comparisons,
        'kernel_comparisons':kernel_comparisons,'integer_determinants_recomputed_by_fraction_elimination':64,
        'symbolic_determinants_fully_replayed':2,'secant_evaluation_comparisons':secant_comparisons,
        'canonical_map_weighted_adjoint_controls_fully_replayed':3,
        'finite_controls_prove_uniform_theorem':False,'central_admission':False,
        'distinct_binding_count':len(bindings),'bindings':sorted(bindings.values(),key=lambda x:x['path']),
        'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
target=REC/'GCT15_PROGRAMS_ROOT_VERIFICATION_01.json'
assert not target.exists()
target.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
target.chmod(0o444)
print(json.dumps({'status':record['status'],'record':bind(target),'bindings':record['distinct_binding_count'],
                  'exact_terms':5568,'kernel_spaces':6,'integer_determinants':64},ensure_ascii=False,indent=2))
