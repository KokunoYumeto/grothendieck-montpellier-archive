#!/usr/bin/env python3
"""Prepare checkpoint four and the first actual three-hour review, when due."""
from pathlib import Path
import collections, csv, datetime, hashlib, io, json, zipfile

R=Path(__file__).resolve().parents[1]; ROOT=R.parent; D=R/'records'
NOW=datetime.datetime.now(datetime.timezone.utc)
START=datetime.datetime(2026,12,10,0,49,12,tzinfo=datetime.timezone.utc)
assert NOW >= START+datetime.timedelta(hours=3), 'Actual first review is not yet due'
review_path=D/'PROGRESS_REVIEW_01.json'
assert not review_path.exists(), 'Never overwrite a dated progress review'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        q=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');q.writeheader();q.writerows(rows)
adj=read(D/'ADJUDICATIONS.tsv'); inv=read(R/'INVENTORY.tsv'); human=json.loads((D/'HUMAN_ENTRY_CENSUS.json').read_text())
counts=collections.Counter(x['mathematical_status'] for x in adj)
with zipfile.ZipFile(ROOT.parent/'SERIES_BOOK_I_checkpoint_03.zip') as z:
    old=list(csv.DictReader(io.StringIO(z.read('SERIES_BOOK_I/TOME_I_A/records/ADJUDICATIONS.tsv').decode()),delimiter='\t'))
oldids={x['row_id'] for x in old}; delta=[x for x in adj if x['row_id'] not in oldids]
write(D/'CHECKPOINT_04_MATHEMATICAL_CHANGES.tsv',['row_id','mathematical_status','checked_scope','proof_record','comparison_record'],delta)

# Verify the evidence actually used for all current mathematical verdicts.
bindings={}
for a in adj:
    for kind in ('proof','comparison'):
        path=a[kind+'_record']; h=a[kind+'_sha256']
        assert not path in bindings or bindings[path]==h
        bindings[path]=h
for path,h in bindings.items():assert sha(R/path)==h, path
supplemental=[]
for name in ['HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json','HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json']:
    p=D/'independent'/name; obj=json.loads(p.read_text())
    for kind in ('proof','comparison'):
        assert sha(R/obj[kind+'_record'])==obj[kind+'_sha256']
    supplemental.append({'path':str(p.relative_to(R)),'sha256':sha(p)})
integrity={'checked_at':NOW.isoformat(),'mathematical_rows':len(adj),'distinct_bound_files':len(bindings),
           'bindings':bindings,'additional_independent_main_receipts':supplemental,'failures':[],
           'meaning':'Evidence integrity only; not a mathematical proof or formal replay.'}
(D/'CHECKPOINT_04_INTEGRITY.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')

# Every reconciliation row is represented, including unexamined and excluded rows.
sources=collections.defaultdict(list); questions=collections.defaultdict(set)
for line in (D/'SOURCE_RECORDS.jsonl').open():
    s=json.loads(line); eid=s.get('row_id')
    if not eid:continue
    a=s.get('imported_assertions',{})
    summary={k:a[k] for k in ['decoded_source_status','classification','gap','questions'] if a.get(k)}
    if summary:sources[eid].append(summary)
    qv=a.get('questions',''); qs=qv if isinstance(qv,list) else str(qv).split(';')
    for q in qs:
        if q.strip():questions[q.strip()].add(eid)
ad={x['row_id']:x for x in adj}; hc={x['row_id']:x for x in read(D/'HUMAN_ENTRY_CENSUS.tsv')}
states=[]
for i in inv:
    a=ad.get(i['row_id']); h=hc[i['row_id']]
    states.append({'row_id':i['row_id'],'current_math_status':i['status'] or 'not yet individually adjudicated',
                   'checked_scope':a['checked_scope'] if a else '',
                   'human_tier':h['whole_entry_tier'] or 'pending',
                   'remaining_gate':a['remaining_admission_work'] if a else 'Exact human placement and mathematical review remain pending; no mathematical openness verdict inferred.',
                   'inherited_status_metadata':json.dumps(sources[i['row_id']],ensure_ascii=False),
                   'printed_label':i['printed_label'],'evidence':a['proof_record']+'; '+a['comparison_record'] if a else 'records/SOURCE_RECORDS.jsonl; records/INPUT_CHECKS.tsv'})
write(D/'PROGRESS_REVIEW_01_ROWS.tsv',list(states[0]),states)
qrows=[]
for q,ids in sorted(questions.items()):
    decided=[eid for eid in sorted(ids) if eid in ad]
    qrows.append({'inherited_question_id':q,'associated_rows':'; '.join(sorted(ids)),
                  'rows_with_current_mathematical_checks':'; '.join(decided),
                  'current_gate':'Full tagged subject not adjudicated as a whole. Current exact row scopes and remaining gates are in PROGRESS_REVIEW_01_ROWS.tsv; no stronger whole-question reduction inferred from grouping.',
                  'kind':'Inherited question grouping, not a new mathematical equivalence or movement claim.'})
write(D/'PROGRESS_REVIEW_01_QUESTION_GROUPS.tsv',list(qrows[0]),qrows)

fixed=json.loads((D/'APPROVED_FIXED_BOUNDARY_BATCH_01.json').read_text())
movement=[
 {'question':'all curves to all finite-type schemes over the same fixed field, for every covering degree',
  'exact_ids':['E:DOSSIER_EGA_SGA:CL-SA12-009','E:DOSSIER_EGA_SGA:MP-SA12-03','E:DOSSIER_EGA_SGA:SA12-81'],
  'before':'Exact fate not matched in inherited records; question recorded.',
  'after':'Proved at exact same-field, all-degree scope; characteristic zero and small absolute Galois group characterization.',
  'proof_sha256':'fbc69064c081cc8004a9e513cdda0c854e64e768b413a42aa07640d90f2689cf'},
 dict(fixed['strict_new_movement'],before='The general proper original-boundary case remained unresolved in the specified inherited occurrences.',
      after='Finite generation proved in the original-boundary scope for normal connected proper schemes over an algebraically closed field; no projectivity or normal-crossing hypothesis added.',
      proof_receipt='records/independent/SA12_FIXED_BOUNDARY_ROOT_COMPARISON_RECEIPT.json')
]
review={'review_number':1,'actual_review_at':NOW.isoformat(),'started_at':START.isoformat(),
        'elapsed_seconds':(NOW-START).total_seconds(),'strict_movement':True,'mathematical_questions_moved':2,
        'movement':movement,'consecutive_reviews_without_movement':0,
        'decision':'Continue Tome A. The stopping condition has not been reached.',
        'next_review_due_utc':(START+datetime.timedelta(hours=4)).isoformat(),
        'main_volume_gate':'Full-volume human provenance and exact mathematical admission; no chapter yet written.',
        'all_row_snapshot':'records/PROGRESS_REVIEW_01_ROWS.tsv',
        'inherited_question_group_snapshot':'records/PROGRESS_REVIEW_01_QUESTION_GROUPS.tsv',
        'not_counted_as_movement':['source placements','fresh reconstruction/check receipts for already proved statements','computational controls','packaging','file and ledger counts','positive special cases or smallness already proved in inherited records'],
        'tome_b_opened':False,'printed_statements':0,'chapters':0}
review_path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')

p=R/'PROGRESS_LEDGER.md';text=p.read_text()
text=text.replace('Tome B has not started. The three-hour progress review has not occurred. No review count or stopping criterion has been fabricated.',
                  'Tome B has not started. The first actual three-hour review is recorded below and in records/PROGRESS_REVIEW_01.json. The next review is due at 04:49:12 UTC. There have been zero consecutive reviews without movement.')
text+=f'''\n## 03:04–03:49: fixed-boundary decision and independent main proofs\n\nAt {NOW.isoformat()}, there are {len(adj)} checked mathematical occurrences: {counts['proved']} proved, {counts['known, cited']} known, cited, and one false as stated with a counterexample and correction. The five new mathematical IDs since checkpoint 03 are individually listed in `records/CHECKPOINT_04_MATHEMATICAL_CHANGES.tsv`. The general proper original-boundary finite-generation question is now proved at the exact scope in CL-SA12-017 and the corresponding part of SA12-11. These are occurrences of one newly settled question. The previously proved positive cases and smallness are not counted again. The proof preserves the original codimension-one boundary and does not impose tameness on new exceptional divisors.\n\nThe clean independent main-statement reconstructions for Henselian A and B are accepted after separate root comparison. Their frozen exposure histories, actual human readings and source-aware comparisons remain distinct. The source-only/proof-hint-exposed attempts remain preserved as failed independence attempts. The global fixed-boundary reconstruction and a new single-main-statement meromorphic reconstruction remain separate tasks with their own exact states in the records.\n\nThere are {sum(human['tiers'].values())} human placements: (a) {human['tiers']['a']}, (b) {human['tiers']['b']}, (c) {human['tiers']['c']}, (d) {human['tiers']['d']}; {human['pending']} pending. Hua's declared AI-produced mathematics has been removed from effective human provenance, with contributor, model and exact source credit retained. This corrects both the new 35-entry map and four earlier integer-valued placements, without changing whole-entry tiers or mathematical verdicts. Cohen1973 Proposition3.2 and Chen Proposition87.2.2 supply exact human antecedents. Two central network scope paraphrases were corrected to their literal statements. These source and metadata changes are not strict movement.\n\n## First actual progress review — {NOW.isoformat()}\n\nElapsed actual time: {(NOW-START).total_seconds()/3600:.4f} hours. **Movement: yes.** Two mathematical questions moved from inherited unresolved status to proved at exact scope: the same-field curve-to-scheme implication and general proper original-boundary finite generation. Their IDs, before/after states and evidence are in `records/PROGRESS_REVIEW_01.json`. They are counted as two questions, not by repeated row occurrence. No chapter is complete and no strictly smaller whole-volume mathematical gate is claimed.\n\nThe review snapshots every reconciliation row, including all pending and inherited open-question material, in `records/PROGRESS_REVIEW_01_ROWS.tsv`. The {len(qrows)} inherited question groupings and their row links are in `records/PROGRESS_REVIEW_01_QUESTION_GROUPS.tsv`; an unexamined grouping is not labelled mathematically open or settled by association. The current gate remains the full source and mathematical admission pass. Zero printed statements and chapters. Tome B remains unopened. Consecutive reviews without movement: **0**. Continue Tome A; next timed review at **04:49:12 UTC**.\n'''
p.write_text(text)

p=R/'REPORT.md';text=p.read_text();text=text[:text.index('## Proof work')]
text+=f'''## Current mathematical decisions\n\nAt checkpoint 04, {len(adj)} reconciliation rows have checked exact mathematical scopes: {counts['proved']} proved, {counts['known, cited']} known, cited, and one false as stated with its counterexample and corrected statement. There are {len(set(x['cluster'] for x in adj))} scope-cluster accounting labels, not a count of distinct new theorems. Exact scopes, inherited credits and proof/review hashes remain in `records/ADJUDICATIONS.tsv`. All {len(bindings)} distinct bound proof/comparison files matched their recorded hashes, as did the additional accepted independent Henselian main-proof pairs. Integrity checks do not replace mathematical review.\n\nThe five added occurrences since checkpoint 03 concern the general proper fixed-boundary group and its consequences. The new strict settlement is one mathematical question, represented by CL-SA12-017 and the corresponding clause of SA12-11. The comparison keeps wild inertia attached only to the original codimension-one boundary. It neither substitutes the valuation-tame group nor adds projectivity or normal crossings. The proof comparison explicitly checks geometric integrality of covering components and equivariance of their orbit sets. Equal component counts alone would not justify the needed conjugacy. The finite-group control checks this distinction. Numerical finite-presentation bounds remain outside this new adoption.\n\nThe earlier same-field, all-covering-degree curve-to-scheme question was also unresolved in the inherited records and now has its exact proof. The first actual three-hour review records these two questions as movement. Existing proved special cases, source placements, independent reconstructions and packaging are not counted again. The stopping condition has not been reached; the next review is due at 04:49:12 UTC.\n\n## Independent proof requirements\n\nThe isolated Henselian A and B main-statement reconstructions have been accepted after full source-aware root comparison. A uses a projective cut after Chow's lemma and proper henselian clopen lifting; B supplies the required ring construction and checks the exact counterexample. Their original frozen texts, hashes and precise source-exposure histories are retained. A filename/title-only incident in the accepted A reconstruction is distinguished from actual target-proof hints seen in rejected earlier attempts. No failed isolation attempt is silently promoted to an independent proof.\n\nThe separate isolated global fixed-boundary and meromorphic main reconstructions have their current state in `records/independent/`. An inherited or newly checked proof is not automatically a completion of every distinct main-statement-only requirement. Every original human, prior AI and current AI contribution remains separately attributable. No human expert review or local formal proof replay is claimed. All 41 Alpöge declarations retain their exact external-theorem credit and Lean filenames.\n\n## Whole-entry human-source census\n\nApproved whole-entry access tiers are **(a) {human['tiers']['a']}; (b) {human['tiers']['b']}; (c) {human['tiers']['c']}; (d) {human['tiers']['d']}**. There are **{human['pending']:,} pending rows**. These are research placements, not printed admissions. The census in `records/HUMAN_ENTRY_CENSUS.tsv` is row-specific and separate from source-passage counts. No tier-(c) entry is assigned, so no tier-(c) entry is stated in a held/opened human text; this negative assertion is vacuous for placed rows and does not claim all pending literature has been searched. Every placed entry rests on named human passages, with exact access and reader limits. Whole-volume provenance remains incomplete and precedes book writing.\n\nGérard Elie Cohen's Proposition3.2 is the whole human closed-profinite-quotient theorem. Evan Chen's Proposition87.2.2 is an unrestricted human stalk-map uniqueness theorem. Lê's denominator corrections are at cote23 scans045–047, with the main changes on045–046. EGA0IV19.3.12 is on printed pp.85–86; its withdrawn proof and separately reconstructed valid statement are kept distinct. The two network metadata paraphrases now match the affine-target bijection and the skyscraper-sheaf example exactly.\n\nThe actual origin notice of Michel Hua's hexagon2611.00125v3 declares its formal and prose proofs to be produced by Claude Opus5.5. Hua retains contributor/editor credit, but the effective human census excludes that AI mathematics. The correction covers ten newly placed rows and four previously placed integer-valued rows. Their human components remain separately identified; whole-entry tiers are unchanged. Earlier frozen source maps remain intact with explicit superseding origin addenda.\n\n## Completion and typography\n\nZero complete chapters and zero printed statements. Neither requested tome edition has been built. The unchanged completion checker was run for this checkpoint and its actual output is in `records/TOME_DONE_CHECK.txt`. It rejects the incomplete state; no dummy statement, label, page or generic reason is supplied to evade it. Actual overflow counts will be recorded from actual future tome builds.\n\nThe first review's all-row snapshot and inherited question links are retained. Pending work has not been reclassified as an open mathematical problem merely because it is unfinished. Tome B remains unopened, and the permanently excluded Mellin material remains outside admission.\n'''
p.write_text(text)

telegram=json.loads((D/'TELEGRAMS.json').read_text());last=telegram['checks'][-1]
out=f'''# SERIES_BOOK_I — checkpoint 04 outgoing message

INCOMPLETE. Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; worker. Fourth actual 45-minute checkpoint, and first actual three-hour progress review after the 00:49:12 UTC start on 10 December 2026.

All 8,506 required Tome A IDs remain registered in 10,440 reconciliation rows. There are {len(adj)} checked mathematical occurrences: {counts['proved']} proved, {counts['known, cited']} known, cited, and one false as stated with counterexample and correction. Zero chapters and zero printed statements. Neither requested tome edition has been built. Tome B remains unopened. The unchanged finish checker rejects this state; actual output is included. All {len(bindings)} bound mathematical proof/comparison files and both accepted independent Henselian proof pairs passed the actual integrity check.

## Strict progress review

The first review occurred at {NOW.isoformat()}, after {(NOW-START).total_seconds()/3600:.4f} actual hours. Movement: **yes**, two mathematical questions. The same-field all-degree curve-to-scheme implication and the general proper original-boundary finite-generation question now have exact proved scopes where the inherited records left them unresolved. Repeated occurrences are not extra questions. The five new row IDs since checkpoint 03 are listed below. Previously proved positive cases and smallness are not counted again. Source placements, controls and independent rechecks are not strict movement. Consecutive reviews without movement: **0**. Next review: **04:49:12 UTC**. Continue Tome A.

The fixed-boundary proof preserves the original boundary, checks geometric integrality and an equivariant component-orbit identification, and adds no projectivity or normal-crossing hypothesis. A finite-group control distinguishes equal index from conjugate subgroups. The isolated independent global reconstruction remains a separate requirement. Henselian A and B have accepted clean independent main-statement reconstructions; their failed earlier attempts and exact exposure histories are also retained. The A proof's clopen-lifting step has explicit positive and negative controls.

## Human provenance test and corrections

Whole-entry tiers: **(a) {human['tiers']['a']}; (b) {human['tiers']['b']}; (c) {human['tiers']['c']}; (d) {human['tiers']['d']}**. Pending: **{human['pending']:,}**. Exact IDs, sources, locators, readers and access limits are in `TOME_I_A/records/HUMAN_ENTRY_CENSUS.tsv`. No tier-(c) entry is assigned. Thus no assigned tier-(c) statement is present in a held or open human text; the negative test is vacuous, not an exhaustive search claim. Every placed row rests on named human passages. Pending rows have not passed the human-provenance test, and no book writing has begun.

Cohen1973 Proposition3.2 and Chen Proposition87.2.2 are newly located exact human antecedents. Hua's publication remains credited to its named contributor, with Claude Opus5.5 credited for the declared AI-produced proofs; it is excluded from effective human provenance. This corrects ten new and four earlier placements without changing whole-entry tiers or mathematical verdicts. Two central network scope paraphrases were corrected without changing frozen proofs. All earlier credits and precise source-reading limits remain.

The telegram folder was last listed successfully at {last['checked_at']}; it contained no files. Last incorporated message number:0. All 41 Alpöge declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, and their Lean filenames. No local Lean replay. Mellin exclusion permanent.

## Newly adjudicated occurrences

| Exact row ID | Mathematical verdict |
|---|---|
'''
out+=''.join('| `'+x['row_id']+'` | '+x['mathematical_status']+' |\n' for x in delta)
out+='\nThe full all-row review, inherited question groupings, exact proof records, immutable receipts and current gates are included. No previous checkpoint ZIP or unchanged input book, scan, archive or source-paper copy is included. This checkpoint is a continuation snapshot, not completion.\n'
(ROOT/'SERIES_BOOK_I_checkpoint_04_out.md').write_text(out)
print(json.dumps({'prepared_at':NOW.isoformat(),'math_rows':len(adj),'new_math_rows':len(delta),'human_tiers':human['tiers'],'pending':human['pending'],'bound_evidence_files':len(bindings),'first_review_movement':True,'questions_moved':2,'row_snapshot':len(states),'inherited_question_groups':len(qrows)},indent=2))
