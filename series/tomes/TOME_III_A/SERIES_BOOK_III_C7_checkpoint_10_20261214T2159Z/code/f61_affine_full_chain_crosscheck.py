#!/usr/bin/env python3
"""Source-aware check of all affine certificates using 42-edge chain matrices.

GPT-6 Astra (OpenAI), ChatGPT Pro mode;
SERIES_BOOK_III_C5 / TOME_III_A / root.

The fresh worker code has been read. This is a separate implementation and
library route, not a second blind reconstruction. It imports only root's own
previous 42-edge implementation, not the worker's Schreier implementation.
"""
import datetime, hashlib, importlib.util, json, pathlib, re, sys
import sympy as sp

A = pathlib.Path(__file__).resolve().parents[1]
P = A/'records/C5_workers/a_fresh/f61/monograph_proposal'
F = A/'records/C5_workers/a_fresh/f61'
ROOT_HELPER = A/'code/f61_cayley_chain_crosscheck.py'
spec = importlib.util.spec_from_file_location('root_full_chain', ROOT_HELPER)
root = importlib.util.module_from_spec(spec)
spec.loader.exec_module(root)
START = datetime.datetime.now(datetime.timezone.utc).isoformat()
checks = 0
def check(ok, name):
    global checks
    checks += 1
    if not ok: raise AssertionError(name)
def digest(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

text = (P/'ORDER_NINE_SECTION_PROPOSAL.tex').read_text()
check(digest(P/'ORDER_NINE_SECTION_PROPOSAL.tex') ==
      '1a7dcac1bee23a2c1e17ac089d004bc8d87f75baca0b1c926f31e3870521b3af',
      'sealed printed input')
table = text.split(r'\caption{The twenty-two Schreier generators')[1].split(r'\end{longtable}')[0]
words = {}
for match in re.finditer(r'(\d+) & \\\(([^)]*)\\\)', table):
    i, s = int(match[1]), match[2]
    tokens = re.findall(r'([xy])(?:\^\{(-?\d+)\})?', s)
    rebuilt = ''.join(v+(r'^{'+e+'}' if e else '') for v,e in tokens)
    check(rebuilt == s, 'complete printed word parse')
    word = []
    for symbol, exponent in tokens:
        e = int(exponent or '1')
        word += [(1 if symbol == 'x' else 2)*(1 if e >= 0 else -1)]*abs(e)
    words[i] = word
check(set(words) == set(range(22)), 'all printed basis words')
columns = []
for i in range(22):
    v, end = root.chain(words[i])
    check(end == (0,0), 'basis loop closes')
    columns.append(v)
C = sp.Matrix.hstack(*columns)
check(C.shape == (42,22) and C.rank() == 22, 'full cycle column rank')
# Recover the 22 coordinates by an exact left inverse, without the worker's
# spanning-tree or edge-reading implementation.
pivot_rows = C.T.rref()[1]
square = C[list(pivot_rows),:]
check(abs(square.det()) == 1, 'coordinate recovery is unimodular')
projection = sp.zeros(22,42)
for j, row in enumerate(pivot_rows): projection[:,row] = square.inv()[:,j]
check(projection*C == sp.eye(22), 'exact left inverse')

weights, determinant, tree = root.subgroup_character()
w = []
for state, letter in root.edges:
    sheet = ((1,4,2)[state[1]]*state[0]) % 7
    w.append(weights[root.small_index[sheet,letter]])
w = sp.Matrix([w])
expected_u = [3,-1,0,0,0,0,1,0,0,1,2,0,-1,-3,1,0,-1,0,-2,0,1,2]
check(list(w*C) == expected_u, 'independent 14-edge normalization gives all 22 periods')
check(abs(determinant) == 1, 'independent period equations unimodular')
alpha = root.substitution_matrix('alpha')
tau = root.substitution_matrix('beta')
check(alpha**2 == sp.eye(42) and tau**3 == sp.eye(42), 'full chain substitutions')
exponent = sp.Matrix([[int(letter == i) for _,letter in root.edges] for i in (1,2)])
def shift(a,b=0): return root.left_permutation((a%7,b%3))
def powword(word,n): return (word if n >= 0 else root.reverse(word))*abs(n)
def scalar(word):
    v,end = root.chain(word)
    check(end == (0,0), 'constant affine word closes')
    return v
sigma_images = {1:[2],2:[1]}
tau_images = {1:[2],2:[-2,-1]}
tau2_images = {1:[-2,-1],2:[1]}
x,y,z,comm = [1],[2],[-2,-1],[1,2,-1,-2]
data = json.loads((F/'AFFINE_CONGRUENCE_CERTIFICATES.json').read_text())
gammas = [0,1,2,2,1,0]
reports = []
negatives = []
for a, cert in enumerate(data['certificates']):
    ca = powword(comm,a)
    e_two_full = shift(-a)*alpha*C+C
    e_three_full = shift(4*a)*(tau**2)*C+shift(6*a)*tau*C+C
    e_d_full = shift(1+a)*C-shift(1+a,1)*C+C
    check(C*projection*e_two_full == e_two_full, 'two-cycle coefficient lies in cycle space')
    check(C*projection*e_three_full == e_three_full, 'hexagon coefficient lies in cycle space')
    check(C*projection*e_d_full == e_d_full, 'winding coefficient lies in cycle space')
    E = (projection*e_two_full).col_join(projection*e_three_full).col_join(exponent*C)
    two = scalar(root.replace(ca,sigma_images)+ca)
    def three(n):
        return scalar(root.replace(ca,tau2_images)+powword(z,3*n)+
                      root.replace(ca,tau_images)+powword(y,3*n)+ca+powword(x,3*n))
    def winding_constant(n):
        return scalar([2,-1]+ca+powword(x,1+6*n)+root.reverse(ca)+
                      powword(y,-1-6*n)+ca)
    triple0,triple1 = three(0),three(1)
    b0 = (-projection*two).col_join(-projection*triple0).col_join(sp.zeros(2,1))
    bprime = sp.zeros(22,1).col_join(-projection*(triple1-triple0)).col_join(sp.zeros(2,1))
    h0 = int((w*winding_constant(0))[0])
    hslope = int((w*(winding_constant(1)-winding_constant(0)))[0])
    H = w*e_d_full
    M = E.row_join(-bprime).row_join(-b0)
    target = H.row_join(sp.Matrix([[hslope-6,h0-3*gammas[a]]]))
    L,W = sp.Matrix([cert['L']]),sp.Matrix([cert['W']])
    check(M.shape == (46,24), 'complete affine matrix dimensions')
    check(all(v.q == 1 for v in M), 'matrix entries are integral')
    check(target == L*M+9*W, 'exact six-way integer certificate')
    check(h0 == cert['h_constant_0'] and hslope == cert['h_n_slope'],
          'printed constant and multiplier coefficient')
    # These are finite sign/assembly controls. Affineness for every profinite
    # parameter follows from the proof's closed peripheral-power identity.
    for n in (-2,2):
        check(three(n) == triple0+n*(triple1-triple0), 'hexagon power assembly')
        check(int((w*winding_constant(n))[0]) == h0+n*hslope, 'winding power assembly')
    bad = target.copy();bad[0,23] += 3
    check(bad != L*M+9*W, 'changed character rejected')
    negatives.append({'a':a,'change':'add three to the character constant','rejected':True})
    reports.append(dict(a=a,matrix_shape=list(M.shape),exact_integer_identity=True,
                        constant=h0,multiplier_slope=hslope,
                        matrix=[list(map(int,M.row(i))) for i in range(M.rows)],
                        target=list(map(int,target))))

check(int((w*scalar([]))[0]) == 0, 'identity parameter has winding zero')
output = pathlib.Path(sys.argv[1])
check(not output.exists(), 'new immutable output')
result = dict(identity='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root',
    started_at_utc=START,completed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    route='42-edge integer chain operators, exact SymPy left inverse, independent 14-edge period equations',
    exposure='Source-aware: full worker derivation and code read before this check. No new blind reconstruction credit.',
    imported_implementation=str(ROOT_HELPER),imported_implementation_sha256=digest(ROOT_HELPER),
    imported_worker_code=False,code_sha256=digest(__file__),
    basis_source_sha256=digest(P/'ORDER_NINE_SECTION_PROPOSAL.tex'),
    certificate_data_sha256=digest(F/'AFFINE_CONGRUENCE_CERTIFICATES.json'),
    result='PASS',assertions=checks,negative_controls=negatives,
    independent_K_tree=tree,independent_K_weights=weights,
    coordinate_recovery_pivot_rows=list(pivot_rows),coordinate_recovery_determinant=int(square.det()),
    certificates=reports,
    profinite_scope='Integer identities checked exactly; extension and dependence on the profinite multiplier are proved in the text, not inferred from sampled parameters.',
    independent_reconstruction_credit=0,formal_proof_assistant=False,human_review=False)
output.write_text(json.dumps(result,indent=2,default=int)+'\n')
print(json.dumps({k:result[k] for k in ('result','assertions','completed_at_utc','negative_controls')}))
