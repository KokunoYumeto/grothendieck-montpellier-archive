#!/usr/bin/env python3
"""Additive corrections to seven own scope descriptions; source files untouched."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os,argparse
ROOT=Path(__file__).resolve().parents[3]
R=ROOT/'SERIES_BOOK_I/TOME_I_B/records'
P='HUMAN_PICARD_01'
EXPECTED='fa1ee2a1a1d951a3d53acd0db9ac196e3eceec79b319cd8cf8c3560434b0d0ad'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
CORRECTIONS={
 'lem-p05a-semilocal-multisection':{
 'checked_scope_latex':r'For a Noetherian semilocal ring \(R\), a projective smooth surjection \(Y\to\operatorname{Spec}R\) of pure relative dimension \(d\) contains a closed subscheme finite locally free and surjective over \(\operatorname{Spec}R\).',
 'correction_reason':'The earlier own description unnecessarily introduced excellence and prescribed fibre data, neither of which is part of this exact statement. Projectivity and surjectivity are explicit hypotheses.',
 'whole_statement_reason':'The complete local proof cuts the closed fibres by homogeneous parameters, lifts them by Serre vanishing, and proves global finiteness and flatness from the semilocal closed fibres. An exact opened human statement of this entire formulation remains to be bound.',
 'remaining_limitations':'Pending primary placement of this exact multisection statement; no model-memory tier or mathematical status is added.'},
 'lem-p05a-projective-bundle-picard':{
 'checked_scope_latex':r'For a connected algebraic space \(Q\) and a locally free sheaf \(E\) of constant rank \(r\ge2\), every line bundle on \(\mathbf P_Q(E)\) is uniquely \(\mathcal O(m)\otimes\pi^*M\), with \(m\in\mathbf Z\) and \(M\) invertible on \(Q\). If an effective Cartier divisor does not contain some projective-space fibre, its degree \(m\) is nonnegative.',
 'correction_reason':'The earlier own description suppressed the connected algebraic-space scope, rank bound, uniqueness and effective-divisor conclusion.',
 'remaining_limitations':'The exact target includes algebraic spaces and the degree sign. A theorem restricted to Noetherian separated schemes is an ingredient, not automatically a whole-entry match.'},
 'lem-p05a-dual-projective-finite-normal-cover':{
 'checked_scope_latex':r'Let \(S\) be Noetherian local and \(W\to S\) finite and surjective, with \(W\) normal. For every abelian \(S\)-scheme \(B\), the scheme \(B_W\) is projective over \(W\).',
 'correction_reason':'The earlier own description added class torsors that belong to the next lemma. The current statement has only the projectivity conclusion for the displayed abelian scheme.',
 'whole_statement_reason':'The supplied proof applies the BLR normal-base quasi-projectivity theorem near the identity, then constructs and norms an ample invertible sheaf over the semilocal normal cover. The exact selected lemma is an application in this scope.',
 'remaining_limitations':'The tier proposal remains an assembly for root review. It asserts no projectivity over the original base and includes no assertion about a Picard-class torsor.'},
 'lem-p05a-projective-picard-class-torsor':{
 'checked_scope_latex':r'For Noetherian affine \(T\), an abelian scheme \(C/T\) with projective dual \(B=C^\vee\), and any section \(\delta\) of \(P/B\), where \(P=\operatorname{Pic}_{C/T}\), the class torsor \(P_\delta\) is a projective \(T\)-scheme. The class \(\delta\) need not be ample or a polarization.',
 'correction_reason':'The earlier own description narrowed the class to a polarization and foregrounded a related Alexeev construction instead of the symmetric-class torsor actually used by the local proof.',
 'whole_statement_reason':r'Poonen–Rains supplies the inversion identities on the Picard group. The fixed classes form a \(B[2]\)-torsor; Laurent–Schröer supplies the finite locally free multiplication map, including characteristic two. This cover trivializes \(P_\delta\); Raynaud supplies schematic descent and the norm supplies ampleness. Alexeev remains a related human Picard construction, not an exact proof of this general class statement.',
 'human_source_keys':['PoonenRainsPublished','LaurentSchroer','Raynaud1967','Stacks_0BD2','Stacks_0BD0','Alexeev2002'],
 'remaining_limitations':'All added source keys were already actually read and are present in SOURCE_RECEIPTS. The assembly is a provenance proposal; no correctness or novelty verdict is supplied.'},
 'lem-p05a-fibrewise-iso-open':{
 'checked_scope_latex':r'If \(X\to S\) is flat and finitely presented, \(Y\to S\) is smooth, separated and finitely presented, and proper \(f:X\to Y\) is an isomorphism over a nonempty open in every geometric fibre of \(Y\), then a single open \(V\subset Y\) meeting every geometric fibre exists with \(f^{-1}V\to V\) an isomorphism.',
 'correction_reason':'The earlier own description did not clearly distinguish the separate fibrewise opens in the hypothesis from the global open constructed in the conclusion.',
 'remaining_limitations':'Whole-entry placement remains unfinished. The opened algebraic-space flatness theorem imports a scheme proof not separately read in packet 01.'},
 'lem-p05a-ample-pushforward-flat-basechange':{
 'checked_scope_latex':r'Let \(S\) be Noetherian affine, \(Y/S\) a quasi-compact separated algebraic space of finite type, and \(f:X\to Y\) proper with an \(f\)-ample invertible sheaf \(L\), where \(X\) is a scheme flat and of finite type over \(S\). For all sufficiently large \(n\), the coherent sheaf \(f_*L^n\) is flat over \(S\), commutes with every base change on \(S\), and has surjective evaluation onto \(L^n\).',
 'correction_reason':'The earlier own description incorrectly said locally free and mentioned only flat base changes. Neither wording represents the exact conclusion.',
 'whole_statement_reason':'The target uses relative Serre vanishing and generation, then a bounded affine Čech complex of base-flat modules. Its exactness makes the degree-zero kernel flat and preserves it after arbitrary tensor products. This does not prove local freeness over the target.',
 'remaining_limitations':'Pending exact primary binding of the Serre and Čech inputs. Arbitrary base changes need not be flat or Noetherian.'},
 'ex-p10-countable-incomplete':{
 'checked_scope_latex':r'For countable \(k\), put \(R=k[x,y]_{(x,y)}\). The closed sets \(V(\mathfrak p)\) for height-one primes form a countable family containing every point whose closure has dimension at most one, but no finite subfamily covers \(\operatorname{Spec}R\).',
 'correction_reason':'The earlier own description incorrectly called this base henselian. The separate completion-control example uses a henselization; this one does not.',
 'remaining_limitations':'The supplied example and proof were read; its exact human placement remains pending. No completeness or henselian hypothesis is added to the polynomial local ring.'},
}

def main(verify=False):
 target=R/(P+'_SCOPE_DESCRIPTIONS_ADDENDUM_01.json')
 if verify:
  x=json.loads(target.read_text())
  assert sha(R/(P+'_ENTRY_MAP.json'))==x['base_entry_map_sha256']
  assert sha(Path(__file__))==x['code_sha256']
  for c in x['corrections']:
   p=ROOT/c['source_locators'][0].rsplit(':',1)[0]
   assert sha(p)==c['whole_file_sha256']
  print(json.dumps({'verified_at_utc':datetime.now(timezone.utc).isoformat(),'sha256':sha(target),'corrected_descriptions':len(x['corrections']),'status_changes':0},indent=2));return
 base=R/(P+'_ENTRY_MAP.json');assert sha(base)==EXPECTED
 obj=json.loads(base.read_text());rows={e['case_key']:e for e in obj['entries']}
 corrections=[]
 for key,new in CORRECTIONS.items():
  old=rows[key]
  for value in new.values():
   if isinstance(value,str):assert '\\\\(' not in value and value.count('\\(')==value.count('\\)')
  corrections.append({'row_id':old['row_id'],'case_key':key,'source_locators':old['source_locators'],
   'raw_text_sha256':old['raw_text_sha256'],'whole_file_sha256':old['whole_file_sha256'],
   'previous_tier_proposed':old['whole_entry_tier_proposed'],'tier_proposal_changed':False,
   'superseding_own_fields':new,
   'previous_own_fields':{k:old[k] for k in new if k in old},
   'proof_bindings_unchanged':old['proof_bindings']})
 out={'packet':P,'kind':'Additive correction of own prose; no input or earlier record altered',
  'recorded_at_utc':datetime.now(timezone.utc).isoformat(),
  'reader':obj['reader'],'base_entry_map_sha256':EXPECTED,
  'all_42_raw_statements_reread_against_own_scope_prose':True,
  'corrections':corrections,'counts_unchanged':obj['counts'],
  'application_rule':'Use the superseding fields for these seven exact rows when reviewing packet 01. All other fields and all original bytes remain retained.',
  'code_sha256':sha(Path(__file__)),'mathematical_verdict_changes':0,
  'central_mutations':0,'independent_credits_added':0,'printed_statements':[],
  'root_approval':False}
 raw=(json.dumps(out,ensure_ascii=False,indent=2)+'\n').encode()
 fd=os.open(target,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o444)
 with os.fdopen(fd,'wb') as h:h.write(raw)
 os.chmod(Path(__file__),0o444)
 print(json.dumps({'path':str(target.relative_to(ROOT)),'sha256':sha(target),'recorded_at_utc':out['recorded_at_utc'],'corrected_descriptions':len(corrections),'status_changes':0},indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--verify-frozen',action='store_true');a=p.parse_args();main(a.verify_frozen)
