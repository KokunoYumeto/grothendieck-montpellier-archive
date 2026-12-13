#!/usr/bin/env python3
"""Prepare the fifth continuation snapshot; no timed progress review is invented."""
from pathlib import Path
import collections,csv,datetime,hashlib,io,json,zipfile
R=Path(__file__).resolve().parents[1];D=R/'records';ROOT=R.parent
NOW=datetime.datetime.now(datetime.timezone.utc)
assert not (D/'CHECKPOINT_05_INTEGRITY.json').exists(), 'Do not overwrite a checkpoint preparation'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        q=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');q.writeheader();q.writerows(rows)
adj=read(D/'ADJUDICATIONS.tsv');inv=read(R/'INVENTORY.tsv');human=json.loads((D/'HUMAN_ENTRY_CENSUS.json').read_text())
counts=collections.Counter(x['mathematical_status'] for x in adj)
with zipfile.ZipFile(ROOT.parent/'SERIES_BOOK_I_checkpoint_04.zip') as z:
    old=list(csv.DictReader(io.StringIO(z.read('SERIES_BOOK_I/TOME_I_A/records/ADJUDICATIONS.tsv').decode()),delimiter='\t'))
oldids={x['row_id'] for x in old};delta=[x for x in adj if x['row_id'] not in oldids]
write(D/'CHECKPOINT_05_MATHEMATICAL_CHANGES.tsv',['row_id','mathematical_status','checked_scope','proof_record','comparison_record'],delta)
bindings={}
for a in adj:
    for kind in ('proof','comparison'):
        p,h=a[kind+'_record'],a[kind+'_sha256']
        assert p not in bindings or bindings[p]==h
        bindings[p]=h
for p,h in bindings.items():assert sha(R/p)==h,p
independent=[]
for name in ['HENSELIAN_A_ISOLATED_ROOT_COMPARISON_RECEIPT.json','HENSELIAN_B_CLEAN_ROOT_COMPARISON_RECEIPT.json','MEROMORPHIC_ISOLATED_ROOT_COMPARISON_RECEIPT.json','UNIFORM_PRESENTATIONS_ISOLATED_ROOT_COMPARISON_RECEIPT.json','POWER_SERIES_ISOLATED_ROOT_COMPARISON_RECEIPT.json']:
    p=D/'independent'/name;o=json.loads(p.read_text())
    for kind in ('proof','comparison'):assert sha(R/o[kind+'_record'])==o[kind+'_sha256']
    independent.append({'path':str(p.relative_to(R)),'sha256':sha(p)})
integrity={'checked_at':NOW.isoformat(),'mathematical_rows':len(adj),'distinct_bound_files':len(bindings),'bindings':bindings,'additional_independent_main_receipts':independent,'failures':[],'meaning':'Evidence integrity only; not a mathematical proof, human verification or formal replay.'}
(D/'CHECKPOINT_05_INTEGRITY.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n')
last=json.loads((D/'TELEGRAMS.json').read_text())['checks'][-1]
tiers=human['tiers'];placed=sum(tiers.values());clusters=len({a['cluster'] for a in adj})
fibration=[a for a in adj if a['row_id'] in ['E:RESEARCH_SA12:D:'+s for s in ['vertical-fibration-exact','vertical-fibration-multiplicity','surface-map-to-curve','vertical-fibration-models']]]
fibration_state=('The four vertical-fibration occurrences have been adjudicated: the exact-sequence, multiplicity and finite-puncture assertions are proved; the model-descent occurrence is false under the literal unchanged numerical-bound reading and is corrected to preserve numerical descent only for a normal birational target and qualitative finite generation for a nonnormal target.' if len(fibration)==4 else 'The four vertical-fibration occurrences have a complete root review and a separately tasked source-aware referee review; their exact registry state is retained without anticipating acceptance. The root review distinguishes valid qualitative nonnormal descent from the false unchanged numerical bound.')
prefix=(R/'REPORT.md').read_text().split('## Current mathematical decisions')[0]
report=f'''## Current mathematical decisions

At checkpoint 05, {len(adj)} reconciliation rows have checked exact mathematical scopes: {counts['proved']} proved, {counts['known, cited']} known, cited, and {sum(v for k,v in counts.items() if k.startswith('false as stated'))} false as stated with counterexamples and corrected statements. There are {clusters} scope-cluster accounting labels, not a count of distinct new theorems. The {len(delta)} newly adjudicated occurrence IDs since checkpoint 04 are listed in `records/CHECKPOINT_05_MATHEMATICAL_CHANGES.tsv`. Every one of the {len(bindings)} distinct evidence files bound to the adjudication registry matched its recorded hash. The five separately accepted strict main-proof pairs also matched their receipts.

{fibration_state}

The numerical counterexample uses a nodal rational curve and its connected étale double cover. Its normalization, multiplied by a projective line, has a smooth proper fibration with both genera zero and empty boundary. Its normal-model bound is zero, whereas the nonnormal target has a nontrivial étale double cover. Overlap generators in finite descent are indispensable. The correction does not refute qualitative finite generation. These are checks and a correction to inherited proved material, not a claimed settlement of another inherited open question.

The first actual three-hour review at 03:49:13 UTC recorded two mathematical questions moved from inherited unresolved status to proof: same-field all-degree curve-to-scheme finite generation, and the general proper original-boundary finite-generation result. No additional strict movement is claimed in this checkpoint period. Source placements, independent checks and packaging do not count. The next actual progress review is due at 04:49:12 UTC, not at this checkpoint. The stopping condition has not been reached.

## Independent proof requirements

Five strict main-statement reconstruction groups are now accepted after separate complete root comparison: Henselian A, Henselian B, meromorphic realization, uniform finite presentations, and the characteristic-zero power-series obstruction. They cover twelve exact inventory occurrences. That count does not mean twelve independent proofs. The uniform proof establishes all three numerical bounds and its own canonical-limit counterexample. The characteristic-zero proof establishes ordinary nonprojectivity and constructs the failed square-zero lift directly. The meromorphic denominator addendum characterizes precisely which denominators become invertible and supplies adverse prime-index controls. Their finite computations remain controls, not proofs of infinite assertions or formal certificates.

The fresh isolated global fixed-boundary attempt proves projective and specified fibration cases and diagnoses the exceptional-divisor obstruction, but does not reconstruct the full general proper statement. Its independent-main requirement therefore remains unmet, separately from the accepted complete source-aware proof. The positive-characteristic power-series reconstruction is frozen separately and awaits complete root comparison; it is not counted as accepted here. Original freezes, later source-aware exposure, failed isolation attempts, historical credits and actual reading limits are all retained distinctly.

The provisional event registry and its append-only supplements separate actual proof freezes, later root comparisons, controls and metadata work. All printed-label fields remain empty; no inventory ID is used as a fabricated printed check identifier. The 18,317 inherited events remain in their original registry. No human expert review or local formal replay is claimed. All 41 Alpöge declarations retain their exact external theorem credit and Lean filenames.

## Whole-entry human-source census

The approved access tiers are **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**, covering **{placed}** occurrences; **{human['pending']:,}** remain pending. These are individually scoped source placements, not printed admissions. No tier-(c) entry is assigned, so there are no tier-(c) searches to list. No assigned tier-(c) statement is stated in a human text held or opened: this negative test is vacuous and does not claim all pending literature has been searched. No approved entry's human provenance rests on AI material. AI contributions and inherited human credits remain named separately. Pending rows have not passed the human-provenance test.

Since checkpoint 04, twenty additional SA12 source placements have been approved, using exact Grothendieck statements, SGA 1, Stacks and Mitsui passages with per-reader access limits. A further schemes-variant batch is recorded at its actual approval state in the census and evidence files. Exact variant equality is distinguished from shared labels or nearby statements. The terminology of SGA 1 IX.4.12 is corrected to Théorème in the later catalog, while frozen earlier wording remains traceable. Tanimoto's printed Theorem 3.2 and its proof have been read by root; that reading alone is not an additional whole-entry approval.

The earlier Hua origin correction remains effective: his named contributor/editor credit is preserved alongside the declared Claude Opus 5.5 proof authorship, while that AI mathematics is excluded from human provenance. No older frozen map was rewritten to conceal the correction.

## Completion and next work

There are zero complete chapters and zero printed statements. Neither requested tome edition has been built, because whole-volume human provenance remains incomplete. The unmodified completion checker output is retained in `records/TOME_DONE_CHECK.txt`; it rejects the incomplete state. No placeholder statement, label or page has been inserted to evade it. Pending work is not thereby labelled mathematically open.

Tome B remains unopened. The permanently excluded Mellin material remains excluded. The telegram folder was listed successfully at {last['checked_at']}; it was empty and the last incorporated message number is zero. Continue Tome A after the checkpoint, with the next actual hourly review at 04:49:12 UTC.
'''
(R/'REPORT.md').write_text(prefix+report)
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write(f'''\n## Checkpoint 05 continuation — {NOW.isoformat()}\n\nCurrent mathematical verdicts: {len(adj)} occurrences, with {counts['proved']} proved, {counts['known, cited']} known/cited, and {sum(v for k,v in counts.items() if k.startswith('false as stated'))} false as stated at their exact registered scopes. Human placements: {placed}, with tiers {json.dumps(tiers)}; {human['pending']} pending. The current strongest general proper fixed-boundary gate and its complete source-aware proof are unchanged. Its new isolated attempt remains partial, so the independent-main requirement remains unmet. Meromorphic, uniform-presentation and characteristic-zero main-proof reconstructions were accepted in this interval; these were already mathematically proved occurrences and are not counted as strict movement. {fibration_state}\n\nNo new hourly review is recorded here. The last review had movement and zero consecutive no-movement reviews; the next is due at 04:49:12 UTC. Zero chapters and printed statements. No additional inherited open question has been claimed settled. Telegram listing at {last['checked_at']} was empty; last incorporated message remains zero. The dated earlier all-row and question-group snapshots are retained alongside the current full inventory. Continue Tome A.\n''')
out=f'''# SERIES_BOOK_I checkpoint 05

INCOMPLETE. Continuation checkpoint prepared {NOW.isoformat()}; Tome A remains active and Tome B unopened. No chapter or statement is printed. The next actual hourly progress review is due at 04:49:12 UTC. This checkpoint is not a stopping point.

## Mathematical work and corrections

There are {len(adj)} exact checked occurrences: {counts['proved']} proved, {counts['known, cited']} known, cited, and {sum(v for k,v in counts.items() if k.startswith('false as stated'))} false as stated with counterexamples and corrected statements. New registry occurrences since checkpoint 04 are listed below. Five accepted strict main-proof groups cover twelve occurrence IDs; their frozen proofs, exposure histories, later comparisons and computational controls are included. The general proper fixed-boundary isolated attempt remains partial despite the separate accepted source-aware proof. The positive-characteristic isolated reconstruction awaits full root comparison.

{fibration_state}

The test for the corrected nonnormal claim is the connected étale double cover of a nodal rational curve, multiplied by a projective line. Its normalization has a zero generator bound; the target has nontrivial fundamental group. The source-aware referee gives an explicit étale affine algebra near the node. The correction preserves finite generation. SGA 1 IX.4.12 is a Théorème; its earlier misnaming is corrected in a later source record without changing the frozen record. No other input error is claimed in this period. The first three-hour review's two strict movements are not counted again.

## Human provenance test

Whole-entry tiers: **(a) {tiers['a']}; (b) {tiers['b']}; (c) {tiers['c']}; (d) {tiers['d']}**. Pending: **{human['pending']:,}**. Every approved occurrence has exact human source locators and reader/access limits in the census and its bound maps. There are no tier-(c) entries and therefore no tier-(c) searches to list. No assigned tier-(c) entry is stated in a human text held or opened; the test is vacuous, not an exhaustive search claim. No approved entry's human provenance rests on AI material. Pending entries have not passed the provenance test. No book writing has begun.

All 41 Alpöge declarations retain “L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026”, with their Lean filenames. No local Lean replay. AI contributions, including Hua's declared proof-producing model, remain credited separately. Mellin is permanently excluded.

The telegram folder was listed at {last['checked_at']} and contained no files. Last incorporated message number: zero. A source or full proof of the general positive-characteristic original-boundary finite-generation statement for an arbitrary normal proper scheme, independent of the supplied argument, would address the remaining isolated-main reconstruction gate; the already available Grothendieck statement alone does not reconstruct its argument. This request does not suspend work.

## Newly adjudicated occurrence IDs

| Exact row ID | Mathematical verdict |
|---|---|
'''
out+=''.join('| `'+x['row_id']+'` | '+x['mathematical_status']+' |\n' for x in delta)
if not delta:out+='| None at this snapshot | No unaccepted review promoted to a verdict |\n'
out+='\nThe full current inventory, reports, dated earlier reviews, proof records and receipts are included. No unchanged input books, scans, source-paper copies or prior checkpoint ZIPs are packaged. Continue the task after saving.\n'
(ROOT/'SERIES_BOOK_I_checkpoint_05_out.md').write_text(out)
print(json.dumps({'prepared_at':NOW.isoformat(),'math_rows':len(adj),'new_math_rows':len(delta),'human_tiers':tiers,'pending':human['pending'],'bound_files':len(bindings),'accepted_strict_groups':len(independent),'new_hourly_review':False},indent=2))
