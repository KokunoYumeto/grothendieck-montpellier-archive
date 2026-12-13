#!/usr/bin/env python3
"""Prepare checkpoint06 from the current reviewed state, only at the real deadline."""
from pathlib import Path
import collections,csv,datetime,hashlib,io,json,zipfile
R=Path(__file__).resolve().parents[1];D=R/'records';ROOT=R.parent
NOW=datetime.datetime.now(datetime.timezone.utc)
assert NOW>=datetime.datetime(2026,12,10,5,19,12,tzinfo=datetime.timezone.utc)
assert not (D/'CHECKPOINT_06_INTEGRITY.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,data):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(data)
adj=rows(D/'ADJUDICATIONS.tsv');inv=rows(R/'INVENTORY.tsv');human=json.loads((D/'HUMAN_ENTRY_CENSUS.json').read_text())
counts=collections.Counter(x['mathematical_status'] for x in adj)
with zipfile.ZipFile(ROOT.parent/'SERIES_BOOK_I_checkpoint_05.zip') as z:
 old=list(csv.DictReader(io.StringIO(z.read('SERIES_BOOK_I/TOME_I_A/records/ADJUDICATIONS.tsv').decode()),delimiter='\t'))
oldids={x['row_id'] for x in old};delta=[x for x in adj if x['row_id'] not in oldids]
write(D/'CHECKPOINT_06_MATHEMATICAL_CHANGES.tsv',['row_id','mathematical_status','checked_scope','proof_record','comparison_record'],delta)
bindings={}
for a in adj:
 for kind in ('proof','comparison'):
  p,h=a[kind+'_record'],a[kind+'_sha256'];assert p not in bindings or bindings[p]==h;bindings[p]=h
for p,h in bindings.items():assert sha(R/p)==h,p
mainnames=['HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json','HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json','MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json','UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json','POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json','POSITIVE_CHARACTERISTIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json','NETWORK_MAIN_ISOLATED_ROOT_COMPARISON_RECEIPT.json']
independent=[]
for name in mainnames:
 p=D/'independent'/name
 if not p.exists():continue
 o=json.loads(p.read_text())
 for kind in ('proof','comparison'):assert sha(R/o[kind+'_record'])==o[kind+'_sha256']
 independent.append({'path':str(p.relative_to(R)),'sha256':sha(p)})
valuation=next((a for a in adj if a['row_id']=='E:DOSSIER_EGA_SGA:C-SA13-227'),None)
vr=D/'independent/VALUATION_INERTIA_ROOT_COMPARISON_RECEIPT.json'
additional=[]
if valuation:
 assert vr.exists();o=json.loads(vr.read_text())
 for kind in ('proof','comparison'):assert sha(R/o[kind+'_record'])==o[kind+'_sha256']
 additional.append({'path':str(vr.relative_to(R)),'sha256':sha(vr)})
integrity={'checked_at':NOW.isoformat(),'mathematical_rows':len(adj),'distinct_bound_files':len(bindings),'bindings':bindings,'accepted_strict_main_receipts':independent,'additional_isolated_question_receipts':additional,'failures':[],'meaning':'Evidence integrity only; not a mathematical proof, human expert verification or formal replay.'}
(D/'CHECKPOINT_06_INTEGRITY.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
last=json.loads((D/'TELEGRAMS.json').read_text())['checks'][-1];tiers=human['tiers'];placed=sum(tiers.values());clusters=len({a['cluster'] for a in adj})
false_count=sum(v for k,v in counts.items() if k.startswith('false as stated'))
valuation_state=(r'The inherited unresolved arbitrary-valuation assertion in `E:DOSSIER_EGA_SGA:C-SA13-227` is disproved: a dominating valuation on \(K(t)\), with \(K=\mathbf C((x))\), has inertia image of index at least \(n!\) for every \(n\). The corrected Gauss choice \(V[t]_{\mathfrak m_VV[t]}\) gives a surjective inertia map for every DVR and every compatible prolongation. The surrounding geometric compatibility is not asserted. This is one precise inherited unresolved valuation question decided, eligible for the next actual review; neither broad subject group is declared solved.' if valuation else 'The frozen arbitrary-valuation counterexample and Gauss repair have a completed or ongoing separate root review. They remain unaccepted in the registry at this snapshot; no strict movement is anticipated.')
network_state=('The local-ring-network main theorem now has an accepted complete statement-only reconstruction and later source-aware comparison.' if (D/'independent/NETWORK_MAIN_ISOLATED_ROOT_COMPARISON_RECEIPT.json').exists() else 'The local-ring-network main theorem has a newly prepared statement-only reconstruction; its root-comparison requirement remains at the exact state recorded in its files and is not counted as accepted here.')
review=json.loads((D/'PROGRESS_REVIEW_02.json').read_text())
prefix=(R/'REPORT.md').read_text().split('## Current mathematical decisions')[0]
report=f'''## Current mathematical decisions

Checkpoint 06, prepared {NOW.isoformat()}, records **{len(adj)}** exact mathematical occurrences: **{counts['proved']} proved**, **{counts['known, cited']} known, cited**, and **{false_count} false as stated with counterexamples and corrected statements**. There are {clusters} scope-cluster labels, an accounting count rather than a count of new theorems. The {len(delta)} newly adjudicated occurrences since checkpoint05 are listed in `records/CHECKPOINT_06_MATHEMATICAL_CHANGES.tsv`. All {len(bindings)} distinct evidence files bound to the adjudication registry matched their hashes. Separate accepted reconstruction receipts were also checked.

{valuation_state}

The positive-characteristic discrete formal-smoothness criterion has been accepted at all five exact occurrences after complete root review. Its finite absolute Frobenius-degree condition is distinguished from finite relative differential rank, and its two infinite-rank obstructions are proved separately. Human Tanimoto, EGA and Stacks components, their exact scopes and reading limits are preserved. The fresh proof of this inherited proved theorem does not count as strict movement. The earlier correction of the unchanged numerical bound under nonnormal descent is retained; qualitative finite generation remains valid.

## Independent proof and source requirements

There are {len(independent)} accepted strict main-statement reconstruction groups. Henselian A and B, meromorphic realization, uniform finite presentations, and the characteristic-zero and positive-characteristic power-series theorems have full later root comparisons. The valuation decision has its own isolated question proof and source-aware review if registered above. {network_state}

The global fixed-boundary isolated attempt remains partial in the nonprojective positive-characteristic case, despite the separate complete source-aware proof of the exact general statement. That distinction is unchanged. No fresh proof is inferred solely from an identical statement, an inherited verdict, a finite control, or a source-placement map. Earlier immutable proofs, failed attempts, exposure histories and corrected source metadata remain intact.

The provisional check-event registry has append-only supplements for uniform presentations, characteristic-zero and vertical work, and positive-characteristic work. Newer proof receipts preserve their own events even before further event-registry reconciliation. There are 18,317 inherited events. No printed check identifier is fabricated, no human expert review is claimed, and no local Lean replay is claimed. All 41 Alpöge declarations retain the exact external theorem credit and Lean filenames.

## Whole-entry human-source census

Approved whole-entry access tiers: **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**, covering **{placed}** occurrences. **{human['pending']:,}** remain pending. These are source placements, not printed admissions. There are no tier-(c) entries and no tier-(c) searches to list. No assigned tier-(c) statement is stated in a human text held or opened; this test is vacuous and does not imply that all pending literature was searched. No approved entry's human provenance rests on AI material. Pending entries have not passed the human-provenance test.

The 53-occurrence second variants packet and 43-occurrence third packet are approved with exact registered variants, cleaned witnesses, preserved historical events and source access boundaries. The third packet distinguishes original manuscript statements, their completed arguments and later compound formulations. Ax's original publisher metadata is bibliographic credit without an effective mathematical access tier; the actual accessible theorem statement is the human Kuhlmann–Matusinski–Shkop text. The earlier frozen component label is preserved and corrected by the root approval, not concealed. Hua's named contributor/editor credit and declared AI proof authorship remain separate; the AI proof is not human provenance.

The next 49-occurrence network-variant provenance packet remains at its actual frozen or ongoing state, without presumed approval. No breadth or whole-volume completion is inferred from these finite batches.

## Actual progress reviews and remaining work

Review01 at 03:49:13 UTC recorded two precise inherited questions moved. Review02 at {review['actual_review_at']} recorded no additional strict movement and a consecutive no-movement count of one. These dated reviews are unchanged. The next actual review is due **05:49:12 UTC**; this checkpoint does not conduct an early review or predeclare its result. Any accepted valuation decision above is new work since review02 and will be assessed at that time. Provenance, repeated proof checks, metadata and packaging are not movement.

There are **zero complete chapters and zero printed statements**. Neither tome edition has been built because whole-volume human provenance is incomplete. The original completion checker's current output is retained in `records/TOME_DONE_CHECK.txt`; it reports incompleteness. Empty printed statement and label fields are not filled with placeholders. Unexamined work is not called mathematically open merely because it has not been completed.

Tome B remains unopened. Mellin is permanently excluded. The advertised missing open-records file was checked against both the held paths and the actual Tome A ZIP member list; no absent record was invented. The telegram folder was listed at {last['checked_at']}; its recorded result contains {len(last['result'].get('files',[]))} files. Last incorporated message number remains zero. Continue Tome A after checkpoint06.
'''
(R/'REPORT.md').write_text(prefix+report)
with (R/'PROGRESS_LEDGER.md').open('a') as f:
 f.write(f'''\n## Checkpoint06 continuation — {NOW.isoformat()}\n\nCurrent exact verdicts: {len(adj)} occurrences; {counts['proved']} proved, {counts['known, cited']} known/cited, {false_count} false as stated with correction. Approved human placements: {placed}; tiers {json.dumps(tiers)}; pending {human['pending']}. {valuation_state}\n\nPositive-characteristic full reconstruction is accepted but does not change an inherited open status. {network_state} No timed review is performed at this checkpoint. Review02's historical consecutive no-movement count is one; next actual review05:49:12 UTC. Zero complete chapters, zero printed statements, Tome B unopened. Telegram check {last['checked_at']}; last incorporated number zero.\n''')
out=f'''# SERIES_BOOK_I checkpoint06

INCOMPLETE. Continuation checkpoint prepared {NOW.isoformat()}. Tome A remains active; Tome B is unopened. No chapter or statement is printed. The next actual progress review is due at05:49:12 UTC. Continue after saving.

## Exact mathematical changes

There are {len(adj)} checked occurrence scopes: {counts['proved']} proved, {counts['known, cited']} known, cited, and {false_count} false as stated with counterexamples and corrected statements. {len(delta)} new occurrence verdicts since checkpoint05 appear below. {len(independent)} strict main-reconstruction groups are accepted at this snapshot. The global fixed-boundary isolated attempt still lacks the general nonprojective positive-characteristic step, separately from the accepted source-aware proof.

{valuation_state}

The five positive-characteristic power-series main occurrences are now accepted with a full isolated proof, root comparison, source placement and finite controls. This is verification of inherited proved material, not strict movement. {network_state}

## Human provenance test and input corrections

Whole-entry tiers: **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**. Pending: **{human['pending']:,}**. No tier-(c) entries, hence no tier-(c) searches to list. No assigned tier-(c) entry is stated in a human text held or opened; this is a vacuous test, not an exhaustive literature claim. No approved entry's human provenance rests on AI material. Pending rows remain unplaced. Human theorem statements without printed proofs still receive their authors' credit and actual access tier.

The third variants packet corrects the effective access status of Ax publisher metadata to bibliographic-only; the mathematical statement was read in the open human Kuhlmann–Matusinski–Shkop paper. Grothendieck's original manuscript proposition is credited as his statement, with its proof sketch distinguished from the completed argument. All historical source/model credits and immutable records remain. The named missing `AG_OPEN_RECORDS.md` was absent from both the held path and the Tome A ZIP; this is recorded without fabricating an open row. Earlier numerical nonnormal-descent and Hua-origin corrections remain effective.

All 41 Alpöge declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, with their Lean filenames. No local formal replay. Mellin remains permanently excluded.

The telegram folder was checked at {last['checked_at']}; {len(last['result'].get('files',[]))} files returned. Last incorporated message number: zero. A complete fresh proof or precise human proof of the general original-boundary finite-generation theorem for a normal proper nonprojective scheme in positive characteristic would address the remaining isolated reconstruction requirement. This source request does not suspend work.

## Newly adjudicated occurrence IDs

| Exact row ID | Verdict |
|---|---|
'''
out+=''.join('| `'+x['row_id']+'` | '+x['mathematical_status']+' |\n' for x in delta)
if not delta:out+='| None | No pending review promoted to a verdict |\n'
out+='\nThe full current work, inventory, dated reviews, evidence and code are included. Human books, scans, source-paper copies, input ZIPs and prior checkpoint ZIPs are excluded. The checkpoint is not a stopping point.\n'
(ROOT/'SERIES_BOOK_I_checkpoint_06_out.md').write_text(out)
print(json.dumps({'prepared_at':NOW.isoformat(),'math_rows':len(adj),'new_rows':len(delta),'human_tiers':tiers,'human_pending':human['pending'],'bound_files':len(bindings),'strict_main_groups':len(independent),'valuation_question_accepted':bool(valuation),'new_hourly_review':False},indent=2))
