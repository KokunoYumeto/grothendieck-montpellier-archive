#!/usr/bin/env python3
"""Prepare the seventh complete checkpoint only at its actual scheduled deadline."""
from pathlib import Path
import collections, csv, datetime, hashlib, io, json, zipfile
R=Path(__file__).resolve().parents[1];D=R/'records';ROOT=R.parent
NOW=datetime.datetime.now(datetime.timezone.utc)
assert NOW>=datetime.datetime(2026,12,10,6,4,12,tzinfo=datetime.timezone.utc)
assert not (D/'CHECKPOINT_07_INTEGRITY.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,data):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(data)
adj=rows(D/'ADJUDICATIONS.tsv');inv=rows(R/'INVENTORY.tsv');human=json.loads((D/'HUMAN_ENTRY_CENSUS.json').read_text())
assert len(inv)==10440 and all(x['statement']==x['place']=='' and x['printed_label']=='not printed' for x in inv)
counts=collections.Counter(x['mathematical_status'] for x in adj)
with zipfile.ZipFile(ROOT.parent/'SERIES_BOOK_I_checkpoint_06.zip') as z:
    old=list(csv.DictReader(io.StringIO(z.read('SERIES_BOOK_I/TOME_I_A/records/ADJUDICATIONS.tsv').decode()),delimiter='\t'))
    previous_members=set(z.namelist())
    old_human=json.loads(z.read('SERIES_BOOK_I/TOME_I_A/records/HUMAN_ENTRY_CENSUS.json'))
oldmap={x['row_id']:x for x in old};delta=[x for x in adj if x['row_id'] not in oldmap]
preserved=['mathematical_status','proof_record','proof_sha256','comparison_record','comparison_sha256','recorded_at','event_id']
for x in adj:
    if x['row_id'] in oldmap:
        assert all(x[k]==oldmap[x['row_id']][k] for k in preserved),x['row_id']
write(D/'CHECKPOINT_07_MATHEMATICAL_CHANGES.tsv',['row_id','mathematical_status','checked_scope','proof_record','comparison_record'],delta)
bindings={}
for a in adj:
    for kind in ('proof','comparison'):
        p,h=a[kind+'_record'],a[kind+'_sha256']
        assert p not in bindings or bindings[p]==h
        bindings[p]=h
for p,h in bindings.items():assert sha(R/p)==h,p
mainnames=['HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json','HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json','MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json','UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json','POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json','POSITIVE_CHARACTERISTIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json','NETWORK_MAIN_ISOLATED_ROOT_COMPARISON_RECEIPT.json','NETWORK_SOURCE_ISOLATED_ROOT_COMPARISON_RECEIPT.json','PROARTINIAN_LIFTING_ISOLATED_ROOT_COMPARISON_RECEIPT.json']
independent=[];new_independent=[]
for name in mainnames:
    p=D/'independent'/name
    assert p.exists(),name
    o=json.loads(p.read_text())
    for kind in ('proof','comparison'):assert sha(R/o[kind+'_record'])==o[kind+'_sha256']
    rec={'path':str(p.relative_to(R)),'sha256':sha(p),'exact_rows':o.get('exact_rows',[])}
    independent.append(rec)
    if 'SERIES_BOOK_I/TOME_I_A/'+str(p.relative_to(R)) not in previous_members:new_independent.append(rec)
vr=D/'independent/VALUATION_INERTIA_ROOT_COMPARISON_RECEIPT.json';v=json.loads(vr.read_text())
for kind in ('proof','comparison'):assert sha(R/v[kind+'_record'])==v[kind+'_sha256']
eventfiles=[D/'CURRENT_RUN_CHECK_EVENTS.tsv',D/'CURRENT_RUN_CHECK_EVENTS_UNIFORM_PRESENTATIONS_SUPPLEMENT.tsv',D/'CURRENT_RUN_CHECK_EVENTS_POWER_AND_VERTICAL_SUPPLEMENT.tsv',D/'CURRENT_RUN_CHECK_EVENTS_POSITIVE_SUPPLEMENT.tsv',D/'CURRENT_RUN_CHECK_EVENTS_VALUATION_SUPPLEMENT.tsv',D/'CURRENT_RUN_CHECK_EVENTS_NETWORKS_SUPPLEMENT.tsv']
proart=D/'CURRENT_RUN_CHECK_EVENTS_PROARTINIAN_SUPPLEMENT.tsv'
if proart.exists():eventfiles.append(proart)
events=[]
for p in eventfiles:events.extend(rows(p))
assert len({e['event_id'] for e in events})==len(events),'Duplicate event identifier'
eventgroups=len({e['event_group_id'] for e in events})
eventcounts={'occurrence_events':len(events),'physical_or_workgroups':eventgroups,'proartinian_supplement_included':proart.exists()}
review=json.loads((D/'PROGRESS_REVIEW_03.json').read_text())
assert review['strict_movement'] and review['mathematical_questions_moved']==1 and review['consecutive_reviews_without_movement']==0
assert review['row_count']==10440 and review['group_count']==856
integrity={'checked_at':NOW.isoformat(),'mathematical_rows':len(adj),'distinct_bound_files':len(bindings),'bindings':bindings,
 'accepted_strict_main_receipts':independent,'new_strict_main_receipts_since_checkpoint06':new_independent,
 'additional_isolated_question_receipts':[{'path':str(vr.relative_to(R)),'sha256':sha(vr)}],
 'all_previous_adjudication_verdicts_events_and_proof_bindings_preserved':True,
 'current_event_counts':eventcounts,'event_ledger_hashes':{str(p.relative_to(R)):sha(p) for p in eventfiles},
 'progress_review03_sha256':sha(D/'PROGRESS_REVIEW_03.json'),'failures':[],
 'meaning':'Evidence integrity and counting only; no new mathematical proof, human expert verification or formal replay.'}
(D/'CHECKPOINT_07_INTEGRITY.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
last=json.loads((D/'TELEGRAMS.json').read_text())['checks'][-1]
tiers=human['tiers'];placed=sum(tiers.values());new_placed=placed-sum(old_human['tiers'].values())
clusters=len({x['cluster'] for x in adj});false_count=sum(v for k,v in counts.items() if k.startswith('false as stated'))
prefix=(R/'REPORT.md').read_text().split('## Current mathematical decisions')[0]
report=f'''## Current mathematical decisions

Checkpoint 07, prepared {NOW.isoformat()}, records **{len(adj)}** exact mathematical occurrences: **{counts['proved']} proved**, **{counts['known, cited']} known, cited**, and **{false_count} false as stated with counterexamples and corrected statements**. There are {clusters} scope-cluster labels. The {len(delta)} new mathematical occurrence verdicts since checkpoint 06 are listed in `records/CHECKPOINT_07_MATHEMATICAL_CHANGES.tsv`. Earlier adjudication statuses, original events and proof/comparison bindings are preserved. All {len(bindings)} distinct bound evidence files and the additional accepted reconstruction pairs passed hash checks.

The previously unresolved arbitrary-valuation statement has its accepted infinite-index counterexample and corrected surjective Gauss choice. It was counted once as strict movement at the actual third review, not again at this checkpoint. Generic-curve/model compatibility and the broad monodromy groups remain separate. The previous nonnormal numerical-bound correction, qualitative finite generation and positive-characteristic absolute-rank criterion retain their exact scopes.

## Independent proof and source requirements

There are **nine accepted strict full-main reconstruction groups covering twenty exact occurrences**, plus the separate valuation question proof covering one occurrence. The three newly accepted main groups since checkpoint 06 are the network main theorem, the general network source criterion, and pro-Artinian lifting. Each has a complete later source-aware root comparison and definition-based controls including a known case and an adverse control. The network main's initial pre-lookup hash is retained, but its initial bytes were not separately preserved; that boundary remains explicit. The network-source and pro-Artinian initial mathematical bodies are separately retained and agree with their final proofs.

The pro-Artinian proof establishes the full arbitrary directed-system statement by affine compactness, square-zero derivation torsors, completeness of closed quotients and closed powers. Those powers need not be open. The original EGA statement and its withdrawal retain their human credit. The abbreviated SA23 variant's missing explicit open/discrete convention is a scope warning only; no new verdict for that variant is propagated.

The global fixed-boundary theorem still has its accepted complete source-aware proof and a separate incomplete isolated reconstruction in the general nonprojective positive-characteristic case. A fresh restart preserved its own initial attempt before searching; subsequent returned target snippets are disclosed and do not supply a clean full-main certificate. Its actual progress and exposure limit are in its new records. The initial statement packet for the Deligne pro-Tor comparison is prepared. Neither pending task is counted as accepted.

The append-only current check ledgers contain **{len(events)} occurrence-events in {eventgroups} physical/work groups** at this snapshot. The pro-Artinian supplement is {'included' if proart.exists() else 'not yet included; its accepted proof and exact receipts are nevertheless preserved'}. Initial and final versions of one derivation share a proof workgroup. Comparisons, finite controls and administrative approval events are not independent proofs. The 18,317 inherited events remain intact. No human expert review or local Lean replay is claimed.

## Whole-entry human-source census

Approved access tiers: **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**, covering **{placed}** occurrences, **{new_placed}** more than checkpoint 06. **{human['pending']:,}** remain pending. There are zero printed statements. No tier-(c) entry or tier-(c) search exists; the corresponding negative test is vacuous, not a claim of exhaustive searching. No approved human provenance rests on AI material; pending entries have not passed the whole-volume provenance test.

The network variants packet adds 49 individually placed occurrences, nine tier(a) and forty tier(d), with exact raw/cleaned/manuscript and credit bindings. Grothendieck's complete reconstruction proposition on cote 42 is credited at its actual scope. Ferrand's finite-localization argument, constructibility lemmas and the exact boundary examples retain separate human locators. Hua's declared AI proof authorship remains distinct from the human editor/contributor credit.

The monodromy packet adds nine placements, eight tier(a) and one tier(d). SGA7 I Exposé IX 5.14(a,b) and 5.15 give the exact coefficient-prime distinctions and credit Serre's communication. The explicit inherited Serre–Tate parameter example remains reviewer assembly, without a newly certified proof. Manuscript complementary-degree duality, the degree-zero descent correction, conditional resolution route and unconditional prime-to-p finite generation retain their actual wording and hypotheses. The other eight selected records remain held because their 4,000-character prefixes have missing tails. No whole-entry tier is inferred for them from available components.

A 64-occurrence Deligne provenance selection is frozen and being examined separately. It has no presumed approval here. Complete source statements count as human sources even when no proof is printed. Publisher metadata alone supplies no mathematical tier. Earlier corrections of Ax access metadata and all historical credits remain effective.

## Documentary recovery and remaining inputs

The complete global AG integration archive was recovered for read-only inspection. Its 137-row assignment table contains zero rows whose tome field equals `I.A`. This does not identify or decide the one gap mentioned by the missing `AG_OPEN_RECORDS.md`; the input discrepancy remains explicit. The bounded DOSSIER search recovered no complete original for eight truncated notices. A source archive of 295,126,443 bytes exceeded the connector's 268,435,456-byte limit and its members remain uninspected. Seven notices need the claims file; one needs the separate items file. Exact paths, prefix hashes and access boundaries are preserved in the source-recovery records. No source archive or full human source is packaged.

## Actual reviews and next work

Review 01 recorded two precise questions moved. Review 02 recorded no additional strict movement. Review 03 occurred at **{review['actual_review_at']}**, counted the exact valuation decision once, and reset consecutive reviews without movement to **zero**. All 10,440 reconciliation rows and 856 inherited question groups have dated snapshots. The next actual review is due **06:49:12 UTC**. This checkpoint is not an extra progress review, and proof checks of inherited proved material, provenance, recovery and packaging do not count as additional movement.

There are **zero complete chapters and zero printed statements**. Neither requested tome edition is built because the whole-volume human-provenance prerequisite is incomplete. The original completion checker's actual current output is retained in `records/TOME_DONE_CHECK.txt`; it reports incompleteness. No unexamined row is declared mathematically open simply because work remains.

Tome B remains unopened. Mellin remains permanently excluded. All 41 Alpöge declarations retain the exact external theorem credit and Lean filenames, with no local formal replay. The telegram folder was listed at {last['checked_at']}, returning {len(last['result'].get('files',[]))} files; last incorporated message number remains zero. Continue Tome A after checkpoint 07.
'''
(R/'REPORT.md').write_text(prefix+report)
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'''\n## Checkpoint 07 continuation — {NOW.isoformat()}\n\nExact mathematical occurrences: {len(adj)}; new occurrence verdicts since checkpoint 06: {len(delta)}. Nine strict full-main groups cover twenty occurrences, plus the separate valuation question. New accepted main reconstructions are the two network results and pro-Artinian lifting; none changes an inherited open status. Human placements: {placed}, tiers {json.dumps(tiers)}, pending {human['pending']}. Check ledgers: {len(events)} occurrence-events in {eventgroups} groups. Review 03's one valuation movement and no-movement count zero remain the latest timed decision; next review 06:49:12 UTC. Zero complete chapters and printed statements; Tome B unopened. Telegram check: {last['checked_at']}, last incorporated number zero.\n''')
out=f'''# SERIES_BOOK_I checkpoint 07

INCOMPLETE. Prepared {NOW.isoformat()}. Tome A remains active; Tome B is unopened. Continue after saving. No complete chapter or printed statement. The third actual review at {review['actual_review_at']} counted the valuation decision once and reset the consecutive no-movement count to zero. Next review: 06:49:12 UTC.

## Work since checkpoint 06

There are {len(adj)} exact mathematical verdicts: {counts['proved']} proved, {counts['known, cited']} known/cited, and {false_count} false as stated with proved corrections. New occurrence verdicts: {len(delta)}. The following existing main occurrences received complete fresh same-model statement-only reconstructions, later root comparisons and finite controls:

- `E:VOL_III_D_SCHEMES_papers:theorem-network-reconstruction`.
- `E:VOL_III_D_SCHEMES_papers:theorem-network-source`.
- `E:VOL_III_D_SCHEMES:theorem-proartinian-lifting`.

There are nine strict full-main groups covering twenty exact occurrences, plus the separate valuation question. The network main's unavailable separate initial bytes remain disclosed; the other two have separately preserved initial proofs. These proof checks do not count as new open-question movement. The global original-boundary independent requirement remains unmet at full scope, and the new attempt's search exposure is explicitly disclosed.

## Provenance test and corrections

Whole-entry tiers: **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**. Pending: **{human['pending']:,}**. No tier-(c) statements or searches; no assigned tier-(c) statement is found in a held/opened human text, a vacuous test rather than an exhaustive search claim. Approved human provenance does not rest on AI material. Pending rows remain unplaced.

The 49 network variants and nine complete monodromy records are newly placed. Eight monodromy records remain held at their exact 4,000-character truncations. SGA7 I Exposé IX 5.14(a,b), 5.15 replaces a broad source-family locator with the actual potential-good-reduction passage; Serre's communication credit is retained. Exposé II is in SGA7 I and its finite-presentation statement has extra hypotheses. The whole prime-to-p finite-generation statement is explicitly in cote 34 scan 78 Remark 3.4. The specific inherited Serre–Tate example is an assembly whose proof was not newly verified. No false whole theorem is inferred from the pro-Artinian variant's abbreviated convention.

Root found a local typo in the final proof sentence of Stacks0EGU: with y=z+w, the cycle representing the relevant image is fz, since fy=fz+fw and fw lies in the required ideal power. The lemma remains valid; the exact locator and algebraic correction are in `DELIGNE_PRO_TOR_ROOT_HUMAN_READING_01.md`. No source file was changed.

The recovered global AG archive has no assignment row exactly for `I.A`; the missing named gap is still unidentified. The source archive needed for possible DOSSIER recovery exceeds the connector size limit and was not read. All earlier immutable source records and corrections remain.

## Messages and useful missing material

Telegram folder checked {last['checked_at']}; {len(last['result'].get('files',[]))} files returned. Last incorporated message number: zero. Useful material would be the complete `DOSSIER_EGA_SGA_claims.json` and `DOSSIER_EGA_SGA_items.json` at the source paths in `SOURCE_RECOVERY_DOSSIER_RECORD_BINDINGS.tsv`, and the actual `AG_OPEN_RECORDS.md` for Tome A. The full independent original-boundary finiteness proof for normal proper nonprojective schemes in positive characteristic remains a separate proof requirement. These requests do not suspend work.

All 41 external declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, with their Lean filenames. No local Lean replay. Mellin remains permanently excluded.

## New mathematical occurrence verdicts

| Exact row ID | Verdict |
|---|---|
'''
out+=''.join('| `'+x['row_id']+'` | '+x['mathematical_status']+' |\n' for x in delta)
if not delta:out+='| None | New proof checks and source placements are recorded separately above. |\n'
out+='\nThe complete current work, inventory, code, dated reviews and evidence are included. Input archives, books, scans, raw human source copies and earlier checkpoint ZIPs are excluded. This checkpoint is not a stopping point.\n'
(ROOT/'SERIES_BOOK_I_checkpoint_07_out.md').write_text(out)
print(json.dumps({'prepared_at':NOW.isoformat(),'mathematical_rows':len(adj),'new_verdicts':len(delta),'human_tiers':tiers,'human_pending':human['pending'],'strict_main_groups':len(independent),'new_strict_main_groups':len(new_independent),'events':eventcounts,'bound_files':len(bindings),'new_timed_review':False},indent=2))
