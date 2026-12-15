#!/usr/bin/env python3
"""Root comparison: FINAL59, primary audit61, and the formal Jacobian supplement.

The existing real FINAL59 replay is compared without rerunning it. A small
independent symbolic comparison checks all local coefficients and products.
"""
from pathlib import Path
from datetime import datetime,timezone
import ast,difflib,hashlib,json,re,shutil,subprocess,sys
import sympy as S
B=Path(__file__).resolve().parents[1];R=B/'records'
A=R/'independent/PICARD_CONTROLLED_SPLITTING_SECOND_REVIEW_59'
P=R/'independent/PICARD_GENERAL_BASE_PRIMARY_AUDIT_61'
O=R/'PICARD_FINAL59_PRIMARY61_ROOT_VERIFICATION_69.json'
D=R/'derived/PICARD_FINAL59_PRIMARY61_ROOT_EXECUTION_69'
assert not O.exists() and not D.exists();D.mkdir()
start=datetime.now(timezone.utc).isoformat();bindings={};checks=[]
load=lambda p:json.loads(Path(p).read_text())
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p,h=None,size=None,ro=True):
 p=Path(p).resolve();b=p.read_bytes();digest=hashlib.sha256(b).hexdigest()
 if h is not None:assert digest==h,p
 if size is not None:assert len(b)==size,p
 if ro:assert not p.stat().st_mode&0o222,p
 x={'path':str(p),'bytes':len(b),'sha256':digest,'mode':oct(p.stat().st_mode&0o777)};bindings[str(p)]=x;return x
def check(name,test):
 assert bool(test),name
 checks.append(name)
utility=B/'code/verify_picard_post46_root_64.py'
bind(utility,'5e052d002dd313a8d7b7f5707692c71a3851ecc261e74b1bb6cbaf579e42eafe')
nodes=[n for n in ast.parse(utility.read_text()).body if isinstance(n,ast.FunctionDef) and n.name in {'apply_diff','changes'}]
assert len(nodes)==2;exec(compile(ast.Module(body=nodes,type_ignores=[]),str(utility)+' [pure functions only]','exec'),globals())
for name,h in [('INITIAL_MANIFEST_59.json','a880707e71778b5e4b80dc5c6a4dff76ae5eb151c1244205c557f0ea3a58afa2'),('INITIAL_FREEZE_59.json','e65923fa84e9e7e4f70c557df251b4fc3ee528e48d624d9fd026bd8fe28af81c'),('INITIAL_GEL_RECEIPT_59.json','7dea1726c80c79329afa42083baa3d01fd20ead7b012e78c97cfb179146cdce0'),('FINAL_MANIFEST_59.json','a58aaf7f698a416259754bfdc72cc3faeef8f3d951b82a04b4474f4c10c0a959'),('FINAL_FREEZE_59.json','31ea8ebd37ba40ebc0ed0cc30c9f9fb53f08d148be2a1fe0c57673240924996b'),('FINAL_GEL_RECEIPT_59.json','c3566f42fc5205e275467f58992caf9c6a691d12c1891d3f9e75b5daa645d291')]:bind(A/name,h)
for name,n in [('INITIAL_MANIFEST_59.json',11),('FINAL_MANIFEST_59.json',31)]:
 m=load(A/name);assert len(m['files'])==m['file_count']==n
 assert sum(x['bytes'] for x in m['files'])==m['payload_bytes']
 for x in m['files']:bind(A/x['path'],x['sha256'],x['bytes'])
fm=load(A/'FINAL_MANIFEST_59.json')
expected={x['path'] for x in fm['files']}|{'FINAL_MANIFEST_59.json','FINAL_FREEZE_59.json','FINAL_GEL_RECEIPT_59.json'}
actual={str(p.relative_to(A)) for p in A.rglob('*') if p.is_file() and not p.is_relative_to(A/'POST_01')}
assert actual==expected,(actual-expected,expected-actual)
for seal,items in [('INITIAL_FREEZE_59.json',{'manifest_sha256':'INITIAL_MANIFEST_59.json','report_sha256':'INITIAL_59.md','controls_sha256':'INITIAL_CONTROLS_59.json','statement_capture_receipt_sha256':'STATEMENTS_CAPTURE_RECEIPT_59.json'}),('FINAL_FREEZE_59.json',{'manifest_sha256':'FINAL_MANIFEST_59.json','report_sha256':'FINAL_59.md','actual_diff_sha256':'INITIAL_TO_FINAL_59.diff'})]:
 s=load(A/seal)
 for key,name in items.items():assert sha(A/name)==s[key]
for x in load(A/'STATEMENTS_CAPTURE_RECEIPT_59.json')['files']:
 for key in ['source_path','capture_path']:bind(x[key],x['sha256'],x['bytes'])
 assert Path(x['source_path']).stat().st_mtime_ns==x['source_mtime_ns']
audit59=load(A/'FINAL_PRIMARY_AUDIT_59.json');assert len(audit59['raw_captures'])==18 and len(audit59['primary_reading_records'])==17
for x in audit59['raw_captures']:
 assert not Path(x['path']).is_relative_to(B.parent);bind(x['path'],x['sha256'],x['bytes'])
assert audit59['INITIAL_freeze_utc']<audit59['first_public_raw_capture_file_mtime_utc']<=audit59['public_source_writes_completed_at_utc']
initial=load(A/'INITIAL_CONTROLS_59.json');replay=load(A/'FINAL_REPLAY_59/INITIAL_CONTROLS_59.json')
delta=changes(initial,replay);assert {x['path'] for x in delta}=={'/started_at_utc','/finished_at_utc'}
rr=load(A/'FINAL_REPLAY_59/FINAL_REPLAY_RECEIPT_59.json');assert rr['exit_code']==0
assert {x['path'][1:]:{'INITIAL':x['old'],'FINAL_replay':x['new']} for x in delta}==rr['only_differing_fields']
assert sha(A/'compute_controls59.py')==sha(A/'FINAL_REPLAY_59/compute_controls59.py')==initial['program_sha256']==rr['program_sha256']
assert (A/'FINAL_REPLAY_59/stderr.log').stat().st_size==(A/'INITIAL_CONTROLS.stderr.log').stat().st_size==0

for name,h in [('REPORT_61.md','babbc5e0618f1d01a1dc7a712bf5de6572372d562091c8f2a500a1270ae4e5ee'),('MANIFEST_61.json','21d34b021986da61e24d8e8e74990e217de2e0701a16ac7e4d79348b89e49583'),('FREEZE_61.json','1d79d16c18906c38a80ef5a88a71c5789ed610c888fc05839db1e2fa85fd14a6')]:bind(P/name,h)
m=load(P/'MANIFEST_61.json');sf=load(P/'FREEZE_61.json');assert m['file_count']==len(m['files'])==18
assert sum(x['bytes'] for x in m['files'])==m['payload_bytes']==216496
for x in m['files']+m['raw_source_references']:bind(x['path'],x['sha256'],x['bytes'])
assert len(m['raw_source_references'])==76 and sum(x['bytes'] for x in m['raw_source_references'])==846261
for x in m['raw_source_references']:assert not Path(x['path']).is_relative_to(B.parent)
assert {str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}=={x['relative_path'] for x in m['files']}|{'MANIFEST_61.json','FREEZE_61.json'}
for k,n in [('report_sha256','REPORT_61.md'),('manifest_sha256','MANIFEST_61.json'),('sources_index_sha256','SOURCES_INDEX_61.json'),('sources_index_markdown_sha256','SOURCES_INDEX_61.md'),('material_verification_sha256','MATERIAL_VERIFICATION_61.json')]:assert sha(P/n)==sf[k]
index61=load(P/'SOURCES_INDEX_61.json');assert index61['source_count']==len(index61['sources'])==38
for source in index61['sources']:
 for x in source['files']:bind(x['path'],x['sha256'],x['bytes'])
primary=R/'PICARD_FINAL59_ROOT_PRIMARY_READING_69.json';bind(primary,'8a0a49ab1bf8a644cb746a6f582cf769d023584f3b2fd0801ad3ac66c55a985b')
for x in load(primary)['raw_source_responses_outside_SERIES']:bind(x['path'],x['sha256'],x['bytes'])
correction=R/'PICARD_ROOT69_SOURCE_REFERENCE_CORRECTION.json';bind(correction)
co=load(correction)
for k in ['original','derived','actual_diff']:
 x=co[k];bind(x['path'],x['sha256'],x['bytes'])
specs=[(A/'INITIAL_59.md',A/'FINAL_59.md',A/'INITIAL_TO_FINAL_59.diff'),(A/'INITIAL_CONTROLS_59.json',A/'FINAL_REPLAY_59/INITIAL_CONTROLS_59.json',A/'FINAL_REPLAY_59/INITIAL_TO_REPLAY_59.diff'),(Path(co['original']['path']),Path(co['derived']['path']),Path(co['actual_diff']['path']))]
diffs=[]
for i,(old,new,patch) in enumerate(specs,1):
 data,counts=apply_diff(old,new,patch);p=D/f'diff_{i:02d}_applied.txt';p.write_bytes(data)
 diffs.append({'source':bind(old),'target':bind(new),'diff':bind(patch),'counts':counts,'applied_sha256':sha(p)})
assert diffs[0]['counts']['hunks']==9

t,u,v,z,a,b,s,ell,AA,BB,zz=S.symbols('t u v z a b s ell AA BB zz')
root60=load(R/'PICARD_CONTROLLED_SPLITTING_ROOT_EXACT_CONTROLS_60.json');bind(R/'PICARD_CONTROLLED_SPLITTING_ROOT_EXACT_CONTROLS_60.json','3beecd921fa1d1cf46dd860c29b77726efb2d75cc99cdfcfcd671dfe50f55e71')
def poly(coeff,var=t):return sum(S.Integer(c)*var**i for i,c in enumerate(coeff))
def from_terms(terms,vars):return sum(S.Integer(x['coefficient'])*S.prod(vv**n for vv,n in zip(vars,x['exponents'])) for x in terms)
def coeffs(p):
 p=S.Poly(S.expand(p),t);return [int(p.nth(i)) for i in range(max(0,p.degree())+1)]
leg=initial['Legendre'];jnum=poly(leg['j_numerator_coefficients']);jden=poly(leg['j_denominator_coefficients'])
check('every Legendre numerator coefficient',coeffs(256*((t+2)**2-(t+2)+1)**3)==leg['j_numerator_coefficients'])
check('every Legendre denominator coefficient',coeffs((t+2)**2*(t+1)**2)==leg['j_denominator_coefficients'])
check('every discriminant coefficient',coeffs(16*(t+2)**2*(t+1)**2)==leg['Weierstrass_discriminant_coefficients'])
check('every j difference coefficient',coeffs(jnum-1728*jden)==leg['j_minus_1728_numerator_coefficients'])
check('complete j difference matches root60',S.cancel(jnum/jden-1728-S.sympify(root60['weierstrass']['j_difference'],locals={'t':t}))==0)
for i,(x,y) in enumerate(zip(leg['all_nine_finite_critical_value_checks'],root60['all_nine_finite_critical_values']),1):
 check(f'critical {i} complete coordinate and polynomial',x['x_C']==int(y['x_C']) and S.expand(poly(x['x_F_coefficients'])-S.sympify(y['x_F'],locals={'t':t}))==0 and S.expand(poly(x['branch_value_coefficients'])-S.sympify(y['branch_value'],locals={'t':t}))==0 and x['constant_term']==y['constant_term']==1 and x['is_R_unit'])
formal=initial['formal_total'];F=z*z-u*u*v*v-t*(u*u+v*v)
check('exact formal equation',S.expand(from_terms(formal['equation'],(t,u,v,z))-F)==0)
for i,var in enumerate((t,u,v,z)):check('absolute gradient '+str(var),S.expand(from_terms(formal['absolute_gradient'][i],(t,u,v,z))-S.diff(F,var))==0)
check('u fourth radical certificate',S.expand(F+(u*u+t)*(u*u+v*v)-z*z-from_terms(formal['radical_certificate_u_fourth'],(t,u,v,z)))==0)
check('v fourth radical certificate',S.expand(F+(v*v+t)*(u*u+v*v)-z*z-from_terms(formal['radical_certificate_v_fourth'],(t,u,v,z)))==0)
check('exact unit coordinate transformation',S.expand((AA*BB*zz)**2-(AA*u)**2*(BB*v)**2-t*(AA**2*(BB*v)**2+BB**2*(AA*u)**2)-AA**2*BB**2*F.subs(z,zz))==0)
H=S.hessian(z*z-t*(u*u+v*v),(u,v,z));check('generic Hessian all entries',H==S.diag(*[from_terms(x,(t,u,v,z)) for x in formal['generic_quadratic_Hessian_diagonal']]))
check('generic Hessian determinant',S.expand(H.det()-from_terms(formal['generic_quadratic_Hessian_determinant'],(t,u,v,z)))==0)
G=S.groebner([u*u+v*v,u*u*v,u*v*v],u,v,order='lex');basis=[S.Integer(1),u,v,u*u,u*v]
def coordinates(expr):
 remainder=G.reduce(S.expand(expr))[1];q=S.Poly(remainder,u,v)
 c=[q.coeff_monomial(1),q.coeff_monomial(u),q.coeff_monomial(v),-q.coeff_monomial(v*v),q.coeff_monomial(u*v)]
 assert S.expand(remainder-(c[0]+c[1]*u+c[2]*v-c[3]*v*v+c[4]*u*v))==0
 return [int(x) for x in c]
products=[{'left_basis_index':i,'right_basis_index':j,'coordinates':coordinates(x*y)} for i,x in enumerate(basis) for j,y in enumerate(basis)]
jac=initial['Jacobian_special_fibre'];check('all25 formal Jacobian multiplication products',products==jac['all_25_basis_products'])
for var,key in [(u,'multiplication_u'),(v,'multiplication_v')]:
 columns=[coordinates(var*x) for x in basis];check('full Jacobian '+key,[list(row) for row in zip(*columns)]==jac[key])
check('formal Jacobian cyclic basis and length',jac['cyclic_basis_vectors']==S.eye(5).tolist() and jac['length']==5 and jac['Hilbert_function']==[1,2,2])
ints=initial['intersection_controls'];mat=S.Matrix(ints['matrix']);check('all nine intersection entries match root60',mat==S.Matrix(root60['intersection_matrices']['Y_axes_diagonal']))
check('intersection determinant',mat.det()==ints['determinant']==2)
orth=S.Matrix(ints['orthogonal_difference_Delta_minus_U_minus_V']);check('primitive diagonal difference and square',orth==S.Matrix([-1,-1,1]) and (orth.T*mat*orth)[0]==ints['orthogonal_difference_squared']==-2)
norm=initial['norm_control'];nm=S.Matrix([[from_terms(e,(a,b,s)) for e in row] for row in norm['multiplication_matrix_entries']]);check('all norm matrix entries',nm==S.Matrix([[a,b*s*s],[b,a]]))
check('full norm determinant and product',S.expand(nm.det()-from_terms(norm['determinant'],(a,b,s)))==0 and S.expand(nm.det()-from_terms(norm['restriction_product'],(a,b,s)))==0)

# Only the16 tiny integer-polynomial norm controls are replayed for audit61.
normtree=D/'norm61_replay';normtree.mkdir();shutil.copyfile(P/'verify_norm_local_61.py',normtree/'verify_norm_local_61.py')
assert sha(normtree/'verify_norm_local_61.py')==sha(P/'verify_norm_local_61.py')
run=subprocess.run([sys.executable,str(normtree/'verify_norm_local_61.py')],capture_output=True)
(D/'norm61.stdout.log').write_bytes(run.stdout);(D/'norm61.stderr.log').write_bytes(run.stderr)
assert run.returncode==0 and not run.stderr
nold=load(P/'NORM_LOCAL_CONTROLS_61.json');nfresh=load(normtree/'NORM_LOCAL_CONTROLS_61.json');nd=changes(nold,nfresh)
assert {x['path'] for x in nd}=={'/started_at_utc','/finished_at_utc'}
assert nold['check_count']==len(nold['checks'])==16 and all(x['passed'] for x in nold['checks'])
symbolic={'recorded_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','checks':checks,'count':len(checks),'Jacobian_Groebner_basis':[str(x.as_expr()) for x in G.polys],'all25_products':products,'normalization':'basis1,u,v,u^2,uv; v^2=-u^2; characteristic zero completed absolute total-Jacobian fibre','formal_certificate':False}
(D/'ROOT_SYMBOLIC_COMPARISONS_69.json').write_text(json.dumps(symbolic,ensure_ascii=False,indent=2)+'\n')
for p in D.rglob('*'):
 if p.is_file():p.chmod(0o444)
for p in sorted([x for x in D.rglob('*') if x.is_dir()],reverse=True):p.chmod(0o555)
D.chmod(0o555)
for p in D.rglob('*'):
 if p.is_file():bind(p)
bind(Path(__file__),ro=False)
out={'phase':'Root FINAL59 and primary61 verification before POST59 conclusion','started_at_utc':start,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','bindings':list(bindings.values()),'distinct_binding_count':len(bindings),'initial59_payload':11,'final59_payload':31,'final59_total_files':34,'audit61_payload':18,'audit61_raw_artifacts':76,'audit59_raw_artifacts':18,'three_true_diffs_regenerated_and_applied':diffs,'existing_real_replay59_only_differences':delta,'symbolic_comparison_count':len(checks),'all25_jacobian_products_equal':True,'small_norm61_replay_only_differences':nd,'norm61_replay_exit_code':run.returncode,'new_root_primary_receipt':bind(primary),
 'proof_assessment':{'INITIAL59':'Separate reconstruction from statements53; contemporary proof exposure began only in later authorized POST','FINAL59':'All full proofs read; Bertini and maximal-dimension precision post-INITIAL, primary imports explicitly dated','Jacobian59':'Exact formal transformation from58 proved; full local length-five algebra compared; not confused with reduced singular support or relative critical locus','primary61':'Complete report and source-index scope read; arbitrary-base Euler, Picard and norm argument concordant, recursive foundations not all reread by root','strict_old_union':'Reserved in FINAL59; POST59 still needed before combined admission','root69_reference_correction':'Prospective mention of report67 removed in complete derivative with true diff; old gel unchanged'},
 'new_independent_discovery':False,'formal_certificate':False,'human_expert_review':'none recorded','central_admission':False,'strict_movement':0}
O.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
print(json.dumps({'status':'PASS','finished_at_utc':out['finished_at_utc'],'bindings':len(bindings),'symbolic_checks':len(checks),'Jacobian_products':25,'sha256':sha(O)},indent=2))
