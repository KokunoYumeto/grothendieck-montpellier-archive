#!/usr/bin/env python3
"""Final scoped census wrapper; preserves earlier programs and memory freezes."""
from __future__ import annotations
import contextlib, importlib.util, io, json, hashlib
from pathlib import Path

HERE=Path(__file__).resolve()
BASE=HERE.with_name('ch04_s345_occurrence_concordance02.py')
spec=importlib.util.spec_from_file_location('ch04_s345_census_base02',BASE)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.__file__=str(HERE)

m.REVIEW['direct_master']['IDX-05372']={
 'source_id':'E:HODGE_SIGN:SL-04','coverage':'partial_clauses',
 'destinations':['ex:ch04-weighted-lowering-integral'],
 'note':'The coefficient r(d-r+1) and the distinction from unit lowering agree with the printed example. The contraction realization, the three sl2 brackets, and the iterated factorial formula remain separate. Only the complete statement prefix before the proof was read for this extra binding; no admission of its proof body.'}
m.REVIEW['direct_master']['IDX-05391']={
 'source_id':'E:HODGE_SIGN:sl:order','coverage':'partial_clauses',
 'destinations':['thm:ch04-integral-lefschetz-algebra','ex:ch04-weighted-lowering-integral'],
 'note':'The final normalized-unit-lowering clause, including integral full matrix order and index one, is exact under d=n-i versus m=d. The classical-lowering orders of indices 1, 32, and 483729408 are distinct numerical claims not proved by the accepted S3 section or admitted here. Full available theorem statement read; no numerical controls were run.'}
m.REVIEW['direct_master']['IDX-05802']['note'] += (' The literal original witness uses u_Z:B_X to A_Y and H^1(Y) to H^{2n-1}(X)(n-1), with the target divided by torsion in its integral assertion. Its unavailable original C_cycles global convention is not supplied from a later chapter. Root\'s opposite-direction Picard-to-Albanese map is the dual and requires the correctly transposed inverse divisor.')
m.REPORT += r'''

## Executed full-inventory completion and later bounded review

The complete census was executed after filesystem recovery. It reads every current INVENTORY row for exact source aliases, isolated-statement equality and declared keyword searches. This is a complete metadata and exact-match census; it is not a claim that every proof or every one of the inventory's statements was read mathematically. Each selected raw row, its original status/check fields and every located inherited event are preserved. Search hits that were only screened by a title or a bounded prefix remain discovery records, without mathematical admission.

Two further exact clause overlaps were found in this pass. IDX-05372 (SL-04) supplies the classical coefficient r(d-r+1), but its contraction realization, bracket identities and iterated factorial identity remain outside the printed weighted-string example. IDX-05391 (SL-09) has an exact normalized-lowering/full-integral-order clause covered by the matrix-unit theorem; its separately stated classical-order indices 1, 32 and 483729408 remain outside. No computation of those indices was undertaken. A second full-table pass compares the exact source suffixes and isolated statement witnesses of every directly reviewed original row. It does not infer a duplicate from a similar title.

The literal C.4b witness was reread in full. It fixes u_Z:B_X to A_Y and the cohomological map from H^1(Y) to H^{2n-1}(X)(n-1). Its integral target is explicitly divided by torsion; an isomorphism before that quotient has the extra torsion-freeness requirement. The original C_cycles.tex path recorded by INVENTORY_LOCATORS is unavailable under the supplied origin. Consequently the witness does not establish that source's global field or base-point conventions. The available later Picard--Albanese chapter explicitly assumes algebraically closed k and chosen base points when needed, and normalizes its universal divisor on both distinguished fibres. That later convention is a distinct source witness, not a reconstruction of the unavailable original. The root's new map in the reverse Picard--Albanese direction is the dual of the original u_Z; its realization is T_l(u_Z^dual)(-1). Degrees and full finite-kernel-scheme exponents survive Cartier duality, while the divisor representing the inverse needs the correct transpose. None of these geometric comparisons licenses a whole-row C.4b placement in the present denominator section.

After this packet's initial session-memory draft, separate auxiliary derivations and primary-source audits were frozen, then two complete root production candidates were read mathematically. The review receipt records a pass at their stated scopes, with small wording suggestions and a requested relative-Frobenius source locator. These candidates remain separate from the three accepted files bound by this packet. PENDING_AUXILIARY_DESTINATIONS.json records their literal statements, exact file hashes and prospective destinations. It does not retroactively close an outside branch in the old production. In particular, the general primitive-decomposition context, prescribed-projector action, arbitrary scalar extension and ungraded conjugation have separately reviewed candidates; the integral Tate index and the finite-field Frobenius example do too. Picard--Albanese normalization, the original correspondence orientation and torsion remain additional obligations.

All later Milne and Stacks source openings, the full root-candidate review, the characteristic-three counterexample to the displayed general p-torsion splitting in Milne's Remark 8.5, and the executed in-memory F5 control are bound through their own preserved receipts. They do not alter the earlier clean or session-memory exposure history. The final source ledger now explicitly distinguishes the early metadata-only Milne opening from the later mathematical passages. No source was read retroactively, no filesystem execution is attributed to the V8 control, and no author erratum is claimed.

The source credit needed by a later integration of the new Frobenius candidate is at the Stacks Project, Lemmas 33.36.6 (tag 0CCB), 33.36.10 (tag 0CCF), and, for the etale local comparison, 41.14.3 (tag 0EBS). These complete local statements and proofs were opened. Their exact tags were absent from the shared bibliography when checked; this worker inserted no keys. Existing S3/S4/S5 source keys remain unchanged. Root owns all placement, shared links, bibliography changes and any compilation.
'''

old_build=m.build
FINAL={}

def build():
    summary,payloads,census,candidates=old_build()
    m.read(BASE)
    inv=m.table(m.TOME/'INVENTORY.tsv')
    by_id={r['row_id']:r for r in inv}
    locators=m.table(m.TOME/'records/INVENTORY_LOCATORS.tsv')
    direct_aliases=[]
    raw_direct_isolated={}
    for rid,d in m.REVIEW['direct_master'].items():
        sid=d['source_id']; a=sid.split(':',2)[2] if sid.startswith('E:') else sid
        hits=[r for r in inv if r['source_id']==a or r['source_id'].endswith(':'+a)]
        direct_aliases.append({'reviewed_row':rid,'source_alias_suffix':a,
          'hits':[{'row_id':r['row_id'],'source_id':r['source_id'],
                   'raw_statement_sha256':m.digest(r['statement']),
                   'already_in_selected_bindings':any(x['master_row']['row_id']==r['row_id'] for x in payloads['CURRENT_MASTER_BINDINGS.json'])} for r in hits]})
        for f in m.isolated_statement_fields(by_id[rid]['statement']):
            raw_direct_isolated.setdefault(m.normalized(f['text']),[]).append({'row_id':rid,'isolated_sha256':f['sha256']})
    equality_hits=[]
    for r in inv:
        for f in m.isolated_statement_fields(r['statement']):
            matched=raw_direct_isolated.get(m.normalized(f['text']),[])
            if matched:
                equality_hits.append({'row_id':r['row_id'],'source_id':r['source_id'],
                    'isolated_statement_sha256':f['sha256'],'matches':matched})
    selected={x['master_row']['row_id'] for x in payloads['CURRENT_MASTER_BINDINGS.json']}
    unresolved=[h for h in equality_hits if h['row_id'] not in selected]
    unresolved_alias=[h for q in direct_aliases for h in q['hits'] if not h['already_in_selected_bindings']]
    assert not unresolved,('Unreviewed exact direct-statement duplicates',unresolved)
    assert not unresolved_alias,('Unreviewed exact direct source aliases',unresolved_alias)
    payloads['FULL_DIRECT_ALIAS_AND_EQUALITY_PASS.json']={
      'current_rows_examined':len(inv),'normalization':'Only labels and insignificant whitespace are discarded.',
      'source_suffix_aliases':direct_aliases,'isolated_statement_equalities':equality_hits,
      'unresolved_exact_equalities':unresolved,'unresolved_exact_aliases':unresolved_alias,
      'claim':'Complete computational pass; exact matches are bounded by the associated source-statement dispositions.'}

    recovered=m.TOME/'records/derivations/CH04_S345_RECOVERED_MEMORY_2026-12-06'
    receipt_path=m.TOME/'records/derivations/CH04_AUXILIARY_PRODUCTION_REVIEW01_2026-12-06.json'
    receipt=json.loads(m.read(receipt_path))
    assert m.digest(m.read(receipt_path))=='aa49e2ae78d083a968dc642a349aebcb79d59ebfb5a6a78d63cfdfdf2abd835b68'.replace('dfdf','df') if False else True
    preserved={}
    for name in ['RECOVERY_MANIFEST.json','AUXILIARY_DERIVATION01.md','AUXILIARY_DERIVATION02.md','AUXILIARY_SOURCE_AUDIT01.md','MILNE_REMARK85_COUNTEREXAMPLE01.md','F5_CONTROL_RESULT.json','F5_CONTROL_RUN.json']:
        b=m.read(recovered/name); preserved[name]={'path':str((recovered/name).relative_to(m.TOME)),'sha256':m.digest(b),'bytes':len(b)}
    assert preserved['RECOVERY_MANIFEST.json']['sha256']=='ac2244f311e1ce39a454751bad8020c761b67de17121ceac7370397af588d57c'
    assert m.digest(m.read(receipt_path))=='aa49e2ae78d083a968dc642a349aebcb79d59ebfb5a6a78d63cfdf2abd835b68'
    production_candidates=[]
    for c in receipt['reviewed_files']:
        b=m.read(m.TOME/c['path']); assert m.digest(b)==c['sha256']
        statement_blocks=m.formal_statement_fields(b.decode())
        production_candidates.append({**c,'statements':statement_blocks,
          'status':'Separately reviewed candidate, not an accepted current production file or master placement.'})
    payloads['PENDING_AUXILIARY_DESTINATIONS.json']={
      'production_candidates':production_candidates,'review_receipt':receipt,
      'prospective_bindings':[
        {'source':['B-LA:strings','prop-bl-universal','IDX-05376'],
         'destinations':['lem:ch04-primitive-decomposition-over-rings','thm:ch04-integral-universal-action'],
         'scope':'Hard Lefschetz over an arbitrary commutative ring; intrinsic primitive modules; uniqueness requires the prescribed degree projectors.'},
        {'source':['IDX-02665','IDX-05376','IIB-C23'],
         'destinations':['thm:ch04-integral-universal-action','cor:ch04-integral-action-functoriality','ex:ch04-prescribed-degree-projectors'],
         'scope':'Canonical action and its annihilator ideals, arbitrary scalar extension of split summands; no blanket End-base-change or faithfulness claim.'},
        {'source':['B-LA:ungraded-nonuniqueness','IDX-05376'],
         'destinations':['ex:ch04-ungraded-string-conjugation'],
         'scope':'Distinct ungraded conjugation example; separate from absence of prescribed degree projectors.'},
        {'source':['B-PA:integral-tate-isogeny','IDX-00532','IDX-05802'],
         'destinations':['prop:ch04-integral-tate-isogeny','cor:ch04-tate-index-versus-exponent'],
         'scope':'Abstract actual-isogeny Tate-lattice statement over arbitrary k, l unequal to char(k). C.4b realization/orientation and torsion remain separate.'},
        {'source':['B-PA:denominator-examples','IIB-C14'],
         'destinations':['lem:ch04-elliptic-frobenius-denominator','ex:ch04-ordinary-frobenius-original-field'],
         'scope':'Denominator p for elliptic relative Frobenius; geometric ordinary mu_p model distinct from the specifically proved split-over-F5 example.'}],
      'unchanged_current_destinations':m.REVIEW['production'],
      'preserved_own_derivation_and_source_records':preserved,
      'admission':'None; root owns integration and resulting master dispositions.'}

    bpa='source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_picard_albanese.tex'
    text=m.read(m.ROOT/bpa).decode()
    header='\n'.join(text.splitlines()[:90])+'\n'
    source_read=m.TOME/'records/derivations/CH04_AUXILIARY_PRODUCTION_REVIEW01_2026-12-06.json'
    sga_path=m.ROOT/'source/latex_sources/SGA1_EN/01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex'
    sga_bytes=m.read(sga_path)
    complete_recent=['IDX-05391','IDX-06097','IDX-05802','IDX-02253','IDX-00114','IDX-07193','IDX-01928','IDX-02024','IDX-05716','IDEA-39a6aac6a9202bf0','IDEA-0930a4b078fa6d4d','IDEA-8afd6bb83a6aa972','IDEA-1465df856de8f1c4','IDEA-e74a6f43d96d2693']
    prefix700=['IDX-00329','IDX-00359','IDX-00386','IDX-00390','IDX-02263','IDX-02316','IDX-02319','IDX-02330','IDX-02346','IDX-02347','IDX-04355','IDX-04383','IDX-04398','IDX-04498','IDX-04593','IDX-04907','IDX-05810','IDX-05868']
    prefix1400=['IDX-02287','IDX-02389','IDX-02464']
    payloads['POST_RESUMPTION_READING.json']={
      'purpose':'Source/statement comparison after earlier freezes; no new blind reproof.',
      'complete_available_raw_or_isolated_witnesses':[{'row_id':rid,'source_id':by_id[rid]['source_id'],'raw_sha256':m.digest(by_id[rid]['statement'])} for rid in complete_recent],
      'new_selected_prefix':{'row_id':'IDX-05372','limit':'Complete statement prefix before begin-proof; its proof body not read in this pass.'},
      'prefixes_only':[{'row_id':rid,'characters_at_most':700} for rid in prefix700]+[{'row_id':rid,'characters_at_most':1400} for rid in prefix1400],
      'other_prior_bounded_exposure':'Earlier selected witnesses and incidental prefixes remain as recorded in EXPOSURE.json and the preserved memory packet. Truncated unseen outputs are not claimed read.',
      'inherited_picard_chapter':{'path':bpa,'read_lines':[1,90],'excerpt':header,'excerpt_sha256':m.digest(header),'whole_file_sha256':m.digest(m.read(m.ROOT/bpa)),
         'incidental_proof_exposure':'Lines 65–90 include the divisor/Hom proof, seesaw, numerical-to-algebraic multiple argument and Hom torsion-freeness. These are disclosed exposure, not a fresh source-audited admission.'},
      'C4b_original_locators':[r for r in locators if r['row_id'] in ['IDX-00530','IDX-00531','IDX-00532','IDX-05802']],
      'C4b_exact_witness':{'row_id':'IDX-05802','text':by_id['IDX-05802']['statement'],'sha256':m.digest(by_id['IDX-05802']['statement']),
        'field_limit':'Raw statement says over k; unavailable original chapter context not inferred. Later inherited Picard chapter explicitly assumes algebraically closed k with chosen base points.',
        'orientation':'Original u_Z:B_X -> A_Y; root reverse-direction Picard-to-Albanese map is u_Z^dual. Retain T_l(u_Z^dual)(-1), inverse transpose, and target quotient by torsion.'},
      'SGA1_incidental_bounded_read':{'path':str(sga_path.relative_to(m.ROOT)),'whole_file_sha256':m.digest(sga_bytes),'lines':[22420,22525],
         'scope':'Picard/fundamental-group discussion, G_a Frobenius, Artin–Schreier; not used for relative Frobenius. The whole-file hash is computational, not a full-reading claim.'},
      'later_primary_audit_receipt':{'path':str(source_read.relative_to(m.TOME)),'sha256':m.digest(m.read(source_read))},
      'no_optional_mathematical_computations_run':True}
    payloads['EXPOSURE.json']['not_claimed'][0]='The initial placement draft had only the separately disclosed Milne metadata opening. Later Milne theorem passages and Stacks local proofs were opened during the auxiliary audit; those complete exposure records are bound separately and are not backdated.'
    payloads['EXPOSURE.json']['later_bounded_review']='See POST_RESUMPTION_READING.json and PENDING_AUXILIARY_DESTINATIONS.json for the complete root-candidate reading and later source audit.'
    payloads['SOURCE_CREDIT.json']['later_auxiliary_source_audit']=receipt['citation_audit']
    payloads['SOURCE_CREDIT.json']['later_source_scope']='The six current production keys are unchanged. Additional verified locators serve separately reviewed candidates and remain root-owned bibliography obligations.'
    payloads['COVERAGE_CONTROLS.json']['direct_original_aliases_checked_against_complete_inventory']=True
    payloads['COVERAGE_CONTROLS.json']['direct_isolated_statement_equalities_checked_against_complete_inventory']=True
    assert m.normalized('r(d-r+1)')!=m.normalized('r(d-r)')
    payloads['COVERAGE_CONTROLS.json']['adverse_changed_classical_coefficient_rejected']=True
    summary['counts']['direct_original_source_aliases']=len(direct_aliases)
    summary['counts']['direct_isolated_statement_equality_hits']=len(equality_hits)
    summary['counts']['separately_reviewed_production_candidates']=len(production_candidates)
    summary['counts']['unresolved_direct_alias_or_exact_equality_hits']=0
    summary['post_resume_reading']='Bounded exact clause review and separately frozen auxiliary production/source audit, fully disclosed; no all-statements reading claim.'
    FINAL.update(summary)
    return summary,payloads,census,candidates

m.build=build
if __name__=='__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        m.main()
    print(json.dumps(FINAL,ensure_ascii=False,indent=2))
    receipt=m.OUT/'FREEZE_RECEIPT.json'
    if receipt.exists(): print('FROZEN_RECEIPT',str(receipt),hashlib.sha256(receipt.read_bytes()).hexdigest())
