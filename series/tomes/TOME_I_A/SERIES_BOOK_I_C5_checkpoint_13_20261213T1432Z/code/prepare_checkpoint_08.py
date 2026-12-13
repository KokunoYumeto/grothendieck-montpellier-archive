#!/usr/bin/env python3
"""Prepare checkpoint 08 only after the actual fourth hourly review."""
from pathlib import Path
import collections, csv, datetime, hashlib, io, json, zipfile

R = Path(__file__).resolve().parents[1]
D = R / 'records'
ROOT = R.parent
NOW = datetime.datetime.now(datetime.timezone.utc)
assert NOW >= datetime.datetime(2026, 12, 10, 6, 49, 12, tzinfo=datetime.timezone.utc)
assert not (D / 'CHECKPOINT_08_INTEGRITY.json').exists()

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(newline='') as f: return list(csv.DictReader(f, delimiter='\t'))
def write(p, fields, data):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', extrasaction='ignore')
        w.writeheader(); w.writerows(data)

review = json.loads((D / 'PROGRESS_REVIEW_04.json').read_text())
assert not review['strict_movement'] and review['consecutive_reviews_without_movement'] == 1
assert review['row_count'] == 10440 and review['group_count'] == 856
adj = rows(D / 'ADJUDICATIONS.tsv')
inv = rows(R / 'INVENTORY.tsv')
human = json.loads((D / 'HUMAN_ENTRY_CENSUS.json').read_text())
assert len(inv) == 10440
assert all(x['statement'] == x['place'] == '' and x['printed_label'] == 'not printed' for x in inv)
counts = collections.Counter(x['mathematical_status'] for x in adj)
with zipfile.ZipFile(ROOT.parent / 'SERIES_BOOK_I_checkpoint_07.zip') as z:
    old = list(csv.DictReader(io.StringIO(z.read('SERIES_BOOK_I/TOME_I_A/records/ADJUDICATIONS.tsv').decode()), delimiter='\t'))
    old_human = json.loads(z.read('SERIES_BOOK_I/TOME_I_A/records/HUMAN_ENTRY_CENSUS.json'))
    previous_members = set(z.namelist())
oldmap = {x['row_id']: x for x in old}
delta = [x for x in adj if x['row_id'] not in oldmap]
preserved = ['mathematical_status', 'proof_record', 'proof_sha256', 'comparison_record', 'comparison_sha256', 'recorded_at', 'event_id']
for x in adj:
    if x['row_id'] in oldmap:
        assert all(x[k] == oldmap[x['row_id']][k] for k in preserved), x['row_id']
write(D / 'CHECKPOINT_08_MATHEMATICAL_CHANGES.tsv', ['row_id', 'mathematical_status', 'checked_scope', 'proof_record', 'comparison_record'], delta)
bindings = {}
for a in adj:
    for kind in ('proof', 'comparison'):
        p, h = a[kind + '_record'], a[kind + '_sha256']
        assert p not in bindings or bindings[p] == h
        bindings[p] = h
for p, h in bindings.items(): assert sha(R / p) == h, p
strict = review['accepted_strict_receipts']
for s in strict:
    p = R / s['path']; assert sha(p) == s['sha256']
    o = json.loads(p.read_text())
    for kind in ('proof', 'comparison'): assert sha(R / o[kind + '_record']) == o[kind + '_sha256']
new_strict = [s for s in strict if 'SERIES_BOOK_I/TOME_I_A/' + s['path'] not in previous_members]
eventfiles = sorted(D.glob('CURRENT_RUN_CHECK_EVENTS*.tsv'))
events = []
for p in eventfiles: events.extend(rows(p))
assert len({x['event_id'] for x in events}) == len(events)
eventgroups = len({x['event_group_id'] for x in events})
tiers = human['tiers']; placed = sum(tiers.values())
new_placed = placed - sum(old_human['tiers'].values())
last = json.loads((D / 'TELEGRAMS.json').read_text())['checks'][-1]
field_accepted = (D / 'APPROVED_DELIGNE_FIELDS_ISOLATED.json').exists()
cohen_accepted = (D / 'APPROVED_COHEN_VARIANTS_HUMAN_PLACEMENTS_01.json').exists()
exclusions = json.loads((ROOT / 'SOURCE_CAPTURE_EXCLUSIONS.json').read_text())
for x in exclusions['excluded_source_captures']:
    p = ROOT / x['path']
    if p.exists(): assert sha(p) == x['sha256']
integrity = {'checked_at': NOW.isoformat(), 'mathematical_rows': len(adj),
             'distinct_bound_files': len(bindings), 'bindings': bindings,
             'accepted_strict_main_receipts': strict, 'new_strict_main_receipts_since_checkpoint07': new_strict,
             'all_previous_adjudication_verdicts_events_and_proof_bindings_preserved': True,
             'current_event_counts': {'occurrence_events': len(events), 'physical_or_workgroups': eventgroups},
             'event_ledger_hashes': {str(p.relative_to(R)): sha(p) for p in eventfiles},
             'progress_review04_sha256': sha(D / 'PROGRESS_REVIEW_04.json'),
             'source_capture_exclusions_sha256': sha(ROOT / 'SOURCE_CAPTURE_EXCLUSIONS.json'),
             'excluded_source_capture_bodies': len(exclusions['excluded_source_captures']),
             'failures': [], 'meaning': 'Evidence integrity and counting only; no new mathematical proof, human verification or formal replay.'}
(D / 'CHECKPOINT_08_INTEGRITY.json').write_text(json.dumps(integrity, ensure_ascii=False, indent=2) + '\n')
false_count = sum(v for k, v in counts.items() if k.startswith('false as stated'))
clusters = len({x['cluster'] for x in adj})
field_text = ('The full field-classification reconstruction and later comparison have been accepted for four exact occurrences. The proof treats arbitrary local bases, every triangular field presentation and arbitrary polynomial lifts, with the punctured-spectrum flatness criterion, actual monomial bases for finite nil perturbations and the exact freeness criterion. Its initial and final bytes were preserved before any source exposure.' if field_accepted else 'The full field-classification initial and final proofs are frozen, with separate bytes and actual pre-source exposure receipts. Root has read the entire proof, the current target proof and the definition-based controls. Its later worker comparison and exact root acceptance remain pending at this snapshot; the unaccepted reconstruction is not included in the accepted strict totals.')
cohen_text = ('The Cohen-variants provenance packet has a separate exact approval; its whole-entry placements are included in the census above, with the original scope and credit boundaries.' if cohen_accepted else 'The separate Cohen-variants selection has 73 identities and 104 variants. It remains an active provenance comparison and supplies no presumed placement or mathematical verdict at this snapshot.')
prefix = (R / 'REPORT.md').read_text().split('## Current mathematical decisions')[0]
report = f'''## Current mathematical decisions

Checkpoint 08, prepared {NOW.isoformat()}, records **{len(adj)} exact mathematical occurrences**: **{counts['proved']} proved**, **{counts['known, cited']} known, cited**, and **{false_count} false as stated with counterexamples and corrected statements**. There are {clusters} scope-cluster labels. The {len(delta)} new occurrence checks since checkpoint 07 are listed individually in `records/CHECKPOINT_08_MATHEMATICAL_CHANGES.tsv`. All earlier statuses, original events and evidence bindings remain unchanged. The {len(bindings)} distinct bound proof and comparison files passed their hash checks.

The newly accepted nonlocal pro-Tor comparison covers four exact occurrences. Its specified canonical map has pro-zero kernel and cokernel and the asserted completion as inverse limit for arbitrary Noetherian ring maps at the stated module finiteness. The proof does not assume the second module finite over the base. Historical local variants remain separately identified and follow by specialization.

{field_text}

The previous arbitrary-valuation counterexample and Gauss repair, the nonnormal numerical-bound correction, and the absolute-rank criterion for positive-characteristic power series retain their earlier precise scopes. Their already counted movements are not counted again.

## Independent reconstructions and other checks

There are **{len(strict)} accepted strict full-main reconstruction groups covering {review['accepted_strict_main_occurrences']} exact occurrences**, plus one separate accepted valuation-question group covering one occurrence. Their exact initial, final and post-source boundaries remain in the immutable receipts. The network main's unavailable separate initial bytes remain disclosed; a hash is not described as preserved bytes.

The pro-Tor initial proof froze at 06:04:14.825817 UTC and its final report at 06:06:06.079043 UTC, before target exposure at 06:09:22.978075 UTC. Its later LaTeX derivative reverses exactly to the original through 240 recorded typography operations, all 126 distinct replacement pairs reviewed by root. The derivative was made after source exposure and is not misdated as an earlier proof.

Its first finite program distinguishes a pro-isomorphism from levelwise isomorphism, with an explicitly illustrative imposed-zero block. The second computes actual sparse polynomial multiplication when the target module is not finite over the base. Both include known and adverse cases. The field control tests eight complete polynomial quotient ideals and the proposed monomial basis, without truncating polynomial degrees, together with nonflat and nil-but-not-sequence-nilpotent boundaries. Its two cases previously described as zero-error are correctly monic triangular lifts with a remaining perturbation; the frozen wording is preserved and the correction is additive. Finite tests are not the proofs of the infinite statements.

The corrected complete source-aware global fixed-boundary proof has a new adversarial audit of exact version 2. It checks every cover map, exactness on the fixed generic étale locus, algebraic horizontal boundary points, all algebraic constant extensions, canonical component maps, deck equivariance and a single compactness conjugator. The global special-to-total component step is supplied by proper henselian lifting of idempotents; SGA 1's direct-edge caveat is handled by finite spanning-tree paths. This adds no independent-proof credit. The preserved restart remains incomplete and later source-exposed. A further fresh worker now has only the exact theorem statement and definitions; it has not supplied an accepted full reconstruction at this snapshot.

The ordered union of immutable current check ledgers contains **{len(events)} events in {eventgroups} work groups**. The new Deligne/SA12 supplement registers 55 events and 17 groups, with three explicitly unresolved exact SA12 inventory mappings. The newly frozen field proof is not silently credited through the earlier root source-aware events. The 18,317 inherited events are unchanged. No human expert review or local Lean proof replay is claimed.

## Human-source census and exact credits

Whole-entry access tiers are **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**, covering **{placed} occurrences**, {new_placed} more than checkpoint 07. **{human['pending']:,}** remain pending. There are no tier-(c) entries or tier-(c) search records. The negative tier-(c) test is vacuous; it does not claim an exhaustive literature search. Every approved placement rests on human passages, and AI material retains its separate model, effort, run and date credit. Pending rows have not passed the whole-volume provenance prerequisite.

The Deligne packet contributes 63 approved whole-entry placements: 26 tier (a), 37 tier (d), from 86 variants and 61 distinct original bodies. The one original truncated at 4,000 characters remains held: `E:DOSSIER_EGA_SGA:C-SA23-ega-060`. The broader current statement does not restore its missing tail or credits. Local versus nonlocal comparison, the Artinian field assertion versus arbitrary-base classification, infinite-rank free quotients, and submodules not stable under the target algebra remain explicitly distinguished. All 266 historical events in this packet retain their original bodies and identities.

{cohen_text}

EGA IV4, Erratum IV 8, p. 347 suppresses Proposition 19.3.12 because its proof is erroneous. Earlier shorthand about withdrawal of its proof is clarified in the new approval, without changing old freezes. Suppression is not itself a counterexample to the mathematical assertion. Deligne's semi-exactness assertion is credited as a human statement without a printed proof; EGA 19.4.7 is its named smoothness application. The continuous-extension criterion is an exact reformulation of EGA 19.2.2. No priority claim follows from a tier-(d) assembled form.

The Stacks 0EGU final proof sentence needs a cycle representative. The postfreeze records give the exact correction and a counterexample to the literal cycle wording; the lemma remains valid. Root and worker source readings are separately dated and bounded. No maintained source text was edited.

## Documentary limits and source-copy exclusion

The missing `AG_OPEN_RECORDS.md` remains unidentified; the recovered complete assignment table has no row exactly assigned to Tome A. Eight monodromy prefixes and the additional Deligne prefix remain held where complete originals are missing. The source archive candidate that exceeds the connector limit remains unread. No missing tail, theorem or credit is reconstructed from metadata.

Three local source captures made for the pro-Tor exposure audit are explicitly excluded from every returned ZIP by their exact hashes in `SOURCE_CAPTURE_EXCLUSIONS.json`. The own derivations, comparisons and receipts remain included. Future full source captures are kept outside the deliverable directory. No attached archive, unchanged source paper, book, scan, full human extraction or older checkpoint ZIP is packaged.

## Actual fourth review and continuation

Review 04 occurred at **{review['actual_review_at']}** and found **no strict movement since review03**. New checks of inherited proved material, provenance placements, audits, controls and packaging do not move an inherited unresolved row or admit a chapter. The valuation decision was already counted once at review03. Consecutive reviews without movement: **one**. Continue Tome A. The next actual review is due **07:49:12 UTC**; the timed-stop condition has not yet been reached.

All 10,440 reconciliation rows and 856 inherited question groups have dated state snapshots. There are **zero complete chapters and zero printed statements**. Both tome editions remain unbuilt because the whole-volume provenance prerequisite is incomplete. The unchanged completion checker output is in `records/TOME_DONE_CHECK.txt` and reports incompleteness; unexamined rows are not labelled mathematically open merely for lack of work.

Tome B remains unopened. Mellin is permanently excluded. All 41 Alpöge declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, with exact Lean filenames and no local formal replay. The telegram folder was checked at {last['checked_at']}, returning {len(last['result'].get('files', []))} files; last incorporated message number remains zero. Continue after this checkpoint.
'''
(R / 'REPORT.md').write_text(prefix + report)
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'''\n## Checkpoint 08 continuation — {NOW.isoformat()}\n\nMathematical occurrences: {len(adj)}; new inherited-theorem checks since checkpoint07: {len(delta)}. Accepted strict main groups: {len(strict)}, covering {review['accepted_strict_main_occurrences']} occurrences, plus the separate valuation question. Human placements: {placed}; tiers {json.dumps(tiers)}; pending {human['pending']}. Check ledgers: {len(events)} events in {eventgroups} groups. Review04 records no strict movement and one consecutive no-movement review. Next review07:49:12 UTC. Zero chapters and printed statements; Tome B unopened.\n''')
out = f'''# SERIES_BOOK_I checkpoint 08

INCOMPLETE. Prepared {NOW.isoformat()}. Tome A remains active; Tome B is unopened. The actual fourth review at {review['actual_review_at']} found no strict movement. One consecutive no-movement review; continue. Next actual review: 07:49:12 UTC. No complete chapter or printed statement.

## Mathematical work and checks

There are {len(adj)} exact mathematical verdicts: {counts['proved']} proved, {counts['known, cited']} known/cited, and {false_count} false as stated with proved corrections. New occurrence checks since checkpoint07: {len(delta)}, individually listed below. Accepted strict main reconstructions: {len(strict)} groups, {review['accepted_strict_main_occurrences']} occurrences; separate valuation question: one group, one occurrence.

The complete canonical pro-Tor comparison is accepted at its nonlocal Noetherian scope for four exact occurrences, with pre-source proof freezes and later comparisons. Target-finite need not mean base-finite. The normalized LaTeX proof is a reversible later derivative, with no mathematical change. Definition-based programs include levelwise-isomorphism failure and a target-finite, base-infinite example. Finite checks are not proofs of the general statements.

{field_text}

The corrected global fixed-boundary argument has a completed separate source-aware adversarial audit, including the proper-henselian idempotent and equivariant component steps. It does not complete the earlier isolated reconstruction. A further statement-only attempt is active. None of these checks of already proved material is new strict movement.

## Provenance test and corrections

Whole-entry tiers: **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**. Pending: **{human['pending']:,}**. No tier-(c) entries or searches; the negative tier-(c) test is vacuous. No approved human provenance rests on AI material. Pending rows remain unplaced.

The Deligne packet adds63 placements, preserving the historical local and Artinian forms separately from stronger current statements. The complete original for `E:DOSSIER_EGA_SGA:C-SA23-ega-060` is still missing after its4,000-character prefix. Its current stronger witness does not restore the missing words or credits. {cohen_text}

Corrections since the last message: four repeated inventory reasons were replaced by exact individual source-variant explanations, as required by the unchanged completion checker; its count returned from18 to17 problems, with no complete-tome claim. The EGA erratum suppresses Proposition19.3.12 because its proof is erroneous, not only its proof; this does not refute the assertion. The field control's two known cases are monic triangular lifts with one perturbation, not wholly zero-error. The source-aware global audit makes explicit the proper-henselian idempotent argument and respects the SGA1 direct-edge caveat through finite spanning-tree paths. Stacks0EGU's previously reported cycle wording is independently confirmed and repaired in the postfreeze comparison, without changing the lemma. No original source or earlier frozen file is rewritten.

## Exact new occurrence checks

| Exact row ID | Verdict |
|---|---|
'''
out += ''.join('| `' + x['row_id'] + '` | ' + x['mathematical_status'] + ' |\n' for x in delta)
if not delta: out += '| None | Proof checks and provenance work are recorded above. |\n'
out += f'''\n## Messages and useful missing material

Telegram folder checked {last['checked_at']}; {len(last['result'].get('files', []))} files returned. Last incorporated message number: zero. Useful missing inputs remain the complete `DOSSIER_EGA_SGA_claims.json`, `DOSSIER_EGA_SGA_items.json`, and the Tome A `AG_OPEN_RECORDS.md`, at the source paths already bound in the recovery records. These requests do not suspend work.

All41 external declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, with their Lean filenames and no local Lean replay. Mellin remains permanently excluded.

The checkpoint contains all current own work, inventory, programs, dated reviews and evidence. Exact source captures are excluded by hash, along with input archives, books, scans, full source papers and earlier checkpoint ZIPs. Continue Tome A after saving.\n'''
(ROOT / 'SERIES_BOOK_I_checkpoint_08_out.md').write_text(out)
print(json.dumps({'prepared_at': NOW.isoformat(), 'mathematical_rows': len(adj), 'new_checks': len(delta),
                  'human_tiers': tiers, 'human_pending': human['pending'],
                  'strict_main_groups': len(strict), 'strict_main_occurrences': review['accepted_strict_main_occurrences'],
                  'events': len(events), 'eventgroups': eventgroups, 'bound_files': len(bindings),
                  'field_accepted': field_accepted, 'cohen_accepted': cohen_accepted,
                  'review04': review['actual_review_at']}, indent=2))
