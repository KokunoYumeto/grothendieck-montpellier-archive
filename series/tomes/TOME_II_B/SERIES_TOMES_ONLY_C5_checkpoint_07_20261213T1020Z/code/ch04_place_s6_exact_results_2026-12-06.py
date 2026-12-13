"""Place only the fully reviewed S6 statements and their exact current clauses.

Unchanged logical CSV records remain byte-identical. Prior check-event bytes
are a prefix. This is a result-level placement, never a Chapter 4 admission.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, os, re, shutil

R=Path(__file__).resolve().parents[1]
OUT=R/'records/CH04_S6_PLACEMENT_2026-12-06'
assert not OUT.exists()
NOW=datetime.now(timezone.utc).isoformat()
MODEL='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; same-model work; no human verification'
def sha(data): return hashlib.sha256(data).hexdigest()
def canon(x): return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def readtable(path):
    data=path.read_bytes(); text=data.decode()
    physical=io.StringIO(text,newline='').readlines()
    reader=csv.DictReader(io.StringIO(text,newline=''),delimiter='\t')
    fields=reader.fieldnames
    start=reader.line_num
    header=''.join(physical[:start])
    rows=[]; chunks=[]
    for row in reader:
        stop=reader.line_num
        rows.append(row); chunks.append(''.join(physical[start:stop])); start=stop
    assert header+''.join(chunks)==text
    return data,fields,rows,header,chunks
def serialized(rows,fields):
    s=io.StringIO(newline='')
    w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n')
    w.writerows(rows); return s.getvalue()
inv,fields,rows,header,chunks=readtable(R/'INVENTORY.tsv')
assert sha(inv)=='7ad79bfe4827a945d9841ccfff2dae38990fc90ec4318346f263e42503eac49c'
assert len(rows)==9725
events,efields,erows,_,_=readtable(R/'CHECK_EVENTS.tsv')
assert sha(events)=='67f0f8784b9a6d84fb4b85f801ca5ee7e4dcbe3d3cd46db83e3545d71e0c7175'
assert len(erows)==18551
master={r['row_id']:r for r in rows}
assert master['IDX-06628']['statement']==master['IDX-07466']['statement']
assert master['IDX-07170']['statement']==master['IDX-07971']['statement']
texpath=R/'chapters/04_incidence_picard.tex'; tex=texpath.read_text()
formal=[]
pat=r'\\begin\{(lemma|corollary|theorem|proposition|example|remark)\}(?:\[[^\]]*\])?.*?\\end\{\1\}'
for m in re.finditer(pat,tex,re.S):
    lab=re.search(r'\\label\{([^}]+)\}',m[0])
    assert lab
    formal.append({'kind':m[1],'label':lab[1],'statement':m[0],
                   'first_line':tex[:m.start()].count('\n')+1,
                   'last_line':tex[:m.end()].count('\n')+1,
                   'statement_sha256':sha(m[0].encode())})
assert len(formal)==14 and len({f['label'] for f in formal})==14
visual=R/'records/layout/ch04_incidence/final/VISUAL_REVIEW.json'
assert visual.is_file()
for name,expected in [('TOME.pdf','5848d7e2c809bdc153f27664a1c2f0308d3d10bdf987ba36b275b55f44e0641b'),
                      ('TOME_WITH_HIS_TEXT.pdf','f66ec10771751aaa4a0c6a87daa15e82b9ddfb437083c70b6a17f32246556ece')]:
    assert sha((R/name).read_bytes())==expected
records=[
'records/derivations/ch04_root_incidence_before_comparison.md',
'records/derivations/ch04_incidence_clean_initial_2026-12-05.md',
'records/derivations/ch04_incidence_clean_proof_2026-12-05.md',
'records/derivations/ch04_incidence_clean_exposure_2026-12-05.md',
'records/CH04_INCIDENCE_ROOT_COMPARISON.json',
'records/CH04_S6_ROOT_PRODUCTION_AND_CREDIT_REVIEW_2026-12-06.md',
'records/derivations/ch04_root_incidence_two_corollaries_2026-12-06.md',
'records/layout/ch04_incidence/final/VISUAL_REVIEW.json']
record_hashes={p:sha((R/p).read_bytes()) for p in records}
assert record_hashes[records[0]]=='835e083e3fd4ec7de77e2c2f059035c28713bfc2218aa455832b9ec0048046cd'
assert record_hashes[records[1]]=='92f274813f3eb42ae346c829d88f513c4329cbf4d6422e58f863796d7a14d41a'
assert record_hashes[records[2]]=='19fd800bab30e6cb33b2ab8c69af6a7fc2567459545b8480e1f47be48626f44d'

prefix='TOME-II-B-CH04-S6-'
main_ids=['E:VOL_III_A_MOTIVES:lem-height-incidence-detection',
          'E:VOL_III_A_MOTIVES_papers:lem-height-incidence-detection',
          'E:VOL_III_A_MOTIVES:thm-height-hyperplane',
          'E:VOL_III_A_MOTIVES_papers:thm-height-hyperplane',
          'SOURCE001:B-LA:incidence-detection']
new_events=[]
def event(suffix,typ,outcome,record,provenance,source_ids):
    eid=prefix+suffix
    new_events.append(dict(zip(efields,[eid,'CH04:S6',NOW[:10],MODEL,typ,outcome,record,
                                      provenance,';'.join(source_ids)])))
    return eid
ev_root=event('root-initial','targeted proof check',
 'Root derivation frozen before inherited proof comparison; normalized lowering, integral divisor detection, family closure and axis absorption.',
 records[0],'Current-run derivation; exact later exposures remain in the comparison record.',main_ids)
ev_second=event('separate-reproof','independent re-proof',
 'Separate same-model worker derived the three ranges and full smooth-axis route from the standalone statement. Later finite-data descent was developed after disclosed generic root feedback and primary readings.',
 records[2]+';'+records[3],
 'Initial statement-only freeze 2026-12-05T23:34:06Z. Final proof 2026-12-05T23:52:54Z. No prohibited project proof was read. The later completion is not called wholly unassisted.',main_ids)
ev_compare=event('source-and-primary','targeted proof check',
 'Exact inherited statement/proof comparison, Saito closed-embedding test, finite norm multiplicities, blowup absorption, and primary-extension trace existence checked at recorded locators.',
 records[4]+';'+records[5],'Source-informed comparison after derivations; earlier checks retained.',main_ids)
ev_prod=event('complete-production','targeted proof check',
 'Full production proof and finite-data appendix reviewed; parameter-component and abelian-ambient corollaries separately derived and checked.',
 records[5]+';'+records[6],'All actual proof exposures are disclosed. Classical abelian Lefschetz input credited to Kunnemann.',main_ids)
ev_visual=event('dual-visual','used and rechecked in this run',
 'Both editions compiled and the actual final contact sheets inspected. Accepted PDFs have 360 and 365 pages; no unresolved references or overflow above the recorded threshold.',
 records[7],'Typesetting verification only; not a new mathematical reproof.',main_ids)
ev_context=event('idea-context','used and rechecked in this run',
 'The B-LA:incidence IDEA was read in full. Supplied French scans 14:040–042 concern Tate and divisor-generated classes and serve only as a crosslink, not as the source of the incidence fixed-part theorem.',
 'records/CH04_S6_PLACEMENT_2026-12-06/IDEA_CONTEXT.json',
 'Supplied French transcription read; no new facsimile inspection. Exact source and hashes retained.',
 [master['IDEA-fe4e831280782a06']['source_id']])
ev_controls=event('adverse-controls','targeted proof check',
 'The type-(3,3) curve on a product of elliptic curves has genus 10, versus ambient Picard dimension 2, rejecting a middle-range isogeny claim. For x^p-t, geometric pullback multiplicity p rejects support-only multiplicity one.',
 'chapters/04_incidence_picard.tex#ex:ch04-middle-incidence-not-isogeny;chapters/04_incidence_picard.tex#ex:ch04-incidence-inseparable-norm',
 'Known-case and explicit scheme controls proved in the text; no unperformed numerical execution claimed.',main_ids)
assert not ({e['event_id'] for e in erows}&{e['event_id'] for e in new_events})
base_events=[ev_root,ev_second,ev_compare,ev_prod,ev_visual,ev_controls]
detection=['lem:ch04-divisor-family-detection','lem:ch04-incidence-odd-detection','cor:ch04-incidence-parameter-detection']
restriction=['thm:ch04-incidence-hyperplane-restriction','thm:ch04-incidence-smooth-axis-fixed-part',
             'cor:ch04-incidence-abelian','prop:ch04-incidence-finite-inseparable-descent']
mapping={
 'IDX-06628':('cor:ch04-incidence-parameter-detection',detection,
 'proved at the exact incidence-Picard scope; inherited checks retained',
 'The H1(parameter) Kunneth component determines the isogeny-category homomorphism, and vanishing odd cohomology forces the incidence Picard variety to vanish. Integral tests are used after one denominator is cleared.'),
 'IDX-07466':('cor:ch04-incidence-parameter-detection',detection,
 'proved; duplicate merged into IDX-06628 with this occurrence and all inherited checks retained',
 'The complete statement equals IDX-06628. The same proof is printed once, and this separate source version and both of its inherited events are retained.'),
 'IDX-07170':('thm:ch04-incidence-hyperplane-restriction',restriction,
 'proved under the stated algebraic unit-lowering hypothesis; inherited checks retained',
 'All three 2i/n ranges, the full smooth-axis fixed part, finite purely inseparable descent with enlargement independence, and the abelian specialization are proved. The middle range is finite kernel only.'),
 'IDX-07971':('thm:ch04-incidence-hyperplane-restriction',restriction,
 'proved; duplicate merged into IDX-07170 with this occurrence and all inherited checks retained',
 'The complete statement equals IDX-07170. The same complete result is printed once, with its fixed-part, descent and abelian clauses separately anchored.'),
 'SOURCE001-8f0b4d3e07e12d01':('cor:ch04-incidence-parameter-detection',detection,
 'proved at the incoming parameter-family and rational Poincare-multiplicity scope',
 'The divisor-test lemma, odd-action lemma and parameter corollary supply the complete incoming clause. The rational universal family induces identity after its Poincare multiplicity is divided; no universal regular representative in arbitrary codimension is substituted.'),
 'IDEA-fe4e831280782a06':('thm:ch04-incidence-hyperplane-restriction',detection+restriction+['lem:ch04-incidence-axis-absorption'],
 'mathematical idea fulfilled at the printed hypotheses; manuscript crosslink identified as contextual',
 'The H1 test, all three restriction ranges, exact smooth-axis constant part, ambient/axis splitting and Lambda-kappa absorption are printed. Rational radicial cycle transfer is distinguished from the separately proved finite-data descent of the quotient. Supplied French 14:040–042 is a Tate/divisor crosslink only; this modern theorem is not attributed to those pages.')}
amended={}; amendments=[]; occurrence=[]
for rid,(lab,labs,status,reason) in mapping.items():
    old=master[rid]; new=dict(old)
    try: checks=json.loads(old['checks'])
    except (ValueError,TypeError): checks={'retained_previous_checks':old['checks']}
    if not isinstance(checks,dict): checks={'retained_previous_checks':old['checks']}
    prior=checks.get('current_run_events',[])
    if not isinstance(prior,list): prior=[prior]
    assigned=base_events+([ev_context] if rid.startswith('IDEA-') else [])
    checks['current_run_events']=list(dict.fromkeys(prior+assigned))
    checks['chapter4_current_scope']='Only this exact statement and its explicit label list; no broader all-ample, actual-Ab2 or universal-regular-representative claim.'
    new.update(place='Chapter 4: incidence Picard restriction and smooth-axis constant parts',
               printed_label=lab,status=status,checks=canon(checks),
               credited_to='Our derivation and separate same-model reproof; Saito (1979) for the classical incidence quotient; Kunnemann (1993) for abelian Lefschetz operators; foundational inputs cited at exact locators',
               reason=reason+' Exact evidence and clause labels: records/CH04_S6_PLACEMENT_2026-12-06/OCCURRENCE_BINDINGS.json. No literature-priority claim.')
    for key in ['row_id','source','source_id','kind','statement']: assert new[key]==old[key]
    amended[rid]=new
    amendments.append({'row_id':rid,'operation':'place exact reviewed S6 occurrence; preserve inherited checks',
                       'before_sha256':sha(canon(old).encode()),
                       'set':{k:new[k] for k in fields if new[k]!=old[k]},
                       'applied_utc':NOW,'chapter_admission':False})
    occurrence.append({'row_id':rid,'source_id':old['source_id'],'primary_label':lab,
                       'all_labels':labs,'statement_sha256':sha(old['statement'].encode()),
                       'previous_checks_sha256':sha(old['checks'].encode()),
                       'current_events':assigned,'decision':reason})
existing_labels={
 'cor:ch04-incidence-parameter-detection':['IDX-06628','IDX-07466','SOURCE001-8f0b4d3e07e12d01'],
 'thm:ch04-incidence-hyperplane-restriction':['IDX-07170','IDX-07971','IDEA-fe4e831280782a06'],
 'thm:ch04-incidence-smooth-axis-fixed-part':['IDX-07170','IDX-07971','IDEA-fe4e831280782a06'],
 'cor:ch04-incidence-abelian':['IDX-07170','IDX-07971']}
added=[]; current=[]
for f in formal:
    lab=f['label']
    if lab in existing_labels:
        destinations=existing_labels[lab]
    else:
        rid='CUR-CH04-'+sha(lab.encode())[:16]; assert rid not in master
        typ=f['kind']
        status=('scope limitation proved and explicitly recorded' if typ=='remark' else
                'explicit counterexample/control proved at its stated scope' if typ=='example' else
                'proved at the exact printed hypotheses')
        added.append(dict(zip(fields,[rid,'chapters/04_incidence_picard.tex:'+str(f['first_line']),
          'CH04-CURRENT:'+lab,typ,f['statement'],'Chapter 4: checked incidence construction',lab,status,
          canon({'current_run_events':base_events,'inherited_events':[]}),
          'Current derivation; classical ingredients credited in the printed proof; no priority claim',
          'Exact current statement SHA256 '+f['statement_sha256']+'. Complete proof, primary-source and dual-layout records are listed in the S6 placement receipt. This is an auxiliary current clause, not a new claim of literature novelty.'])))
        destinations=[rid]
    current.append({**f,'inventory_destinations':destinations})
assert len(added)==10
# The stronger adjacent statements remain untouched, including the actual Ab2/K variant.
assert 'IDX-07679' not in amended
new_chunks=[]
for row,chunk in zip(rows,chunks):
    new_chunks.append(serialized([amended[row['row_id']]],fields) if row['row_id'] in amended else chunk)
new_inv=(header+''.join(new_chunks)+serialized(added,fields)).encode()
new_event_data=events+serialized(new_events,efields).encode()
assert new_event_data.startswith(events)
parsed=list(csv.DictReader(io.StringIO(new_inv.decode(),newline=''),delimiter='\t'))
assert len(parsed)==len(rows)+len(added)
for old,new in zip(rows,parsed):
    assert old['statement']==new['statement']
    if old['row_id'] not in amended: assert old==new
OUT.mkdir()
history=R/'records/history/ch04_s6_placement_20261206'
history.mkdir()
protected=['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl',
           'NEW_FINDINGS.md','DECISIVE_STEPS.md','NOTATION.md','REPORT.md',
           'records/HOW_THE_RUN_WORKED.md','OPEN_DECISIONS.md']
before={}
for name in protected:
    p=R/name; before[name]=sha(p.read_bytes())
    dest=history/name; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(p,dest)
source_paths=[R.parent/'source/his_french/14'/('14_scan'+str(n)+'.tex') for n in [40,41,42]]
# Source filenames are zero-padded.
source_paths=[R.parent/'source/his_french/14'/f'14_scan{n:03d}.tex' for n in [40,41,42]]
idea_path=R.parent/'source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_lefschetz_algebras/IDEAS.tsv'
context={'utc':NOW,'reader':MODEL,'opened_scope':'All three supplied French transcription files and the entire 12-row IDEA table were actually read.',
         'sources':[{'path':str(p),'sha256':sha(p.read_bytes())} for p in source_paths+[idea_path]],
         'decision':'14:040–042 concerns Tate and decomposable classes on powers of elliptic curves. It is a contextual divisor/Tate crosslink, not a statement or proof of the incidence hyperplane theorem.',
         'facsimile_inspection':False,'original_source_files_copied_into_deliverable':False}
(OUT/'IDEA_CONTEXT.json').write_text(json.dumps(context,indent=2,ensure_ascii=False)+'\n')
bindings={'utc':NOW,'occurrences':occurrence,
 'structural_binding':{'occurrence_id':'STMT-e36b94f17cec2d7a','unit':'U0839',
  'source_statement_sha256':'49d9b3eb1af3440264cf5405e9ab4d8644da488a24ecebdec41211a29dc2a6b9',
  'inventory_rows':['IDX-07170','IDX-07971'],'all_labels':restriction,
  'decision':'Exact full source statement is covered. Immutable documentary freeze is unchanged; this is its later proof binding.'},
 'outside_scope':[{'row_id':'IDX-07679','reason':'Abelian-type motives, all powers, numerical=homological and every ample class require their own proof.'},
 {'occurrence_id':'STMT-91a5505d2a3dd7a0','unit':'U0842','reason':'Actual Ab2 and trace over K itself without B or purely inseparable passage remain a distinct target.'}],
 'current_formal_statements':current,'chapter_admission':False}
(OUT/'OCCURRENCE_BINDINGS.json').write_text(json.dumps(bindings,indent=2,ensure_ascii=False)+'\n')
for name,data in [('INVENTORY.tsv',new_inv),('CHECK_EVENTS.tsv',new_event_data)]:
    temp=R/(name+'.s6.tmp'); temp.write_bytes(data); os.replace(temp,R/name)
with (R/'records/INVENTORY_AMENDMENTS.jsonl').open('a') as f:
    for a in amendments: f.write(json.dumps(a,ensure_ascii=False)+'\n')
    for row in added:
        f.write(json.dumps({'row_id':row['row_id'],'operation':'append exact checked S6 auxiliary clause',
                           'set':row,'applied_utc':NOW,'chapter_admission':False},ensure_ascii=False)+'\n')
appendices={
'NEW_FINDINGS.md':"""
## Chapter 4: incidence results at their checked scope

The parameter-component detection corollary, the three hyperplane-restriction ranges, and the full smooth-axis constant-part theorem are now bound to their exact original and incoming occurrences. The integral test kernel, rational Poincare multiplicity, scheme-theoretic norm length, zero-dimensional-axis case, and finite descent of the actual regular quotient are explicit. Saito's classical construction and Kunnemann's abelian Lefschetz operators are credited; no priority claim is made. The all-ample abelian-type result and the actual codimension-two trace over the imperfect field remain separate obligations.

The independently checked general-weight error correction in Katz (2004), Lemma 2.1.5, p.541, is recorded at prop:ch04-katz-moment-exponent in the reviewed axis candidate. The rank-one Tate sheaf with error equal to its trace gives normalized second moment four in place of one. The sufficient error exponent is w/2−1/2. The weight-zero application used here satisfies the printed bound. Its production integration and typesetting are still pending; see the exact root exponent review and BigInt control.
""",
'DECISIVE_STEPS.md':"""
## Chapter 4: incidence restriction and smooth-axis constant parts

The restriction theorem stands on detecting the incidence homomorphism by its odd cohomological action, with integral divisor tests after a single denominator is cleared. The normalized unit lowering then supplies the exact three degree ranges. The type-(3,3) curve on an elliptic product has genus 10 and ambient Picard dimension 2; it rejects the stronger middle-range isogeny statement.

The fixed-part theorem stands on closing a rational family on the smooth blowup and absorbing its exceptional H^(n−3) contribution by Lambda composed with the axis Gysin map. The zero-dimensional axis is checked separately. For inseparable descent, x^p−t pulls back to a point of multiplicity p; setting that multiplicity to one fails the cycle identity. The finite-data appendix descends the actual closed Picard test and the regular family maps, so it does not assume descent from rational cycles alone. The root derivation, separate same-model reproof, disclosed later finite-data completion, exact primary comparison and both-edition visual gate have separate events in the S6 placement packet. These examples test the decisive mechanisms; no unperformed computation is claimed.
""",
'NOTATION.md':"""
## Chapter 4 incidence conventions

| Notation | Meaning and precise scope |
|---|---|
| P^i(X) | Incidence Picard variety supplied by the common kernel of integral divisor-valued tests; arbitrary universal regular representatives are not substituted. |
| Lambda | Algebraic unit lowering: L^a v maps to L^(a−1)v, rather than the weighted sl2 lowering. |
| B(X) in this section | The explicit algebraicity of the normalized lowering used in the theorem; no Hodge-positivity hypothesis is inserted. |
| Constant trace | The image of the K/k-trace after the specified finite purely inseparable descent, compared in the isogeny category. |
| Radicial degree | Scheme-theoretic degree, including inseparable length, in both push-pull composites. |
| Axis contribution | The exceptional odd cohomology absorbed after closure on the blowup; the identity is asserted on cohomology and incidence homomorphisms. |
""",
'REPORT.md':f"""
## Exact S6 result placement — {NOW}

Six existing inventory occurrences have been placed with their complete clauses and retained inherited checks. Ten current auxiliary statements and seven precisely scoped events have been added. All 9,725 previous rows remain, every original statement is unchanged, and unaffected logical records are byte-identical. The two duplicate paper versions retain their own histories and exact survivor IDs. The source structural occurrence U0839 is bound to the same full theorem; U0842 and IDX-07679 remain outside this placement. The historical 14:040–042 reference is a verified transcription crosslink only. Both incidence editions were already visually accepted. Chapter 4 remains the sole active chapter and is not admitted.
""",
'records/HOW_THE_RUN_WORKED.md':f"""
## S6 inventory placement — {NOW}

The root first froze a derivation and then compared a separate same-model proof whose first version was statement-only. The worker's later finite-data descent followed disclosed generic feedback and primary-source readings; that chronology is retained. Full source comparison and dual visual acceptance preceded the present exact six-row placement. The original French 14:040–042 transcription was reopened to distinguish its Tate/divisor context from the modern incidence theorem. Immutable source-review freezes remain unchanged and receive a separate later proof binding.
""",
'OPEN_DECISIONS.md':"""
## Chapter 4 state after exact incidence placement

The S6 incidence and smooth-axis claims are placed at their stated scopes. The stronger abelian-type/all-ample theorem and actual Ab2/K trace variant still require separate arguments. The unrestricted fresh quaternionic reproof remains open. Surface and axis production integration, their complete occurrence comparisons, the broader Chapter 4 obligations, and the chapter admission gate remain active.
"""}
for name,body in appendices.items():
    with (R/name).open('a') as f: f.write('\n'+body.strip()+'\n')
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
after={name:sha((R/name).read_bytes()) for name in protected}
receipt={'utc':NOW,'model':MODEL,'chapter_admitted':False,
 'inventory_before_rows':len(rows),'inventory_after_rows':len(parsed),'amended_existing_rows':list(mapping),
 'new_auxiliary_rows':[r['row_id'] for r in added],'events_before':len(erows),
 'events_after':len(erows)+len(new_events),'new_event_ids':[e['event_id'] for e in new_events],
 'all_original_statements_retained':True,'unaffected_logical_csv_records_byte_identical':True,
 'previous_event_bytes_prefix_preserved':True,'before_sha256':before,'after_sha256':after,
 'proof_record_hashes':record_hashes,'production_sha256':sha(texpath.read_bytes()),
 'source_freezes_unchanged':True,'stronger_adjacent_claims_not_admitted':True}
(OUT/'RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(receipt,indent=2,ensure_ascii=False))
