#!/usr/bin/env python3
"""Bind the actual INITIAL46 and compare its complete small arithmetic payload."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

B=Path(__file__).resolve().parents[1]; R=B/'records'
A=R/'independent/PICARD_PERSISTENT_COMPONENTS_SECOND_REVIEW_46'
O=R/'PICARD_INITIAL46_ROOT_VERIFICATION_49.json'
assert not O.exists()
def digest(p): return sha256(p.read_bytes()).hexdigest()
bindings=[]
def bind(p, expected=None):
    assert not p.stat().st_mode & 0o222, p
    r={'path':str(p),'bytes':p.stat().st_size,'sha256':digest(p),'mode':oct(p.stat().st_mode&0o777)}
    if expected:
        assert r['sha256']==expected['sha256'],p
        if 'bytes' in expected: assert r['bytes']==expected['bytes'],p
    bindings.append(r)
    return r

seal=json.loads((A/'INITIAL/FREEZE_INITIAL_46.json').read_text())
bind(A/'INITIAL/FREEZE_INITIAL_46.json',{'sha256':'9a532a5b6f45635e738bb406723b9c9b236395f8de449edc0369e3c2e22335c9'})
bind(A/'INITIAL/MANIFEST_INITIAL_46.json',{'sha256':seal['manifest_sha256']})
m=json.loads((A/'INITIAL/MANIFEST_INITIAL_46.json').read_text())
assert len(m['files'])==m['file_count']==seal['file_count']==10
assert sum(x['bytes'] for x in m['files'])==m['payload_bytes']==seal['payload_bytes']==52400
for x in m['files']: bind(A/x['relative_path'],x)
assert digest(A/'INITIAL/REPORT_INITIAL_46.md')==seal['report_sha256']=='8a228e858d8ad6255723896e286e96c633c910e1bb5e8fc621baa1ce2ae9cf9c'
assert not seal['public_source_reading_before_freeze'] and not seal['other_contemporary_proof_reading_before_freeze']
for name in ['STATEMENTS_ONLY_40.md','STATEMENTS_ONLY_40.seal.json']:
    original=R/'independent/PICARD_NEW_DOMAIN_RESEARCH_40'/name
    assert digest(original)==digest(A/'input_captures'/name)
    bind(original)
own=json.loads((A/'INITIAL_LIGHT_CHECKS_46.json').read_text())
research40=R/'independent/PICARD_NEW_DOMAIN_RESEARCH_40/WITNESS_EXACT_CHECKS_40.json'
root43=R/'PICARD_PERSISTENT_COMPONENTS_ROOT_EXACT_CONTROLS_43.json'
bind(research40);bind(root43)
first=json.loads(research40.read_text());root=json.loads(root43.read_text())
assert own['program_sha256']==digest(A/'initial_light_checks_46.py')
assert own['numerator_minus_1728_denominator_coefficients']==first['j_difference_numerator_expanded']
assert own['j_F_denominator_coefficients_ascending']==first['j_difference_denominator']
assert own['intersection_matrix']==first['special_axis_diagonal_gram']==root['numerical_obstruction']['special_U_V_diagonal_intersection_matrix']
assert own['intersection_determinant']==first['gram_determinant']==root['numerical_obstruction']['special_three_class_determinant']==2
assert own['numerator_minus_1728_denominator_coefficients'][2]==1296*own['j_F_denominator_coefficients_ascending'][0]
assert own['cohomology_from_declared_Kunneth_and_genus_one_RR']['h2_O_Xs']==2
out={'checked_at_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
    'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root; effort not exposed',
    'scope':'Root exposed read of entire INITIAL46 and its entire arithmetic program, followed by immutable-file and complete recorded arithmetic comparisons. No new execution of a historical program.',
    'initial_frozen_at_utc':seal['frozen_at_utc'],'initial_payload_count':10,
    'distinct_binding_count':len({x['path'] for x in bindings}),'bindings':bindings,
    'full_polynomial_coefficients_and_denominator_equal_research40':True,
    'complete_three_by_three_intersection_matrix_equal_root43_and_research40':True,
    'finite_arithmetic_not_a_proof_of_geometric_inputs':True,
    'proof_read_assessment':{
        'T40_no_fusion_cycle_lengths_and_pure_dimension_checked':True,
        'S40_explicit_Hodge_index_import_and_coefficients_checked':True,
        'N40_all_specializations_and_fppf_representatives_checked':True,
        'C40_proper_curve_detection_and_geometrically_integral_case_checked':True,
        'witness_relative_gluing_and_nonextension_checked':True,
        'extra_relative_Picard_identification':'Mathematical gluing argument read; classical abelian-scheme imports expressly deferred to reader primary audit.',
        'extra_h2_value':'2 from explicitly declared Kunneth and genus-one Riemann-Roch; arithmetic output alone is not evidence of these theorems.',
        'literal_typo_for_later_derived_correction':'The displayed second intersection in section4.2 writes L_{bar k}^{,2}; intended square L_{bar k}^2. INITIAL remains unchanged.',
        'four_old_domains_union_comparison':'Explicitly reserved in INITIAL; definitions were not authorized. Must be resolved in POST after FINAL.',
        'primary_audit_and_FINAL_not_read':True},
    'no_human_expert_review_recorded':True,'no_formal_certificate':True,
    'no_independent_uniform_proof_credit_by_this_root_check':True,'central_admission':False,'counter_mutation':False}
O.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');O.chmod(0o444)
Path(__file__).chmod(0o444)
print(json.dumps({'status':'PASS','bindings':out['distinct_binding_count'],'output_sha256':digest(O)}))
