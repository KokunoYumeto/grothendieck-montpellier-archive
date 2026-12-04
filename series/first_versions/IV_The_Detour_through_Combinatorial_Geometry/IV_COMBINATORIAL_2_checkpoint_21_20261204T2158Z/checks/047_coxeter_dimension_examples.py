"""Independent exact checks for the expository calculations in unit 047.

No imported author checker is executed. Catalogue replay verifies rational
implications conditional on the catalogue's geometric rows and coverage.
It does not prove those inputs, run Lean, or replay the unavailable bulk
finite-volume matrix.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import hashlib
import json
import math
import sympy as s

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT / 'external_sources/maps_047/repo'
RECORDS = []


def record(name, condition, **detail):
    assert condition, name
    RECORDS.append({'id': name, 'status': 'PASS', **detail})


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def catalogue():
    directory = REPO / 'results/existing_proof_arithmetic15_energy_master01_20261118'
    cat = json.loads((directory / 'catalogue.json').read_text())
    witness = json.loads((REPO / 'repro/lp_dimension_bounds/disjoint_supports.json').read_text())
    candidate = json.loads((directory / 'candidate.json').read_text())
    branches = cat['branches']
    assert len({b['key'] for b in branches}) == len(branches) == 917
    assert set(witness['classes']) == {b['key'] for b in branches}
    hash_checks = {}
    for name in ['catalogue.json', 'candidate.json', 'verified.json']:
        value = digest(directory / name)
        assert value == witness['sha256'][name]
        hash_checks[name] = value
    counts = Counter()
    details = []
    equal_optimum = 0
    agree = 0
    for index, b in enumerate(branches):
        key = b['key']
        slots = [v['key'] for v in b['slots']]
        assert len(slots) == len(set(slots))
        rows = {r['key']: r for r in b['rows']}
        assert len(rows) == len(b['rows'])
        for r in rows.values():
            assert r['support'] and len(r['support']) == len(set(r['support']))
            assert set(r['support']) <= set(slots)
            assert r['theorem'] in cat['premises']
        choice = witness['classes'][key]
        domain = 'compact' if b['dimension'] >= 18 else 'arithmetic'
        if b['exit']:
            assert choice == {'local_exclusion': b['exit']['theorem']}
            assert b['exit']['theorem'] in cat['premises']
            counts[domain + '_excluded'] += 1
            details.append({'key': key, 'dimension': b['dimension'],
                            'kind': 'external local exclusion',
                            'premise': b['exit']['theorem']})
            continue
        chosen = choice['selected_rows']
        assert len(chosen) == len(set(chosen))
        used = [v for k in chosen for v in rows[k]['support']]
        total = sum((Q(rows[k]['lower']) for k in chosen), Q(0))
        assert len(used) == len(set(used)) and total >= 1
        assert total == Q(choice['total'])
        # A fresh finite-set dynamic program, retaining the best value for
        # each exact union of selected supports. Every state is independently
        # generated; no saved potentials or search result are read.
        state = {frozenset(): (Q(0), ())}
        for rowkey, r in rows.items():
            support = frozenset(r['support'])
            nxt = dict(state)
            for occupied, (value, selection) in state.items():
                if occupied.isdisjoint(support):
                    union = occupied | support
                    trial = value + Q(r['lower'])
                    if union not in nxt or trial > nxt[union][0]:
                        nxt[union] = (trial, selection + (rowkey,))
            state = nxt
        optimum, optimizer = max(state.values(), key=lambda p: p[0])
        assert optimum >= total >= 1
        equal_optimum += optimum == 1
        original = {r['key'] for j, r in enumerate(b['rows'])
                    if Q(candidate['values'][f'b{index}.weight{j}']) == 1}
        assert all(Q(candidate['values'][f'b{index}.weight{j}']) in (0, 1)
                   for j in range(len(b['rows'])))
        agree += original == set(chosen)
        counts[domain + '_norm'] += 1
        details.append({'key': key, 'dimension': b['dimension'],
                        'kind': 'exact disjoint support', 'selected': chosen,
                        'sum': str(total), 'independent_optimum': str(optimum),
                        'independent_optimizer': optimizer})
    expected = {'compact_norm': 678, 'compact_excluded': 151,
                'arithmetic_norm': 72, 'arithmetic_excluded': 16}
    record('catalogue_all_917', dict(counts) == expected,
           counts=dict(counts), source_hashes=hash_checks,
           scope='Data implication and exact class labels, not geometric completeness')
    record('disjoint_support_dynamic_program', equal_optimum == 69 and agree == 742,
           norm_classes=750, optimum_exactly_one=equal_optimum,
           agreements_with_original_boolean_dual=agree,
           class_details=details)


def finite_and_ideal():
    a0, a1, upper = s.symbols('a0 a1 U')
    rhs = upper - 1653*a0 - 377*a1 + s.Rational(377,2)*(3*a0+2*a1-2) + s.Rational(2175,2)*a0
    record('restricted_minimax_identity', s.expand(rhs-(upper-377)) == 0,
           forest_rank=2*17+24, constant_pairs=math.comb(58,2),
           intrinsic_pair_sum=str(2*Q(227,2)+150))
    products_checked = 0
    example = None
    for length in range(1,5):
        for ranks in product(range(1,5), repeat=length):
            h = [1]
            for rank in ranks:
                out = [0]*(len(h)+rank)
                for j, value in enumerate(h):
                    for k in range(rank+1):
                        out[j+k] += value
                h = out
            R = sum(ranks); V = math.prod(r+1 for r in ranks)
            G = sum(value*min(j,R-j) for j,value in enumerate(h))
            K = Q(5*G-R*V,2)
            expectation = sum((Q(value,V)*abs(2*j-R) for j,value in enumerate(h)),Q(0))
            assert K/V == Q(3*R,4)-Q(5,4)*expectation
            if ranks == (1,2):
                example = {'ranks': ranks, 'h': h, 'V': V, 'G': G,
                           'K': str(K), 'E_abs_Y': str(expectation)}
            products_checked += 1
    record('ideal_product_budget', True, products=products_checked, worked_example=example)
    central_count = 0
    for A in range(1,13):
        for rank in range(1,9):
            actual = defaultdict(Q)
            for x in range(-A+1,A,2):
                for y in range(-rank,rank+1,2):
                    actual[x+y] += Q(1,A*(rank+1))
            predicted = defaultdict(Q)
            weights = []
            for ell in range(min(A,rank+1)):
                width = A+rank-2*ell
                omega = Q(width,A*(rank+1));weights.append(omega)
                for x in range(-width+1,width,2):
                    predicted[x] += omega/width
            assert sum(weights) == 1 and actual == predicted
            central_count += 1
    record('positive_central_interval_convolution', True, cases=central_count)
    costs = [Q(5),Q(25,4),Q(411,64)]
    deletion = [Q(1),Q(1,16),Q(1,4)]
    first=[];second=[]
    for labels in combinations_with_replacement(range(3),3):
        C=Q(11,2)+sum((costs[i] for i in labels),Q(0))
        indicator=Q(2,13)*math.prod(deletion[i] for i in labels)
        first.append(Q(331643,13312)-C-indicator/2)
    for i in range(3):
        C=Q(753,62)+costs[i];indicator=Q(2,403)*deletion[i]
        second.append(Q(16549,806)-C-indicator/2)
    record('thirteen_guarded_ideal_rows', len(first)+len(second)==13 and
           min(first)>=Q(939,13312) and min(second)>=Q(50623,25792),
           first_min=str(min(first)),second_min=str(min(second)),
           published_conservative_lower_bounds=['939/13312','50623/25792'])
    record('compact_arithmetic_worked_sums', Q(18,25)+Q(2,7)==Q(176,175)
           and Q(65,100)+Q(9,100)+Q(26,100)==1
           and Q(16,19)+Q(3,19)==1,
           sums=['176/175','1','1'])
    # Three pair supports demonstrate that a fractional packing can be stronger.
    pair_supports=[{0,1},{1,2},{0,2}]
    independent_max=max(sum(Q(2,3) for _ in selection)
                        for k in range(4) for selection in combinations(range(3),k)
                        if all(pair_supports[i].isdisjoint(pair_supports[j])
                               for i,j in combinations(selection,2)))
    capacity=[sum(Q(1,2) for supp in pair_supports if j in supp) for j in range(3)]
    record('fractional_dual_strictly_stronger_example', independent_max==Q(2,3)
           and capacity==[1,1,1] and 3*Q(1,2)*Q(2,3)==1,
           disjoint_max=str(independent_max),fractional_value='1')


def radial_and_tensor():
    t,h=s.symbols('t h',positive=True)
    q=s.Matrix([1,0,0]); n=s.Matrix([t,s.sqrt(1+t*t),0])
    m=s.Matrix([h,t*h/s.sqrt(1+t*t),s.sqrt(1+h*h/(1+t*t))])
    L=s.diag(-1,1,1);p=(q+t*n)/s.sqrt(1+t*t)
    entries=[(n.T*L*n)[0]-1,(m.T*L*m)[0]-1,(n.T*L*m)[0],
             (p.T*L*p)[0]+1,(p.T*L*n)[0],-(p.T*L*m)[0]-h/s.sqrt(1+t*t)]
    record('lorentz_projection_symbolic',all(s.simplify(z)==0 for z in entries),
           identities=len(entries))
    descent=[]
    for initial in [Q(1,3),Q(1),Q(7,3),Q(10)]:
        squared=initial*initial
        for j in range(1,9):
            squared=squared/(1+squared)
            assert squared==initial*initial/(1+j*initial*initial) and j*squared<1
            descent.append(str(squared))
    record('strict_height_descent',True,exact_steps=len(descent))
    u=s.symbols('u0:6');v=s.symbols('v0:6')
    inner=sum(u[i]*v[i] for i in range(6));U=sum(z*z for z in u);V=sum(z*z for z in v)
    A=lambda z,i,j:z[i]*z[j]-s.Rational(i==j,6)
    T=lambda z,i,j,k:z[i]*z[j]*z[k]-(z[i]*int(j==k)+z[j]*int(i==k)+z[k]*int(i==j))/s.Integer(8)
    a_inner=sum(A(u,i,j)*A(v,i,j) for i in range(6) for j in range(6))
    t_inner=sum(T(u,i,j,k)*T(v,i,j,k) for i in range(6) for j in range(6) for k in range(6))
    F=(inner+s.Rational(1,2))**2*(inner-s.Rational(1,4))
    squares=s.Rational(1,16)+s.Rational(3,8)*inner+s.Rational(3,4)*a_inner+t_inner
    remainder=(U+V-2)*(s.Rational(3,8)*inner+s.Rational(1,8))
    record('six_dimensional_universal_tensor_identity',s.expand(F-squares-remainder)==0,
           variables=12,rank_two_entries=36,rank_three_entries=216,
           unit_sphere_remainder='(sum(u_i^2)+sum(v_i^2)-2)*(3*(u.v)/8+1/8)')
    x=s.symbols('x')
    f=(x+s.Rational(1,2))**2*(x-s.Rational(1,4))
    equality_gram=s.ones(4)*(-s.Rational(1,2))+s.eye(4)*s.Rational(3,2)
    record('cubic_bound_and_equality',f.subs(x,1)==s.Rational(27,16)
           and sum(equality_gram)==-2,
           ratio=27,strict_code_bound=26,four_vector_sum_squared='-2')


def cell_and_musin():
    roots=[]
    for i,j in combinations(range(4),2):
        for signs in product([-1,1],repeat=2):
            z=[Q(0)]*4;z[i]=Q(signs[0]);z[j]=Q(signs[1]);roots.append(tuple(z))
    vertices=[]
    for i in range(4):
        for sign in [-1,1]:
            z=[Q(0)]*4;z[i]=Q(sign);vertices.append(tuple(z))
    vertices += [tuple(Q(v,2) for v in signs) for signs in product([-1,1],repeat=4)]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    assert len(roots)==len(vertices)==24
    assert all(dot(v,v)==1 for v in vertices)
    assert all(dot(r,v)<=1 for r in roots for v in vertices)
    incidences=[tuple(i for i,r in enumerate(roots) if dot(r,v)==1) for v in vertices]
    assert all(len(I)==6 for I in incidences)
    assert all(sum(1 for I in incidences if i in I)==6 for i in range(24))
    gram=Counter(-1+dot(roots[i],roots[j]) for i,j in combinations(range(24),2))
    opposites={frozenset((i,j)) for i,j in combinations(range(24),2)
               if all(roots[i][k]==-roots[j][k] for k in range(4))}
    record('regular_ideal_24_cell_coordinates',len(opposites)==12 and gram[Q(0)]==96,
           normals=24,null_vertices=24,opposite_pairs=12,
           gram_pair_counts={str(k):v for k,v in sorted(gram.items())},
           scope='Displayed vertices and incidences, not arbitrary-polytope classification')
    x=s.symbols('x')
    # The normalized Gegenbauer polynomials for S^3 are U_k(x)/(k+1).
    U=[s.Integer(1),2*x]
    for k in range(2,10):U.append(s.expand(2*x*U[-1]-U[-2]))
    P=[v/(k+1) for k,v in enumerate(U)]
    f=s.Rational(1344,25)*x**9-s.Rational(2688,25)*x**7+s.Rational(1764,25)*x**5+s.Rational(2048,125)*x**4-s.Rational(1229,125)*x**3-s.Rational(516,125)*x**2-s.Rational(217,500)*x-s.Rational(2,125)
    expansion=P[0]+2*P[1]+s.Rational(153,25)*P[2]+s.Rational(871,250)*P[3]+s.Rational(128,25)*P[4]+s.Rational(21,20)*P[9]
    record('Musin_positive_kernel_expansion',s.expand(f-expansion)==0,
           f_at_one=str(f.subs(x,1)),coefficients=['1','2','153/25','871/250','128/25','21/20'],
           scope='Polynomial identity only; original antipodal-cap optimization read, not rerun')


if __name__=='__main__':
    catalogue();finite_and_ideal();radial_and_tensor();cell_and_musin()
    out={'unit':'047','method':'Independent exact rational and symbolic calculations',
         'source_file_sha256':digest(Path(__file__)), 'records':RECORDS,
         'all_pass':all(r['status']=='PASS' for r in RECORDS),
         'limits':['No geometric classification or exhaustive bulk finite-volume matrix replay',
                   'No Lean execution','No independent rerun of Musin interval optimization']}
    target=Path(__file__).with_suffix('.json');target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'records':len(RECORDS),'all_pass':True,'output':str(target),
                      'sha256':digest(target)}))
