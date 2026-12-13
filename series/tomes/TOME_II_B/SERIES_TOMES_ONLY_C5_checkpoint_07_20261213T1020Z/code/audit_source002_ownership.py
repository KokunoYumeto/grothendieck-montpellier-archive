#!/usr/bin/env python3
"""Telegram002 source-ownership audit. Read-only with respect to all masters."""
import csv, json, hashlib, re
from pathlib import Path
from collections import defaultdict, Counter
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[2];BOOK=ROOT/'TOME_II_B';OUT=BOOK/'records'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def table(p):return list(csv.DictReader(Path(p).open(),delimiter='\t'))
def write(name,rows,fields=None):
 p=OUT/name
 with p.open('w',newline='')as f:
  w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
 return p
master=table(BOOK/'INVENTORY.tsv');byrow={r['row_id']:r for r in master};byeid={r['source_id']:r for r in master}
events=table(BOOK/'CHECK_EVENTS.tsv')
integration=[(i,json.loads(l))for i,l in enumerate((ROOT/'source/index/STACKS_INTEGRATION.jsonl').open(),1)]
units={r['id']:(i,r)for i,r in enumerate(map(json.loads,(ROOT/'source/index/LIBRARY_UNITS.jsonl').open()),1)}
known=[(i,r)for i,r in integration if r.get('origin')=='known']
lit=table(BOOK/'LITERATURE.tsv');litby={r['identifier']:r for r in lit}
ch1=table(OUT/'CH01_KNOWN_RESULT_INVENTORY_CENSUS.tsv')
ch2=table(OUT/'CH02_ADMISSION_KNOWN_DECISIONS.tsv')
before={n:sha(BOOK/n)for n in['INVENTORY.tsv','CHECK_EVENTS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl']}

# These are explicit local project work identities, not a title-word heuristic.
# Every attribution is accompanied by its exact library-unit model/run/path.
own_refs={
 'HodgeEffectiveArchive':'HODGE_EFFECTIVE project work',
 'HodgeEffectiveOnePrime':'HODGE_EFFECTIVE UNFILED-C project paper',
 'C44PosArchive':'C44_POS project work',
 'DegreesTheta2026':'DEG_L project work',
 'HodgeDivisionEffectiveArchive':'HODGE_DIVISION project research',
 'HodgeUniformFinite':'HODGE_EFFECTIVE UNFILED-A project paper',
 'SignNextArchive':'SIGN_NEXT project work',
 'ResearchSa05Archive':'RESEARCH_SA05 project archive work',
 'HodgeDivisionSocleArchive':'HODGE_DIVISION project socle work',
 'IntegratedDerhamAdditions':'project integration de Rham additions',
 'HodgeSignArchive':'HODGE_SIGN project work',
 'HodgeEffectiveUniform':'HODGE_EFFECTIVE UNFILED-A project paper',
 'HodgeDivisionBranchArchive':'HODGE_DIVISION project branch work',
 'SimplyConnectedTate2026':'own public2612.00004v3; title note33–38 explicitly GPT-6 Astra and Claude Opus5.5; ownership resolution receipt preserved'}
external_same={
 'DeligneWeilII1980':'Other-author work candidate: Deligne, Weil II; exact current claim match remains pending.',
 'DYuan2021Hodge':'Other-author work candidate in integration; author/title/version must still be resolved for exact claim.',
 'MilneMot94':'Other-author work candidate: Milne, Motives over finite fields; exact current claim match remains pending.',
 'KahnFiniteAbelian':'Other-author work candidate: Kahn; exact edition and claim scope remain pending.'}
pending_ref='SimplyConnectedTate2026'

reference_rows=[];integration_rows=[]
for line,s in known:
 m=byeid[s['eid']];uli,u=units[s['eid']]
 own=[x for x in s.get('literature',[])if x.get('relation')=='same'and x['ref']in own_refs]
 ext=[x for x in s.get('literature',[])if x.get('relation')=='same'and x['ref']in external_same]
 unresolved=[x for x in s.get('literature',[])if x.get('relation')=='same'and x['ref']not in own_refs|external_same]
 assert own,('missing explicit own source',s['eid'])
 assert u.get('model')=='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
 for j,x in enumerate(s.get('literature',[]),1):
  ref=x['ref']
  owner=('ours: '+own_refs[ref])if ref in own_refs else external_same.get(ref,
    'specific reference ownership unresolved from key; no known-result promotion'if ref==pending_ref else
    'input/related citation only; ownership and exact match not promoted by this relation')
  reference_rows.append(dict(integration_line=line,eid=s['eid'],reference_number=j,
   ref=ref,locator=x.get('locator',''),relation=x.get('relation',''),ownership=owner,
   matching_project_unit_line=uli,project_model=u.get('model',''),project_run=u.get('run',''),
   project_source_path=u.get('chapter',''),project_source_line=u.get('line',''),
   result_identity_limit='Only a same-relation other-author source opened and matched could replace the full project-result proof obligation; uses/related is not identity.'))
 printed=m['printed_label']!='not printed'
 decision=('ours; complete current Chapter1 proof already printed; no cited-only rollback indicated'
    if printed else 'ours source witness; retain condition1 full-proof obligation; pending current review')
 integration_rows.append(dict(row_id=m['row_id'],eid=s['eid'],integration_line=line,
   title=s.get('title',''),inherited_origin=s['origin'],
   explicit_own_same_references_json=json.dumps(own,ensure_ascii=False),
   other_author_same_candidates_json=json.dumps(ext,ensure_ascii=False),
   unresolved_same_references_json=json.dumps(unresolved,ensure_ascii=False),
   library_unit_locator=f'source/index/LIBRARY_UNITS.jsonl:{uli}',
   prior_project_model=u.get('model',''),prior_project_run=u.get('run',''),
   prior_project_path=u.get('chapter',''),prior_project_line=u.get('line',''),
   current_status=m['status'],printed_label=m['printed_label'],
   current_external_exact_match='none claimed for the complete inherited statement by this ownership audit; explicit external same candidates retained for later source review',
   current_proof_evidence=('records/ABSTRACT_KERNEL_INDEX_MAPPING.tsv; records/CH01_FINAL_ADMISSION_RECEIPT.json; chapter thm:special-bivariant-equivalence; current source comparison'if printed else 'not currently admitted'),
   ownership_decision=decision,
   specific_reason=f'{s["eid"]}: the integration calls this known by reference to '+', '.join(x['ref']+' at '+x.get('locator','')for x in own)+
      '; the corresponding exact unit records '+u.get('model','')+' and run '+u.get('run','')+'. External uses/related citations do not make this whole project result a known theorem.',
   proposed_action=('Clarify prior-project attribution in credited_to/reason; retain existing proved status and complete proof.'if printed else
    'Append documentary ownership clarification; preserve exact inherited event/origin and pending status. Complete the source-specific proof before admission.'),
   master_mutation='none'))

# Current admitted atoms: normalize existing exact ownership/primary receipts.
atoms=[];atom_by={};direct=defaultdict(list)
for chapter,rr in[(1,ch1),(2,ch2)]:
 for r in rr:
  aid=r.get('proposed_source_id')or r['known_atom_id']
  credit=r.get('credited_to')or r.get('credit','')
  keys=r.get('citation_keys','')
  resolved=[]
  for k in keys.split(';'):
   if k in litby:resolved.append(litby[k]['authors'])
  if credit.startswith('BCE-')and credit in litby:credit=litby[credit]['authors']
  if credit=='BCE-StacksBlowupGeometry':
   credit='The Stacks Project Authors; exact opened primary tags02OS and0FUT'
  a=dict(atom_id=aid,chapter=chapter,other_author_credit=credit,
   bibliography_authors=' | '.join(dict.fromkeys(resolved)),
   statement_scope=r.get('statement')or r['statement_and_hypotheses'],
   exact_primary_locator=r.get('primary_locator')or r['exact_primary_locator'],
   primary_url=r.get('url')or r.get('primary_urls',''),
   actual_opening_scope=r.get('opening_provenance')or r.get('actual_opening_scope',''),
   original_receipt_ids=r.get('primary_receipt_ids',''),
   source_sha256=r.get('source_sha256',''),
   qualification=r.get('qualification',''),
   current_targets=r.get('printed_labels')or r.get('current_anchor_labels',''),
   ownership='other-author literature at the exact recorded primary scope; local deductions remain separately proved',
   audit_basis='The named author/source/locator and existing actual-opening receipt were read in the current ownership audit. This does not claim another full-paper reading or broaden that receipt.',
   master_mutation='none')
  assert not re.search(r'GPT|Claude|Codex|Astra|Gemini|Kokuno|the research project|OpenAI',credit,re.I),(aid,credit)
  atoms.append(a);atom_by[aid]=a
  for rid in re.findall(r'(?:IDX-\d+|DRAFT-[a-f0-9]+|LIT-[A-Za-z0-9-]+)',r.get('existing_inventory_row','')):
   direct[rid].append(aid)
  rid=r.get('destination_inventory_row','')
  if rid:direct[rid].append(aid)
  if aid in byeid:direct[byeid[aid]['row_id']].append(aid)

# Explicit per-source matches, reviewed as exact clause scopes. Not label matches.
manual={
 'IDX-00467':['CH01-KNOWN:cech-limit-comparison'],
 'IDX-00468':['CH01-KNOWN:module-underlying-cohomology'],
 'IDX-00469':['CH01-KNOWN:intrinsic-flasqueness'],
 'IDX-00517':['CH02-KNOWN:roitman-prime-to-characteristic','CH02-KNOWN:roitman-characteristic-primary'],
 'IDX-00543':['CH01-KNOWN:integral-etale-exterior'],
 'IDX-00549':['CH01-KNOWN:cycle-map-compatibilities'],
 'IDX-00559':['CH02-KNOWN:ordinary-curve-parameters','CH02-KNOWN:ordinary-abelian-parameters'],
 'IDX-00674':['CH02-KNOWN:pointed-curve-chow-projectors'],
 'IDX-00685':['CH02-KNOWN:generating-curve-integral-h1'],
 'IDX-01053':['CH02-KNOWN:numerical-divisor-equivalences'],
 'IDX-02206':['CH01-KNOWN:singular-cycle-class','CH01-KNOWN:cycle-map-compatibilities'],
 'IDX-02511':['CH02-KNOWN:numerical-divisor-equivalences'],
 'IDX-02643':['CH01-KNOWN:biproduct-matrix-calculus'],
 'IDX-02694':['CH01-KNOWN:singular-cycle-class','CH01-KNOWN:cycle-map-compatibilities'],
 'IDX-02708':['CH01-KNOWN:euler-riemann-roch'],
 'IDX-02982':['CH01-KNOWN:singular-cycle-class','CH01-KNOWN:cycle-map-compatibilities'],
 'IDX-02983':['CH01-KNOWN:singular-cycle-class','CH01-KNOWN:cycle-map-compatibilities'],
 'IDX-02990':['CH01-KNOWN:biproduct-matrix-calculus'],
 'IDX-03053':['CH01-KNOWN:euler-riemann-roch'],
 'IDX-03357':['CH02-KNOWN:regular-representative-dimension'],
 'IDX-03358':['CH02-KNOWN:roitman-prime-to-characteristic'],
 'IDX-03520':['CH02-KNOWN:ordinary-curve-parameters','CH02-KNOWN:ordinary-abelian-parameters'],
 'IDX-03544':['CH02-KNOWN:generating-curve-integral-h1'],
 'IDX-03555':['CH02-KNOWN:pointed-curve-chow-projectors'],
 'IDX-03792':['CH02-KNOWN:numerical-divisor-equivalences'],
 'IDX-05403':['CH01-KNOWN:hua-special-target','CH01-KNOWN:hua-constant-counterexample','CH01-KNOWN:hua-ungraded-tensor-equivalence'],
 'IDX-05694':['CH02-KNOWN:clemens-quintic-aj-rank','CH02-KNOWN:griffiths-quintic-vanishing'],
 'IDX-05695':['CH02-KNOWN:clemens-quintic-aj-rank','CH02-KNOWN:griffiths-quintic-vanishing'],
 'IDEA-85cdb767e0fee1e9':['CH02-KNOWN:clemens-quintic-aj-rank','CH02-KNOWN:griffiths-quintic-vanishing'],
 'IDEA-c55c5c08b1582cac':['CH02-KNOWN:clemens-quintic-aj-rank','CH02-KNOWN:griffiths-quintic-vanishing'],
 'CH02-SRC-a0d1fe1a814a3721':['CH02-KNOWN:mumford-zero-cycle-unboundedness'],
 'CH02-SRC-124d1e827fd08441':['CH02-KNOWN:miniversal-cycle'],
 'CH02-SRC-de3e34ac2260b8ff':['CH02-KNOWN:regular-representative-dimension'],
 'CH02-SRC-5cff3242e177e53d':['CH02-KNOWN:regular-family-torsor'],
 'CH02-SRC-79523058289dc9e5':['CH02-KNOWN:torsor-component-descent'],
 'CH02-SRC-ee2c1e7bd940f185':['CH02-KNOWN:two-quadrics-line-rationality'],
 'CH02-SRC-752da14c13543ee8':['CH02-KNOWN:bloch-torsion-map','CH02-KNOWN:bloch-specialization','CH02-KNOWN:roitman-prime-to-characteristic'],
 'CH02-SRC-aa89e6d93da1ad0a':['CH02-KNOWN:walker-isogeny'],
 'CH02-SRC-11bbb61025f01afd':['CH02-KNOWN:integral-leading-chern'],
 'CH02-SRC-27fd430eecf95ee4':['CH02-KNOWN:numerical-divisor-equivalences'],
 'CH02-SRC-61d666028590732f':['CH02-KNOWN:clemens-quintic-aj-rank'],
 'CH02-SRC-31031bbef36f3d96':['CH02-KNOWN:miniversal-cycle'],
 'CH02-SRC-1d874011dd4ac072':['CH02-KNOWN:two-quadrics-line-rationality'],
 'CH02-SRC-34dda1f445333baf':['CH02-KNOWN:generating-curve-integral-h1'],
 # Mixed/definition/open rows mentioning known sources: preserve their actual status.
 'IDX-00513':['CH02-KNOWN:mumford-zero-cycle-unboundedness','CH02-KNOWN:regular-representative-dimension'],
 'IDX-00691':['CH02-KNOWN:pointed-curve-chow-projectors'],
 'IDX-00695':['CH02-KNOWN:clemens-quintic-aj-rank','CH02-KNOWN:griffiths-quintic-vanishing'],
 'IDX-00705':['CH02-KNOWN:fermat-quartic-ceresa','CH02-KNOWN:clemens-quintic-aj-rank'],
 'IDX-03353':['CH02-KNOWN:regular-representative-dimension'],
 'IDX-03609':['CH02-KNOWN:clemens-quintic-aj-rank','CH02-KNOWN:griffiths-quintic-vanishing'],
 'IDX-05868':['CH02-KNOWN:ordinary-abelian-parameters','CH02-KNOWN:miniversal-cycle'],
 'IDEA-00992dbe811979a0':['CH02-KNOWN:zero-fibres-nonzero-family'],
 'IDEA-3f685866cb41cf6e':['CH02-KNOWN:numerical-divisor-equivalences','CH02-KNOWN:fermat-quartic-ceresa'],
 'IDEA-284656391881715a':['CH02-KNOWN:zero-fibres-nonzero-family'],
 'IDEA-c8e303e24df4cb5b':['CH02-KNOWN:numerical-divisor-equivalences','CH02-KNOWN:fermat-quartic-ceresa'],
 'CH02-SRC-29adb9989866f6d6':['CH02-KNOWN:regular-homomorphism-definition'],
 'CH02-SRC-949c0082f5695e32':['CH02-KNOWN:regular-homomorphism-definition'],
 'CH02-SRC-ed64332abe2cfa70':['CH02-KNOWN:regular-family-torsor'],
 'CH02-SRC-59e961c8aa3d0eb3':['CH02-KNOWN:numerical-divisor-equivalences']}
for rid,aa in manual.items():direct[rid].extend(aa)

current=[];current_ids=set()
for m in master:
 if 'known'not in m['status'].lower()or m['status'].startswith('pending'):continue
 aids=list(dict.fromkeys(direct[m['row_id']]))
 assert aids,('unmatched current known row',m['row_id'])
 aa=[atom_by[x]for x in aids]
 try:checks=json.loads(m['checks'])
 except Exception:checks={}
 current_ids.add(m['row_id'])
 current.append(dict(row_id=m['row_id'],source_id=m['source_id'],status_unchanged=m['status'],
  printed_label=m['printed_label'],credited_to_unchanged=m['credited_to'],
  statement_sha256=hashlib.sha256(m['statement'].encode()).hexdigest(),
  audit_selection=('current status begins known'if m['status'].startswith('known')else
                   'mixed/defined/open/false/proved status mentions known input or known label; not a blanket known disposition'),
  exact_atom_matches=';'.join(aids),
  actual_other_author_credit=' | '.join(dict.fromkeys(x['other_author_credit']for x in aa)),
  actual_external_primary_match=' | '.join(x['atom_id']+': '+x['exact_primary_locator']for x in aa),
  opening_scope=' | '.join(x['atom_id']+': '+x['actual_opening_scope']for x in aa),
  primary_urls=' | '.join(dict.fromkeys(x['primary_url']for x in aa)),
  scope_limits=' | '.join(x['atom_id']+': '+x['qualification']for x in aa if x['qualification']),
  current_check_structure=json.dumps({k:v for k,v in checks.items()if k!='inherited_events'},ensure_ascii=False),
  ownership_decision='Other-author source supports only its matched known clause. Any current deduction, correction, missing-body limit or later clause retains the exact unchanged status.',
  cited_only_justified_solely_by_ours='no such basis found in this per-clause source audit',
  unique_reason=m['source_id']+': its admitted known clause is supported by '+', '.join(aids)+
    ', with authors/primary locators above. This decision is based on the saved exact source-specific admission and manual clause match, not on label presence or an inherited origin flag.',
  proposed_action='no mathematical status change from telegram002; preserve all scope qualifications and current proof events',
  master_mutation='none'))

auditids={r['row_id']for r in integration_rows}|current_ids
all_known_status={m['row_id']for m in master if'known'in m['status'].lower()}
collateral=[]
for rid in sorted(all_known_status-auditids):
 m=byrow[rid]
 aa=(['CH02-KNOWN:fermat-quartic-ceresa','CH02-KNOWN:clemens-quintic-aj-rank']if rid=='IDX-03648'else
     ['CH02-KNOWN:clemens-quintic-aj-rank','CH02-KNOWN:griffiths-quintic-vanishing']if rid in['IDX-02371','IDX-03607']else[])
 collateral.append(dict(row_id=rid,source_id=m['source_id'],status_unchanged=m['status'],
  printed_label=m['printed_label'],credited_to_unchanged=m['credited_to'],
  reason_for_selection='pending/later status contains known as a quoted input or as part of an identifier, not an admitted known classification',
  matched_external_input_atoms=';'.join(aa),
  source_ownership=('Grothendieck manuscript/editorial witness; stated Clemens/Bloch inputs are other-author sources at the exact atom scope'if aa else
   'Named Van Dobben de Bruyn result is a later primary-source candidate; full original statement/source match remains pending'),
  ownership_decision='Retain all pending/later/false clauses. No cited-only project result was admitted by this row.',
  proposed_action='documentary clarification only; no mathematical status change',
  master_mutation='none'))
auditids|={r['row_id']for r in collateral}
assert all_known_status<=auditids
assert len(integration_rows)==269 and len(current)==241
assert sum(m['status'].startswith('known')for m in master)==226
assert sum(r['printed_label']!='not printed'for r in integration_rows)==1
outputs=[
 write('SOURCE002_INTEGRATION_OWNERSHIP.tsv',integration_rows),
 write('SOURCE002_REFERENCE_OWNERSHIP.tsv',reference_rows),
 write('SOURCE002_CURRENT_KNOWN_OWNERSHIP.tsv',current),
 write('SOURCE002_PENDING_KNOWN_WORD_OCCURRENCES.tsv',collateral),
 write('SOURCE002_KNOWN_PRIMARY_ATOMS.tsv',atoms)]

amendments=[]
for r in integration_rows:
 amendments.append(dict(kind='proposed documentary ownership amendment',row_id=r['row_id'],eid=r['eid'],
  basis='Telegram002 and exact source/index/STACKS_INTEGRATION.jsonl:'+str(r['integration_line']),
  original_status_unchanged=r['current_status'],original_printed_label_unchanged=r['printed_label'],
  proposed_additional_reason=r['specific_reason']+' '+r['proposed_action'],
  proposed_mathematical_status_change=None,
  exact_prior_project_attribution=r['explicit_own_same_references_json'],
  receipt='records/SOURCE002_INTEGRATION_OWNERSHIP.tsv',
  approval='NOT APPLIED; requires root review'))
p=OUT/'SOURCE002_OWNERSHIP_AMENDMENTS_PROPOSED.jsonl'
p.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n'for x in amendments));outputs.append(p)

summary={
 'saved_utc':datetime.now(timezone.utc).isoformat(),
 'accepted_correction':'records/TELEGRAM_002_INTAKE.json',
 'counts':{'master_rows':len(master),'supplied_integration_rows':len(integration),
  'integration_origin_known':len(known),'integration_known_exact_eid_joins':len(integration_rows),
  'integration_known_with_explicit_own_same_source':len(integration_rows),
  'integration_known_currently_printed':1,'integration_known_still_pending':268,
  'integration_known_with_additional_other_author_same_candidate':sum(bool(json.loads(r['other_author_same_candidates_json']))for r in integration_rows),
  'same_reference_unknown_specific_work':'none; SimplyConnectedTate2026 resolved as ours by exact supplied title note',
  'current_known_prefix_rows':226,'current_mixed_rows_mentions_known':15,
  'current_known_or_mixed_rows_audited':len(current),
  'additional_pending_known_word_occurrences':len(collateral),
  'distinct_master_rows_audited':len(auditids),'known_primary_atom_occurrences':len(atoms),
  'ch01_atom_occurrences':len(ch1),'ch02_atom_occurrences':len(ch2),
  'inherited_reference_occurrences_audited':len(reference_rows),
  'cited_only_rows_found_justified_solely_by_ours':0},
 'sender_whole_integration_counts':'4233/4662 are sender-reported across another full corpus; not our subset counts.',
 'limits':['This is a provenance/ownership and exact-existing-source-match audit, not a new proof check.',
   'Four inherited same-relation external candidates remain unadmitted until the full statement is independently opened/matched at its proper later home.',
   'SimplyConnectedTate2026 ownership was resolved after the first packet from the explicit GPT-6 Astra/Claude Opus5.5 title notice in supplied public2612.00004v3; the dated resolution receipt and old audit are retained.',
   'Current known atoms preserve exact historical reading limits, corrected statements and local deductions; no full-paper proof certification is added.',
   'No mathematical novelty adjudication is made.'],
 'before_hashes':before,
 'after_hashes':{n:sha(BOOK/n)for n in before},
 'outputs':[{'path':str(x.relative_to(BOOK)),'sha256':sha(x)}for x in outputs],
 'master_mutations':False,'events_added':0,
 'provenance':'Inventory agent, inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. Manual source-owner and clause review plus exact-key join; no independent model event.'}
assert summary['before_hashes']==summary['after_hashes']
(OUT/'SOURCE002_OWNERSHIP_AUDIT_RECEIPT.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
report=f"""# Telegram002: source ownership and current-admission impact

The supplied Tome subset has {len(integration)} integration rows, of which269 say origin=known. All269 join an exact master EID and all269 cite at least one explicitly identified earlier project work as a same-result witness. The matching library units record GPT-6 Astra (OpenAI), ChatGPT Pro mode and the exact prior run/path. These are condition1 proof obligations unless an independently opened other-author source matches the full result.

Only IDX-05510, E:RESEARCH_SA05:c:bivariant-equivalence, is currently printed. It already has the proved status and the complete explicitly specified Chapter1 bivariant-category proof. Its inherited same-source reference is ResearchSa05Archive, Theorem3.31,p112. This calls for clearer prior-project attribution, not deletion of its current proof or a cited-only rollback. The remaining268 remain pending.

Four inherited rows additionally claim same-result relations to other-author sources (DeligneWeilII1980, DYuan2021Hodge, MilneMot94, KahnFiniteAbelian). These assertions are not promoted to matched known results by this audit. SimplyConnectedTate2026 is now resolved as ours by the explicit GPT-6 Astra/Claude Opus5.5 title notice in supplied public2612.00004v3. The pre-resolution packet and dated exact source/hash receipt remain preserved; no proof was read for this ownership clarification.

The current inventory has226 statuses beginning known and15 further mixed/definition/open/false/proved statuses mentioning a known input or known label. Every one of these241 rows is individually mapped to the52 Chapter1 and134 Chapter2 primary-atom occurrences. All of these current known clauses have named other-author sources with actual-opening receipts at the recorded scope. No cited-only current row was found to rely solely on project ownership or the inherited integration flag.

This conclusion preserves qualifications. Kock supplies the classical Frobenius core while finite-projective/graded variants have current proofs. Milne supplies the precise abelian inputs while mixed-NS and H1 deductions have their printed short proofs. Kimura supplies the classical pointed-curve formulas while integral arbitrary-characteristic identities are independently proved. SGA statements support the precise site and cycle-class scopes; editorial-only witnesses remain editorial-only. The ordinary parameter theorem is credited to ACMV and does not settle the N-ideal claim. The Clemens input stays very-general complex and leaves the Chapter4 letter claims pending.

Four additional pending rows contain the word known only in a quoted input/identifier or a mixed later/false disposition. They are retained separately in SOURCE002_PENDING_KNOWN_WORD_OCCURRENCES.tsv and are not counted as current known admissions. The ownership comparison covers{len(auditids)} distinct master rows and{len(reference_rows)} inherited reference occurrences. Counts are occurrences, not distinct theorem counts. The sender's4233/4662 whole-corpus numbers are not used as Tome counts.

## Files and proposed action

SOURCE002_INTEGRATION_OWNERSHIP.tsv records every269 inherited known row, explicit own witness, source-model/run/path, external same candidates and current impact. SOURCE002_REFERENCE_OWNERSHIP.tsv retains each reference relation so that uses/related cannot be mistaken for statement identity. SOURCE002_CURRENT_KNOWN_OWNERSHIP.tsv records the241 current row decisions, including exact primary matches and unchanged limits. SOURCE002_KNOWN_PRIMARY_ATOMS.tsv retains all186 source-atom occurrences and their original opening scopes.

SOURCE002_OWNERSHIP_AMENDMENTS_PROPOSED.jsonl proposes269 documentary annotations only. No status is automatically promoted or demoted. Root should review the exact annotations, especially IDX-05510's prior-project credit, before applying them. The master inventory, events, literature table and amendment chronology are hash-identical before/after this audit. No new proof or check event was added.
"""
(OUT/'SOURCE002_OWNERSHIP_IMPACT.md').write_text(report)
print(json.dumps(summary['counts'],ensure_ascii=False))
