"""One-time second hourly C8 review, based on the live registers."""
from pathlib import Path
from datetime import datetime, timezone
import csv, collections, hashlib, json, re

R = Path('/workspace/scratch/296bc080f52a/work/TOME_V')
now = datetime.now(timezone.utc).isoformat()
previous = json.loads((R / 'records/reviews/C8_REVIEW_01.json').read_text())

def table(name):
    with (R / (name + '.tsv')).open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

inv = table('INVENTORY')
blank = sorted(r['row_id'] for r in inv if not r['status'].strip())
ranges = []
for rid in blank:
    m = re.fullmatch(r'(.*-)(\d+)', rid)
    prefix, num, width = m.group(1), int(m.group(2)), len(m.group(2))
    if ranges and ranges[-1]['prefix'] == prefix and ranges[-1]['last'] + 1 == num:
        ranges[-1]['last'] = num
    else:
        ranges.append(dict(prefix=prefix, first=num, last=num, width=width))
assert [r['prefix'] + str(i).zfill(r['width']) for r in ranges for i in range(r['first'], r['last'] + 1)] == blank
census = {n: len(table(n)) for n in ['INVENTORY', 'CHECK_EVENTS', 'PROVENANCE_ACCESS', 'PROVENANCE', 'LIBRARY_LINKS', 'VERDICTS', 'SOURCE_FINDINGS', 'LITERATURE']}
census.update(blank=len(blank), current=sum(r['row_id'].startswith('BV-CURRENT-') for r in inv), bibliography_entries=len(re.findall(r'@\w+\s*\{', (R / 'TOME_references.bib').read_text())))
tiers = collections.Counter(r['tier'] for r in table('PROVENANCE_ACCESS'))
gates = previous['main_gates'].copy()
gates['4'] = r'The residual sequence remains \(1\to U(M)\to\ker s_5\to J/J_{\rm null}\to0\), with \(U(M)=e(\ker T)\). The simply connected and finite-rank free-abelian cases retain their proved scopes. The complete source-exposed publication now includes the explicitly checked original finite picture, endpoint sheets, full cap transport, actual ordered merger, finite marking correction and common-curve stable-frame comparison. The last comparison supplies successive single-block shears and inverses, actual two-disk sphere, its null-homotopy, and collar-fixed framing homotopy, stopping disk domains at equal-index cuts. The third source-exposed comparison is complete. The fourth statement-first attempt froze incomplete at 20:33:45, leaving the full birth/death transfer unconstructed; its still-unexposed addendum is developing that exact transfer. No complete independent proof has yet succeeded, no main proved disposition is added, and neither \(U(M)=0\) nor classification of arbitrary eyes by invariant equality is asserted.'
gates['10'] = r'Nine complete C8 elliptic results CURRENT0450–0458 decide eighteen original E/A rows. The new whole one-place Frobenius proposition includes every number field, every unramified good place with \(p>2\), all residue degrees and ordinary/supersingular reduction. Its actual endomorphism lift, dual filtration transport, formal completion inverse, endomorphism base-extension inverse, absolute semilinear norm and projector-kernel map are printed and checked. The eight earlier complete C8 results and seven source findings0102–0108 retain their scopes. The ordinary theta criterion retains its original \(p\ge5\) context. Integral comparison-diagram image equality, comparison-point genericity, the remaining general non-CM period algebraicity problem, and every other blank original keep their unresolved gates. A separate statement-first audit of the complete cited PRS Theorem3.4 is active; it has no disposition at this review.'
gates['15'] = 'Every unassessed original remains represented by its current inventory row. This review records all 4615 blank identifiers by exactly reversible ranges and all explicitly open rows by their current status. The complete one-place assertion decides only its two original E/A records; no neighboring statement inherits that verdict.'
openrows = [{k: r.get(k, '') for k in ['row_id', 'status', 'assessment_state', 'printed_label', 'source_core_eid', 'assessment_note']} for r in inv if r['status'].strip() and ('open' in r['status'].lower() or 'unproved' in r['status'].lower())]
record = dict(
    review=2, run='SERIES_BOOK_V_C8', credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8', completed_utc=now,
    previous_review_utc=previous['completed_utc'], next_due_utc='2026-12-14T22:00:00Z', no_movement_streak=0, census=census,
    movement=dict(criteria=['a: two additional complete original records decided', 'b: full one-place result integrated', 'c: complete source-exposed Q4 proof checks recorded for the unadmitted main entry'],
                  new_original_dispositions=['BV-E-003520', 'BV-A-004114'], new_current_rows=['BV-CURRENT-0458'], new_source_findings=[],
                  new_check_events_total=census['CHECK_EVENTS'] - previous['census']['CHECK_EVENTS'],
                  cumulative_C8_original_dispositions=18, cumulative_C8_current_results=9, cumulative_C8_source_findings=7,
                  qualification='The event difference is a raw count. Mathematical movement consists of the complete printed one-place proof and the exact Q4 proof comparisons. Bibliography preparation, source downloads, rendering, build review, checkpoint preparation and status records are excluded. The Q4 main theorem has no new proved disposition.'),
    main_gates=gates,
    all_blank_identifiers=dict(count=len(blank), inclusive_ranges=ranges, expanded_list_verified_against_live_inventory=True, state='Unassessed; mathematical status remains blank.'),
    explicitly_open_rows=openrows,
    provenance_tiers=dict(a=tiers.get('a', 0), b=tiers.get('b', 0), c=tiers.get('c', 0), d=tiers.get('d', 0), historical_refuted_assertion_outside_access_census=tiers.get('historical refuted assertion', 0), tier_c_searches=[], tier_c_accessible_human_statement='No tier-(c) entry exists; none is stated in an accessible human text.', human_provenance='Human provenance is the cited human literature. AI inputs and current derivations are credited separately and do not supply human provenance.'),
    telegram_check=dict(utc='2026-12-14T21:03:51Z', query="name = 'SERIES_BOOK_V_C8' and '1R05HvIIFH2vHZMdgr7jzpVCJsGaTP09s' in parents and trashed = false", results=0, last_incorporated='C7 in001 and in002'),
    build='The latest successful matching pair completed20:17:21UTC, with eight C8 results and SF108:1597/1598pages; zero missing glyphs, unresolved references, duplicate labels and overflow above2pt. The newly integrated one-place result will enter the scheduled CP05 full-edition build.',
    completion='The tome remains incomplete. The unchanged completion checker last reported31problems. No stopping condition is met.'
)
out = R / 'records/reviews/C8_REVIEW_02.json'
assert not out.exists()
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
with (R / 'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## Second C8 progress review — ' + now + '\n\n')
    f.write('Since review01, the complete one-place Frobenius proposition has been printed, deciding two additional original records. The full Q4 source-exposed publication, its finite marking calculation, the fourth frozen incomplete reconstruction, the final third comparison and the stable-frame supplement have their actual checks in CHECK_EVENTS.tsv. The raw event increase is ' + str(record['movement']['new_check_events_total']) + '. Q4 remains unadmitted. The complete sixteen main gates, all blank identifiers and all explicitly open rows are in records/reviews/C8_REVIEW_02.json. The blank ranges were expanded and checked against the live inventory.\n\n')
    f.write(f"Census: {census['INVENTORY']} inventory rows; {census['blank']} blank; {census['current']} current statements; {census['CHECK_EVENTS']} check events; {census['SOURCE_FINDINGS']} source findings. Access tiers (a) {tiers.get('a',0)}, (b) {tiers.get('b',0)}, (c) {tiers.get('c',0)}, (d) {tiers.get('d',0)}, plus one historical refuted quotation outside the classification. There are no tier-(c) searches or accessible-human tier-(c) statements. AI credit remains separate from human provenance.\n\n")
    f.write('The no-movement streak is zero; the next review is due at22:00UTC. The exact telegram query at21:03:51UTC returned no C8 folder. The next scheduled checkpoint is around21:17UTC, with a new matching build. Work continues.\n')
statefile = R / 'records/work_in_progress/c8_current_state.json'
s = json.loads(statefile.read_text())
s.update(utc=now, last_progress_review_utc=now, next_progress_review_utc='2026-12-14T22:00:00Z', no_movement_reviews=0, telegram_check=record['telegram_check'], provenance_tiers=record['provenance_tiers'])
statefile.write_text(json.dumps(s, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(dict(completed_utc=now, census=census, blank_ranges=len(ranges), new_check_events=record['movement']['new_check_events_total'], no_movement_streak=0, next_due='22:00UTC', sha256=hashlib.sha256(out.read_bytes()).hexdigest()), indent=2))
