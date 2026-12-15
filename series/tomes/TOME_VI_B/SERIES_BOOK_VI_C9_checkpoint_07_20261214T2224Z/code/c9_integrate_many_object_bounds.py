#!/usr/bin/env python3
"""Integrate five exact consequences and their retained structural methods."""
from c9_record_result import B,WHO,read,write,record_result
from datetime import datetime,timezone
import re

chapter='chapters/finmon_many_object_existing_bounds.tex'
assert not (B/chapter).exists()
(B/chapter).write_text((B/'work_notes/c9_many_object_bounds_draft.tex').read_text())
records='; '.join([
 'work_notes/c7_many_object_bounds_root_complete_preoriginal.md',
 'work_notes/c9_many_object_bounds_statement_first.md',
 'work_notes/c9_many_object_bounds_comparison.md',
 'work_notes/c7_many_object_bounds_control/verify.py',
 'work_notes/c7_many_object_bounds_control/report.json',
 'work_notes/c9_many_object_bounds_draft.tex'])
credit=('Exact original assertions and distinct structural methods: supplied '
 'AI FINMON archive. Separate statement-first direct derivations: C7 root '
 'and C9 state_and_next_proofs. Full source comparison and structural '
 'assembly: GPT-6 Astra (OpenAI), ChatGPT Pro mode, C9 '
 'state_and_next_proofs. Complete draft and comparison reading, actual '
 'map and bound check, integration: C9 root. The previously printed '
 'unrestricted theorem and local results are used at their proved scopes.')
checks=('C9 root read all434 final draft lines and the complete102-line '
 'source comparison. Checked the identity functor and its nerve realization, '
 'all numerical inequalities and five floor values, retract comma maps, '
 'strong-component equality count, all excess-four residual branches, '
 'seven-excess support cycles, literal full nerve intersections, local '
 'arm/triangle/diamond comparisons and their coefficient scope. The '
 'source graph subcase has its explicit endpoint-join/object-partition '
 'comparison. No unrestricted order-four intersection vanishing is used. '
 'Checked the exact B893 scope and the full B727 component alternatives. '
 'The prior36-category and2618-integer controls retain their original '
 'execution and limited scope; no new run is claimed.')
exposure=('C9 complete first derivation saved at17:16:46UTC before any of '
 'the five target proof fields or the C7 root proof body was opened. '
 'The theorem-location search exposed existing printed applications, '
 'as disclosed in that derivation. All five supplied original records '
 'were subsequently read in full by the worker. Structural supplements '
 'and current root draft review are source-exposed. See complete comparison.')
human=dict(human_names='Daniel Quillen; Allen Hatcher; Saunders Mac Lane',
 human_sources='Quillen1973; Hatcher2002; MacLaneAct27',
 human_loci='Quillen, section1 Proposition2 and Theorem A pp.92–93; '
 'Hatcher, section2.2 pp.149–150 and Theorem3.19 p.220; '
 'Mac Lane, V.8 Proposition8.3 and Theorem8.4 p.162 through printed local inputs.',
 human_reading='Actual primary reading scopes and edition details are '
 'recorded in work_notes/c9_many_object_bounds_comparison.md and '
 'work_notes/c9_bibliography_review.md; no new whole-source reading claimed.')
targets=[
 ('B-00692','thm:finmon-arrow-excess-four','Four arrows beyond the connected-tree budget','theorem',
  r'The exact bound \(n\le2k+3\), all identities, and the nine-object '
  r'twenty-one-arrow particular case are retained; the structural proof is complete.'),
 ('B-00683','thm:finmon-acyclic-arrow-excess-seven','Acyclic support with seven excess arrows','theorem',
  r'The exact acyclic-support premise and \(n\le2k+6\), with the '
  r'seven-object twenty-arrow particular case, are retained. The cycle '
  r'proof uses proved local comparisons with their explicit maps.'),
 ('B-00893','prop:finmon-seven-objects-strong-pair21','A strong pair with at least seven objects','proposition',
  r'The exact connectedness, nonretract, proper two-object component, '
  r'at-least-seven objects and at-most-twenty-one arrows remain stated. '
  r'The original extreme/nonextreme method is fully identified with its '
  r'already printed complete proof by the actual identity comparison.'),
 ('B-00727','cor:finmon-eight-objects-through21','Eight objects through twenty-one arrows','corollary',
  r'Every category with at least eight objects and at most twenty-one '
  r'morphisms, including identities, is covered without additional premises. '
  r'The source component method is retained in full.'),
 ('B-00657','cor:finmon-cp2-object-bounds-through21','Object bounds through twenty-one morphisms','corollary',
  r'The exact five arrow counts17,18,19,20,21 give respectively object '
  r'bounds4,5,5,6,6 by integer contraposition on the unchanged category.')]
for row,label,title,env,scope in targets:
 record_result(row_id=row,chapter=chapter,label=label,title=title,environment=env,
  after='chapters/finmon_sphere_band_two_state_source',checks=checks,credit=credit,
  reason='The proved all-category excess-eight theorem applies to the actual '
  'same category through its identity functor and the explicitly checked '
  'integer implication. Every distinct retained source method is printed '
  'or identified by its exact proved maps in the same chapter.',
  faithfulness=scope,records=records,source_exposure=exposure,scope=scope,
  events=[('state_and_next_proofs','independent re-proof',
           'Complete exact consequence derived before original proof exposure '
           'from the permitted printed unrestricted theorem; no independent '
           'reproof of that prerequisite is claimed.'),
          ('root','targeted proof check',checks)],
  literature_keys=['FinArchiveTwenty','Quillen1973','Hatcher2002','MacLaneAct27'],
  source_tier_basis='Exact consequences of a previously proved theorem, '
  'with distinct source structural methods retained through proved local maps.',**human)

# The alias label is metadata, not part of the mathematical inventory statement.
h,rows=read('INVENTORY.tsv')
r=next(x for x in rows if x['row_id']=='B-00954')
r['statement']=re.sub(r'^\\label\{[^}]+\}\s*','',r['statement'])
write('INVENTORY.tsv',h,rows)

now=datetime.now(timezone.utc).isoformat()
h,rows=read('CHECK_EVENTS.tsv')
for label,eid,outcome in [
 ('cor:finmon-strong-pair-projective-endpoint21',
  'E:FINMON:C:strong-pair-projective-endpoint21',
  'Separate source-exposed review of all120 lines of the restored finite-target '
  'proof after correction: quotient, left inverse, both integral pullbacks, '
  'finite-group nullity, finite-field range and the field-UCT bridge to '
  'homology all checked. Exact proof is in the live chapter. No further '
  'mathematical correction requested. Record: work_notes/c9_b968_original_method_review.md.'),
 ('thm:finmon-extreme-corner-removal','E:FINMON:C:finite-target-extreme-corner',
  'Source-exposed targeted review of complete theorem/proof and its '
  'minimal-column lemma: actual orbit quotient, retract-object comma, '
  'retraction r including the now explicit r(v)=v on b→b_e, orbit bijection, '
  'stabilizer-bar coefficient range, finite-CW mapping-space passage and '
  'direction hBq=id up to homotopy. Independently inspected Miller Theorem A '
  'p39 and correction pp605–609. Rechecked inserted mixed-composition and '
  'naturality equations. No substantive fault found at this scope; no '
  'independent reproof of Miller or the whole inherited dependency chain. '
  'Record: work_notes/c9_b968_original_method_review.md.')]:
 rows.append(dict(statement_id=label,date=now,who=WHO+'; bibliography_and_style',
  type='targeted proof check',outcome=outcome,original_statement_id=eid))
write('CHECK_EVENTS.tsv',h,rows)
for n in ('NEW_FINDINGS.md','TOME_PLAN.md'):
 with (B/n).open('a') as f:f.write('\n## C9: the exact many-object consequences\n\n'
  'The five originals B-00692, B-00683, B-00893, B-00727 and B-00657 are '
  'proved and printed in chapters/finmon_many_object_existing_bounds.tex. '
  'Their labels, full scopes, independent first derivations, exact source '
  'comparisons and actual check types are in the live registers. '
  'The unrestricted prerequisite remains thm:finmon-all-category-excess-eight-all-orders; '
  'every comparison is the same category through its identity functor. '
  'Distinct complete structural methods are retained. The next main '
  'gate is the four-object seventeen-arrow exclusion B-00900.\n')
print('five-result family complete',now)
