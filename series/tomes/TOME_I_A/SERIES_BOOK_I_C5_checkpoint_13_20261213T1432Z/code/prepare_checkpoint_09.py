#!/usr/bin/env python3
"""Prepare the ninth due snapshot; no hourly review or mathematical decision."""
from pathlib import Path
import collections, csv, datetime, hashlib, io, json, zipfile
R=Path(__file__).resolve().parents[1]
D=R/'records'
ROOT=R.parent
NOW=datetime.datetime.now(datetime.timezone.utc)
assert NOW>=datetime.datetime(2026,12,10,7,34,12,tzinfo=datetime.timezone.utc)
assert not (D/'CHECKPOINT_09_INTEGRITY.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,data):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(data)
review=json.loads((D/'PROGRESS_REVIEW_04.json').read_text())
assert review['consecutive_reviews_without_movement']==1 and not review['strict_movement']
adj=rows(D/'ADJUDICATIONS.tsv');inv=rows(R/'INVENTORY.tsv')
human=json.loads((D/'HUMAN_ENTRY_CENSUS.json').read_text())
assert len(inv)==10440
assert all(x['statement']==x['place']=='' and x['printed_label']=='not printed' for x in inv)
with zipfile.ZipFile(ROOT.parent/'SERIES_BOOK_I_checkpoint_08.zip') as z:
 old=list(csv.DictReader(io.StringIO(z.read('SERIES_BOOK_I/TOME_I_A/records/ADJUDICATIONS.tsv').decode()),delimiter='\t'))
 old_human=json.loads(z.read('SERIES_BOOK_I/TOME_I_A/records/HUMAN_ENTRY_CENSUS.json'))
 previous_members=set(z.namelist())
oldmap={x['row_id']:x for x in old}
delta=[x for x in adj if x['row_id'] not in oldmap]
for x in adj:
 if x['row_id'] in oldmap:
  assert all(x[k]==oldmap[x['row_id']][k] for k in ['mathematical_status','proof_record','proof_sha256','comparison_record','comparison_sha256','recorded_at','event_id'])
write(D/'CHECKPOINT_09_MATHEMATICAL_CHANGES.tsv',['row_id','mathematical_status','checked_scope','proof_record','comparison_record'],delta)
bindings={}
for a in adj:
 for kind in ('proof','comparison'):
  p,h=a[kind+'_record'],a[kind+'_sha256'];assert p not in bindings or bindings[p]==h;bindings[p]=h
for p,h in bindings.items():assert sha(R/p)==h,p
strict=list(review['accepted_strict_receipts'])
for name in ['DELIGNE_FIELDS_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
             'DELIGNE_FORMAL_PROJECTIVITY_ISOLATED_ROOT_COMPARISON_RECEIPT.json',
             'FORMAL_SMOOTH_DESCENT_ISOLATED_ROOT_COMPARISON_RECEIPT.json']:
 p=D/'independent'/name;o=json.loads(p.read_text())
 strict.append({'path':str(p.relative_to(R)),'sha256':sha(p),'exact_rows':o['exact_rows']})
for s in strict:
 p=R/s['path'];assert sha(p)==s['sha256'];o=json.loads(p.read_text())
 for kind in ('proof','comparison'):assert sha(R/o[kind+'_record'])==o[kind+'_sha256']
assert len({s['path'] for s in strict})==13
strict_occ=sum(len(x['exact_rows']) for x in strict);assert strict_occ==34
eventfiles=sorted(D.glob('CURRENT_RUN_CHECK_EVENTS*.tsv'))
events=[x for p in eventfiles for x in rows(p)]
assert len({x['event_id'] for x in events})==len(events)
eventgroups=len({x['event_group_id'] for x in events})
assert (len(events),eventgroups)==(578,368)
tiers=human['tiers'];placed=sum(tiers.values());new_placed=placed-sum(old_human['tiers'].values())
last=json.loads((D/'TELEGRAMS.json').read_text())['checks'][-1]
regimm=(D/'APPROVED_REGIMM_PD_VARIANTS_HUMAN_PLACEMENTS_01.json').exists()
exclusions=json.loads((ROOT/'SOURCE_CAPTURE_EXCLUSIONS.json').read_text())
for x in exclusions['excluded_source_captures']:
 p=ROOT/x['path']
 if p.exists():assert sha(p)==x['sha256']
integrity={'checked_at':NOW.isoformat(),'mathematical_rows':len(adj),'distinct_bound_files':len(bindings),'bindings':bindings,
 'accepted_strict_main_receipts':strict,'accepted_strict_main_occurrences':strict_occ,
 'new_strict_main_receipts_since_checkpoint08':[s for s in strict if 'SERIES_BOOK_I/TOME_I_A/'+s['path'] not in previous_members],
 'all_previous_adjudication_verdicts_events_and_proof_bindings_preserved':True,
 'current_event_counts':{'occurrence_events':len(events),'physical_or_workgroups':eventgroups},
 'event_ledger_hashes':{str(p.relative_to(R)):sha(p) for p in eventfiles},
 'progress_review04_sha256':sha(D/'PROGRESS_REVIEW_04.json'),
 'source_capture_exclusions_sha256':sha(ROOT/'SOURCE_CAPTURE_EXCLUSIONS.json'),
 'excluded_source_capture_bodies':len(exclusions['excluded_source_captures']),
 'failures':[],'meaning':'Integrity and counting only; no new mathematical proof, human reading or formal certificate.'}
(D/'CHECKPOINT_09_INTEGRITY.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
counts=collections.Counter(x['mathematical_status'] for x in adj)
false_count=sum(v for k,v in counts.items() if k.startswith('false as stated'))
clusters=len({x['cluster'] for x in adj})
regimm_text=('The regular-immersion and divided-power packet has an exact separate approval, included in the census. Its modern variants and human scope distinctions remain in that approval.' if regimm else 'The complete regular-immersion and divided-power proposal is frozen for 69 identities, with 39 distinct source statements. Root review is still in progress; no human placement or mathematical verdict is inferred from the proposal alone.')
prefix=(R/'REPORT.md').read_text().split('## Current mathematical decisions')[0]
report=f'''## Current mathematical decisions

Checkpoint 09, prepared {NOW.isoformat()}, records **{len(adj)} exact mathematical occurrences**: **{counts['proved']} proved**, **{counts['known, cited']} known, cited**, and **{false_count} false as stated with counterexamples and corrected statements**, in {clusters} scope clusters. The {len(delta)} new checks since checkpoint08 are listed individually in `records/CHECKPOINT_09_MATHEMATICAL_CHANGES.tsv`. Earlier statuses, events and proof bindings are preserved. All {len(bindings)} distinct bound mathematical files passed their hash checks.

Four newly accepted occurrences concern the full field-lifting classifications. The proof distinguishes punctured-spectrum flatness, actual free monomial bases for finite nil perturbations, and the exact sequence-nilpotence criterion for all lifted algebras to be free. Deligne's older Artinian assertion is retained as its own human statement and follows by specialization.

Three occurrences concern formal projectivity for a finite target module under a local Noetherian ring map. For each prescribed pair of exponents, the proof constructs an open base submodule between the stated powers with a free quotient, possibly of infinite rank. It assumes neither base completeness nor finiteness over the base. Older equivalence-only statements remain distinct from the stronger current form.

Three occurrences concern descent of formal smoothness for linear topologies: either a module-split unit, without flatness, or faithful flatness with cofinal finitely presented discrete levels. The full proofs and exact target comparisons retain the coefficient ideals' arbitrary size and the continuity conditions. No E row was inferred from the three exact PAPER variants.

These ten occurrences were inherited theorem assertions. Their new verification does not settle an inherited undecided row and is not strict progress-review movement. Earlier decisions, including the valuation counterexample and Gauss repair, retain their exact scopes and are not counted twice.

## Independent reconstructions and other checks

There are **13 accepted strict full-main reconstruction groups covering 34 exact occurrences**, plus one separate valuation-question group covering one occurrence. Their initial, final, source-exposure and approval boundaries remain in immutable receipts. The network main's unavailable separate initial bytes remain disclosed; a hash is not represented as preserved bytes.

The formal-projectivity proof has two pre-source finals, with the later one clarifying a zero-rank boundary. The descent mathematical final is the original pre-source freeze. Its later V2 changes one serialized U+000B byte to the intended two LaTeX bytes; every other byte is identical. Its physical creation follows source exposure and is not misdated as independent work. The earlier reversible pro-Tor typography derivative remains similarly distinguished.

The root's new programs include 672 fixed-exponent monomial quotient cases, known and adverse dual-number module lifts, a permitted base submodule not stable under the target ring, 64 square-zero image-locus products for a nonmultiplicative field projection, and 1024 products for a split nonflat base change. Further adverse tests remove square-zero or faithfulness. These calculations test mechanisms and boundary cases; they do not certify infinite theorems. Full mathematical arguments are separately preserved.

The third SA12 reconstruction is incomplete at the full general proper scope. Its initial projective argument precedes all outside sources; its final is source-assisted after explicitly disclosed accidental AI search excerpts. Exceptional divisors over higher-codimension singular boundary centres remain uncontrolled by that route. The attempt proves no smaller inherited main gate and does not refute the previously accepted source-aware general proper proof. That earlier proof and its adversarial audit retain their separate status.

The immutable current ledgers contain **578 events in 368 work groups**. The latest formal-algebra supplement adds 53 events in 18 groups; its five SA12 events have unresolved exact inventory mappings and no accepted full-main flag. The 18,317 historical checks remain unchanged. No human expert review or local Lean replay is claimed.

## Human-source census and credits

Whole-entry tiers are **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**, covering **{placed} occurrences**, {new_placed} more than checkpoint08. **{human['pending']:,} remain pending.** There are no tier-(c) entries or tier-(c) search records; that negative test is vacuous. Approved human placements rest on the recorded human passages, while AI contributions retain their model, effort, date and version identity. The whole-volume provenance prerequisite is still incomplete.

The Cohen packet adds 73 placements (5a,68d), from 104 variants and 51 distinct raw bodies. Exact cleaned and pre-cleaned statements, full paper-proof boundaries, source access limits and 340 historical check records are preserved. Ordinary versus completed cotangent complexes, module-completeness versus two-quotient criteria, finite versus arbitrary coefficient modules, and inseparable algebraic versus transcendental scalar extension are not merged. A human statement can be directly read while its original proof remains inaccessible; that limit is recorded. AI original work is not counted as human evidence.

The earlier Deligne placements retain the distinction between the old human Artinian assertion, the modern universal classification, infinite-rank quotients and stronger assembly from human components. The older dossier row `E:DOSSIER_EGA_SGA:C-SA23-ega-060` remains held after its 4,000-character truncated prefix. Its complete current variant does not supply its missing suffix.

{regimm_text}

The directly read top-level Stacks README declares revision d3e53496bbd24b82a1d87ce513c913923ebbebb2. Earlier inherited short revision labels are corrected additively without changing source bytes or frozen receipts. EGA IV4 Erratum IV 8 suppresses Proposition 19.3.12 because its proof is erroneous; that act is not itself a counterexample. The previously identified Stacks 0EGU cycle-representative wording is repaired in the audit without changing the valid lemma or maintained source.

## Current gate and continuation

Review04 at {review['actual_review_at']} found no strict movement since review03. Consecutive reviews without movement: **one**. The next actual review is due **07:49:12 UTC**. It has not occurred at this checkpoint; no stop decision is made here.

All 10,440 reconciliation rows and 856 inherited question groups retain dated state snapshots. There are **zero complete chapters and zero printed statements**. Both tome editions are unbuilt because the full provenance prerequisite remains incomplete. The unchanged completion checker still reports the concrete omissions in `records/TOME_DONE_CHECK.txt`; unexamined rows are not called mathematically open because their review is unfinished.

Tome B remains unopened. The missing original dossier tails and `AG_OPEN_RECORDS.md` remain documentary limits, not inferred mathematical conclusions. Mellin remains permanently excluded. All 41 Alpöge declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, with exact Lean filenames and no local replay.

Telegram folder checked {last['checked_at']}; {len(last['result'].get('files',[]))} files returned and last incorporated number zero. Full source captures remain outside the deliverable tree; the three legacy captures are excluded by exact hashes. No source archive, book, scan, full paper or earlier checkpoint ZIP is packaged. Continue Tome A after saving.
'''
(R/'REPORT.md').write_text(prefix+report)
with (R/'PROGRESS_LEDGER.md').open('a') as f:
 f.write(f'\n## Checkpoint 09 continuation — {NOW.isoformat()}\n\n{len(adj)} exact mathematical verdicts; {len(delta)} new inherited-theorem checks since checkpoint08. Thirteen strict full-main groups cover 34 occurrences, plus the separate valuation question. Human placements: {placed}, tiers {json.dumps(tiers)}, pending {human["pending"]}. Check ledgers: 578 events / 368 groups. The third SA12 reconstruction remains partial. No strict movement is claimed. Latest actual review04 has one consecutive no-movement review; review05 due 07:49:12 UTC. Zero chapters and printed statements; Tome B unopened.\n')
out=f'''# SERIES_BOOK_I checkpoint09

INCOMPLETE. Prepared {NOW.isoformat()}. Tome A remains active; Tome B remains unopened. Latest actual review04: one consecutive no-movement review. Next review07:49:12 UTC; no premature stop. Zero complete chapters or printed statements.

## Work and exact outcomes

There are {len(adj)} mathematical occurrences with verdicts: {counts['proved']} proved, {counts['known, cited']} known/cited, {false_count} false as stated with corrected assertions. Ten newly checked inherited theorem occurrences cover the field classifications, formal projectivity with prescribed strict quotients, and descent of formal smoothness. They do not count as resolutions of inherited open rows. Full-main independent reconstructions: 13 groups / 34 occurrences; valuation question separately 1 / 1.

The third SA12 initial proof gives the projective case, but its source-assisted final does not settle the proper nonprojective positive-characteristic scope. Its accidental AI search exposures are disclosed. The accepted source-aware full proof remains separate. Controls test known and adverse cases without being described as infinite theorem certificates.

Whole-entry human tiers: (a) {tiers['a']},(b) {tiers['b']},(c) {tiers['c']},(d) {tiers['d']}; pending {human['pending']}. No tier-(c) entry or source search; the negative test is vacuous. The Cohen packet adds 73 exact placements and preserves 340 historical checks. {regimm_text}

Corrections: the descent presentation copy repairs one literal control byte after source exposure, retaining the original freeze; Stacks metadata now uses the directly read README revision; the older truncated Deligne dossier row stays held. No inherited source, proof freeze or earlier ledger is overwritten. Current check register: 578 events / 368 groups; historical events:18,317 retained.

## Exact new occurrence checks

| Exact row ID | Verdict |
|---|---|
'''
out+=''.join('| `'+x['row_id']+'` | '+x['mathematical_status']+' |\n' for x in delta)
out+=f'''\n## Messages and continuation

Telegram folder checked {last['checked_at']}; {len(last['result'].get('files',[]))} files returned; last incorporated number zero. Useful missing material remains the complete original dossier claims/items and Tome A AG_OPEN_RECORDS.md at the already recorded paths. This does not suspend work.

All 41 external declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, with exact Lean filenames and no local Lean replay. Mellin remains excluded.

The ZIP holds all current own work, state records, programs and immutable receipts. Source captures and previous ZIPs are excluded. Continue Tome A after this checkpoint.\n'''
(ROOT/'SERIES_BOOK_I_checkpoint_09_out.md').write_text(out)
print(json.dumps({'prepared_at':NOW.isoformat(),'mathematical_rows':len(adj),'new_checks':len(delta),
 'human_tiers':tiers,'human_pending':human['pending'],'strict_main_groups':13,'strict_main_occurrences':34,
 'events':len(events),'eventgroups':eventgroups,'bound_files':len(bindings),'regimm_approved':regimm},indent=2))
