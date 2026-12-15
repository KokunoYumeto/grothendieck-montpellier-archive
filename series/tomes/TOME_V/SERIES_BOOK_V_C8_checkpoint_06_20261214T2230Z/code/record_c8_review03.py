"""One-time third C8 progress review; no status is inferred from packaging."""
from pathlib import Path
from datetime import datetime, timezone
import collections, csv, hashlib, json, re

R = Path('/workspace/scratch/296bc080f52a/work/TOME_V')
W = R / 'records/work_in_progress'
now = datetime.now(timezone.utc).isoformat()
previous = json.loads((R / 'records/reviews/C8_REVIEW_02.json').read_text())
out = R / 'records/reviews/C8_REVIEW_03.json'
assert not out.exists()

def table(name):
    with (R / (name + '.tsv')).open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

inv = table('INVENTORY')
byid = {r['row_id']: r for r in inv}
assert all(byid[f'BV-CURRENT-{i:04d}']['status'] == 'proved' for i in range(459,467))
assert all(byid[x]['status'] == 'proved' for x in ('BV-E-003544','BV-A-004113'))
blank = sorted(r['row_id'] for r in inv if not r['status'].strip())
ranges = []
for rid in blank:
    m = re.fullmatch(r'(.*-)(\d+)', rid)
    prefix, number, width = m.group(1), int(m.group(2)), len(m.group(2))
    if ranges and ranges[-1]['prefix'] == prefix and ranges[-1]['last'] + 1 == number:
        ranges[-1]['last'] = number
    else:
        ranges.append(dict(prefix=prefix, first=number, last=number, width=width))
assert [r['prefix'] + str(i).zfill(r['width']) for r in ranges for i in range(r['first'],r['last']+1)] == blank
census = {n:len(table(n)) for n in ['INVENTORY','CHECK_EVENTS','PROVENANCE_ACCESS','PROVENANCE','LIBRARY_LINKS','VERDICTS','SOURCE_FINDINGS','LITERATURE']}
census.update(blank=len(blank), current=sum(r['row_id'].startswith('BV-CURRENT-') for r in inv), bibliography_entries=len(re.findall(r'@\w+\s*\{',(R/'TOME_references.bib').read_text())))
tiers = collections.Counter(r['tier'] for r in table('PROVENANCE_ACCESS'))
gates = previous['main_gates'].copy()
gates['4'] = r'The residual sequence remains \(1\to U(M)\to\ker s_5\to J/J_{\rm null}\to0\), with \(U(M)=e(\ker T)\). The complete source-exposed finite-picture publication and its third comparison retain their recorded checks, including the common-curve stable-frame bridge. All four statement-first attempts retain their incomplete freezes. The fourth still-unexposed addendum now writes the local lower-addition trace, ghost-disc collar and finite merger maps with all tagged components and integer linking terms. Root has now read all current sections1–9.3, including every map in that working transfer. The referenced section10 and full independent theorem have not been delivered complete; no whole-theorem check is inferred from this partial delivery. The current construction remains active at its actual scope. No whole-Q4 proved disposition is added. The simply connected and finite-rank free-abelian scopes remain as printed. Neither vanishing of U(M) nor classification of arbitrary eyes by invariant equality is asserted.'
gates['10'] = r'The ten complete original C8 source assertions now decide twenty original E/A rows. The full arbitrary-projector weighted-density assertion has a statement-first primary-assisted reconstruction frozen before original-proof exposure; its full limit is exactly zero for a finite fixed set and one half for an infinite fixed set. Its four printed results include both inverse coordinate maps, arbitrary finite-field-extension weights, actual elliptic endomorphism lifting/descent and spectral coefficient action. CURRENT0459–0460 separately prove the exact abelian-lift algebraic essential image and an explicit F5 surface obstruction; source finding109 corrects the unrestricted object assertion in PRS2026 Theorem3.4. CURRENT0461–0462 prove the exact quotient-filtration sequence and actual elliptic counterexample to the stronger intermediate assertion in Tang Corollary5.2.3 proof; source finding110 gives no verdict on the corollary under beta>3/4. These source corrections decide no additional original E/A records. All earlier C8 results and their literal scopes remain, including the p>=5 ordinary-theta context and all p>2 one-place residue degrees. Integral comparison-diagram image equality, comparison-point genericity, the remaining general non-CM period algebraicity problem and all other unassessed originals retain their unresolved gates.'
gates['15'] = f'Every unassessed original remains represented by its current inventory row. This review records all {len(blank)} blank identifiers by exactly reversible ranges and every explicitly open row by its actual status. The complete density assertion decides BV-E-003544/BV-A-004113 at their exact scope. Two complete literal diamond-source copies BV-D-004941/BV-D-004967 are separately assessed known,cited through CURRENT0303, after both governing contexts and the entire existing proof were read and the identity-on-named-elements morphism and inverse were checked. No adjacent statement inherits a verdict.'
openrows = [{k:r.get(k,'') for k in ['row_id','status','assessment_state','printed_label','source_core_eid','assessment_note']} for r in inv if r['status'].strip() and ('open' in r['status'].lower() or 'unproved' in r['status'].lower())]
telegram = dict(utc='2026-12-14T21:56:07Z', timing='First observed clock after the successful exact query; individual tool completion time was not captured.', query="name = 'SERIES_BOOK_V_C8' and '1R05HvIIFH2vHZMdgr7jzpVCJsGaTP09s' in parents and trashed = false", results=0, last_incorporated='C7 in001 and in002')
record = dict(review=3, run='SERIES_BOOK_V_C8', credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8', completed_utc=now, previous_review_utc=previous['completed_utc'], next_due_utc='2026-12-14T23:00:00Z', no_movement_streak=0, census=census,
    movement=dict(criteria=['Four further complete original records decided, including two literal diamond-source copies','Eight complete current results printed with whole proofs','Two complete bounded primary-source corrections recorded'], new_original_dispositions=['BV-E-003544','BV-A-004113','BV-D-004941','BV-D-004967'], new_current_rows=[f'BV-CURRENT-{i:04d}' for i in range(459,467)], new_source_findings=['BV-SF-0109','BV-SF-0110'], new_check_events_total=census['CHECK_EVENTS']-previous['census']['CHECK_EVENTS'], cumulative_C8_original_dispositions=22, cumulative_C8_original_EA_dispositions=20, cumulative_C8_original_D_dispositions=2, cumulative_C8_current_results=17, cumulative_C8_source_findings=9, qualification='Raw check-event count is not itself mathematical movement. The complete proofs, exact source corrections and original dispositions constitute movement. Downloads, bibliography preparation, build/render work, packaging and status records are excluded. Q4 has no new main proved disposition.'),
    main_gates=gates, all_blank_identifiers=dict(count=len(blank),inclusive_ranges=ranges,expanded_list_verified_against_live_inventory=True,state='Unassessed; mathematical status remains blank.'), explicitly_open_rows=openrows,
    provenance_tiers=dict(a=tiers.get('a',0),b=tiers.get('b',0),c=tiers.get('c',0),d=tiers.get('d',0),historical_refuted_assertion_outside_access_census=tiers.get('historical refuted assertion',0),tier_c_searches=[],tier_c_accessible_human_statement='No tier-(c) entry exists; none is stated in an accessible human text.',human_provenance='Human provenance is the cited human literature; AI sources and present derivations receive separate credit.'), telegram_check=telegram,
    build='The CP06 full-edition build includes the new exact-image theorem, explicit surface obstruction, density classification and Tang source finding. Its actual completion and PDF measurements are recorded in BUILD_RESULT.json and the checkpoint review. No build outcome is assumed here.', completion='The tome remains incomplete. The unchanged completion checker last reported31problems. Its next full-input run is required before CP06. No stopping condition is met.')
out.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## Third C8 progress review — '+now+'\n\nEight complete results CURRENT0459–0466 and source findings109–110 have been printed and checked. The full density assertion decides two further original rows, for twenty C8 original E/A dispositions. Two separately checked whole diamond-source copies give twenty-two total original decisions. The separate two source corrections keep their bounded scopes. All sixteen main gates, every blank identifier and all explicit open rows are recorded in records/reviews/C8_REVIEW_03.json; the ranges were expanded and checked against the live inventory. No complete independent Q4 proof is recorded.\n\n')
    f.write('Census: '+json.dumps(census,ensure_ascii=False)+'. Provenance tiers: '+json.dumps(record['provenance_tiers'],ensure_ascii=False)+'.\n\nThe no-movement streak is zero; next review23:00UTC. The latest exact telegram query returned no C8 folder. The scheduled checkpoint preserves both full editions and current mathematical work, and work continues afterwards.\n')
s=json.loads((W/'c8_current_state.json').read_text())
s.update(utc=now,last_progress_review_utc=now,next_progress_review_utc='2026-12-14T23:00:00Z',no_movement_reviews=0,telegram_check=telegram,provenance_tiers=record['provenance_tiers'])
(W/'c8_current_state.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(completed_utc=now,census=census,blank_ranges=len(ranges),new_check_events=record['movement']['new_check_events_total'],no_movement_streak=0,next_due='23:00UTC',sha256=hashlib.sha256(out.read_bytes()).hexdigest()),indent=2))
