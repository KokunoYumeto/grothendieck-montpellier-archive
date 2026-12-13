#!/usr/bin/env python3
"""Prepare the exact checkpoint09 outgoing note from current verified state."""
import datetime,hashlib,json
from pathlib import Path
from zoneinfo import ZoneInfo
B=Path(__file__).resolve().parents[1];P=B.parent;W=P.parent
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
now=datetime.datetime.now(datetime.timezone.utc)
s=read(P/'CONTINUATION_STATE.json');c=read(P/'records/C4_ACTIVE_WORK/CLOCK.json')
assert s['new_mathematical_admissions']==38 and s['accepted_pdf_pair']=='C4_PRODUCTION11'
assert c['last_checkpoint_number']==8 and c['next_checkpoint_number']==9
g=read(B/'records/C4_ACTIVE_GATE/PRE_CHECKPOINT09.json');assert g['final_line']=='not complete: 7 problems'
i=read(P/'records/C4_ACTIVE_WORK/PRE_CHECKPOINT09_INCOMING_COMPARISON.json');assert i['status']=='UNCHANGED'
r1=B/'records/C4_PRODUCTION12_R1';pause=read(r1/'PAUSE_STATE.json');assert pause.get('paused') is True
n=B/'records/C4_NILPOTENT_INFLATIONS';u=B/'records/C4_SMALL_SUMSETS'
assert sha(n/'SOURCE_REVIEW/NILPOTENT_INFLATIONS_PRINTABLE.tex')=='6f7480178ec1dc56cfdd72c2a6a86d5a5c2b5096efa9f6e4952a9b4f2b1f8873'
assert sha(n/'GENERATOR_REVIEW/audit.md')=='3623b535fb6e9942e650ecaa10b0f2f7c89d66060ad3fb611f67364066c7a286'
assert not (n/'ADMISSION.json').exists() and not (u/'ADMISSION.json').exists()
smallseal=u/'FIRST/SEAL.json'
smallstatus=('A separate statement-only FIRST is sealed; exact sealed record SHA256 '+sha(smallseal)+'. Comparison/admission remains a later gate.' if smallseal.exists() else 'The separate statement-only FIRST is in progress at note preparation. Its latest coherent work is retained; no independent-proof completion or admission is claimed.')
counts=s['counts']
note=f'''# SERIES_BOOK_VI_C4 checkpoint09 — outgoing message

{ATTR}

Prepared {now.isoformat()} ({now.astimezone(ZoneInfo('Europe/Berlin')).isoformat()} Europe/Berlin), for the fixed scheduled boundary 2026-12-13T02:32:55+00:00. This is an INCOMPLETE continuation checkpoint, not a final deliverable and not an authorization to stop. Tome VI.B remains active; Tome VI.A remains unopened.

## Actual mathematical movement since checkpoint08

Three original inventory statements were admitted with complete printed proofs and all required independent/source-exposed comparisons:

| Original | Result | Stable label | Original Library |
|---|---|---|---|
| B-01117 | Nilpotent ideal with regular quotient: surviving local groups and good-prime local finiteness | thm:finmon-nilpotent-ideal-regular-quotient | 592.290 |
| B-01107 | The corresponding category consolidation consequence, including proper idempotents and empty categories | cor:finmon-category-regular-nilpotent-scope | 592.395 |
| B-01121 | Finite total homology of derived balancing over a regular pointed monoid at good primes, for arbitrary module spectra | lem:finmon-regular-balanced-finiteness | 592.125 |

The first two were admitted at02:02:12UTC, with admission SHA256 8474ec84a98a5d6ed8c4ec109fc0ac361b5c0298285cd1bd45a2c759275fd59c. The third was admitted at02:18:58UTC, with admission SHA256 14161b752e767d2e33ab966d6c398d33d4996a8f7c0c14148db572ad0a4d8246. Exact full proofs, statements, exposure histories, sealed FIRSTs, full comparisons, separate audits, actual controls, root reviews and all central diffs are retained in their target records. These are actual decisions, not restored-work or packaging counts.

Current source totals are {counts['determinate']} determinate, {counts['open_or_partial']} open/partial, and {counts['pending']} pending of4623 originals; {s['new_mathematical_admissions']} originals have been newly admitted in this continuation. There are {counts['numbered']} numbered statements plus3 nonnumbered discussions, {counts['statement_status_rows']} registered status rows and529 Library rows. The source contains6595 total inventory rows,1609 undecided rows and29 open/partial rows overall. The existing70 source findings remain; no new published-source-error finding is asserted here.

## Proof work ready for continuation

B-01118 / E:FINMON:E:nilpotent-inflations / Library592.123 has its complete528-line printable proof, SHA256 6f7480178ec1dc56cfdd72c2a6a86d5a5c2b5096efa9f6e4952a9b4f2b1f8873. The statement-only FIRST sealed02:08:05UTC, full post-seal comparison, root reconstruction sealed01:59:24UTC, and separate full successor audit sealed02:29:14UTC are preserved. The successor's full audit SHA256 is3623b535fb6e9942e650ecaa10b0f2f7c89d66060ad3fb611f67364066c7a286. Root has read the entire candidate, entire FIRST, complete comparison, full successor audit, entire FIRST control program and lossless full output, and has actually replayed that copied algorithm with only descriptive/reader metadata changes. Replay output SHA2560dc61390d0c4541dd7479393f2b26067b01a7e58b84f9472aa5337b3af6a89b3; all mathematical fields agree. No independent implementation is claimed for that replay.

This proof supplies both the full sphere-module/two-augmentation-fiber calculation and a separate specialization of the already admitted free-group-bar theorem. It proves the exact double suspension, correct wedge multiplicity, actual finite CW quotient detection in every degree, all local groups trivial, every-prime Steenrod local finiteness, and the suspended-projective-space obstruction. The nonbasepoint zero-cell, zero-only nilpotent semigroup and singleton index sets are included. Admission is deliberately held until the current frozen production has completed and been promoted; it is not yet counted as decision39.

B-01178 / E:FINMON:lem:C-small-sumset / Library592.29 is the next new proof target. Root's source-exposed complete reconstruction was sealed02:27:45UTC, proof SHA25684fe1a5723c414831c9b1dac39a18ed1da40646b018b959f050d7905d6a4e577. It proves the general lower bound and the exact three-by-three equality classification, including the order construction and singleton boundaries. Its fresh controls checked3969 subset pairs,225 normalized-triple pairs, rank-two examples and an actually rejected cyclic-torsion counterexample. These finite checks corroborate the analytical proof. {smallstatus}

## Corrections and failed checks since the preceding note

The separate B-01121 audit detected one terminology error in its matrix-unit control: the ideal of zero and the four matrix units is the minimal nonzero ideal, since the singleton zero is also an ideal. V2 inserts exactly the word “nonzero”; all previous proof and seal files remain untouched. The final corrected proof and root audit are bound in its READY and admission records. This is a correction to current exposition, not a newly adjudicated error in a human source.

The original B-01118 root control paragraph over-attributed enumeration of all M-power sequences to its first program. That program actually checked N-powers and M local groups. A separate program executed02:04:27UTC and sealed02:05:20UTC supplies the missing M-power enumeration. The correction is explicitly disclosed without changing or backdating the original proof/program/output/seal. The all-degree aperiodicity proof did not depend on the bounded enumeration. Both full comparisons record the exact distinction.

The first P12 production exposed one8.57945pt overfull line on printed page920, physical leaf1007, in the category regular-quotient proof after settled equation numbering. The actual failed page was rendered and viewed. Its PDF, image, complete diagnostics and frozen source remain in this checkpoint. The authorized source repair inserts one blank line before the sentence beginning “Equation”; no word, formula or label was changed. The prior mathematical candidate and admission remain preserved, and a separate layout-correction receipt binds the canonical change.

## Accepted edition and coherent production state

P11 remains the accepted pair, promoted01:52:18UTC after actual ordinary/reader visual inspection and every gate. The ordinary PDF has2283 pages and SHA256af725a39c2037fd77077fb43930e137d88cc0412d244586007ee4672c9d2671a; the reader PDF has2310 pages and SHA256701cb7ee486a21758f5f0b5a3e6ef264321abdd5ac6f241961633835c3fb8fb1. It contains the first35 new originals and526 compiled Library mappings. The current three added statements have exact Library identities but await their matching compiled page numbers. P11 is not claimed to match the present38-admission source.

P12_R1 is the replacement build against acceptedP11, with the same38-admission scope, the exact three new formal labels6.67–6.69 and529 total Library rows. Its261-file frozen source differs from failedP12 only by the authorized paragraph break; FROZEN SHA256906bcc437195ddebe2b0173482e6fecb2407f708d4146763c3cbf909216383bf. It has acknowledged a coherent pause for this snapshot. Its actual pause record is retained at records/C4_PRODUCTION12_R1/PAUSE_STATE.json (SHA256{sha(r1/'PAUSE_STATE.json')}). Resume the saved builder after the snapshot; finish both editions, logs, complete mappings, required actual images, quality gate and promotion. Do not admit B-01118 while this source remains frozen.

## Unchanged completion gate and progress review

The original untouched tome_done.py, SHA256a964047a15ab522d9b5de68186a9377635655e86dce2393943379d49ad540645, actually ran at02:29:29–02:29:42UTC. It printed exactly `not complete: 7 problems`:1609 rows lack each of statement/place/status/checks/credited_to,1606 lack reason, and the three latest Library rows await pages. Exit status zero is not completion. The complete command/stdout/stderr/scope receipt is records/C4_ACTIVE_GATE/PRE_CHECKPOINT09.json. No gate was weakened or replaced.

Formal Review04 was recorded01:49:31UTC, with five genuine original decisions since Review03 and zero consecutive no-movement reviews. The next fixed review is02:47:55UTC. There are already three subsequent decisions for that comparison. The original two-consecutive-formal-reviews-without-qualifying-movement rule remains unchanged; restoration, builds, packaging and uploads are not mathematical movement. Neither a checkpoint nor this note ends work. No general unrestricted finite-monoid realization gate has been closed by these consequences.

## Incoming messages and what would help

All three configured incoming/source folders were freshly listed and fully compared with checkpoint08 before this snapshot:106,15 and20 entries,141 total, no pagination, no additions, removals or metadata changes. No new incoming message has been taken in since the previous checkpoint. Exact raw responses and comparison are under records/C4_ACTIVE_WORK/PRE_CHECKPOINT09_REMOTE.json and PRE_CHECKPOINT09_INCOMING_COMPARISON.json at the project level. Earlier accepted incoming instructions remain in force.

For pending exact-census claims, a complete machine-readable multiplication-table census with its original generating and exclusion certificate, provenance and exact claimed size cutoff would provide the missing finite evidence. For any unresolved source-dependent claim, supply its exact full statement/proof pages or original program/input/output bundle under the named inventory identity. Such a request does not suspend work; the present proof and inventory continuation proceeds without an answer.

## Full checkpoint, retention and resumption

The checkpoint is the complete verified C3-base plus current C4-work union, streamed as one ZIP in consecutive parts of at most95MiB. It is not a sparse overlay, summary, selected-proof bundle or nested checkpoint. The complete immutable base has SHA256fc4e583099328eb50bb39893f8c6511db968c375cad6b481f0e5f26d59322b82. Input archives and runtime/cache material are excluded. The parts, whole archive and every member CRC are verified before saving; the external transport manifest records actual final sizes and hashes.

Checkpoint08 is fully saved and verified in Drive and the durable file store; its existing Space page was updated after a fresh complete sharing snapshot showed only the owner. The initial automatic-review denial and the new ownership/authorization evidence are preserved, followed by successful exact readback. Its whole archive SHA256 isaf3c42203bb98f793e87fd9d30d07fbecbceb415097d7444f87c571de6fca14c. No broader sharing or audience change was made. Its COMPLETE receipt is110e3d671728ef3955c4bbdd1ce505578e14a9038ff49ba0f58588a1b0529224.

Only exact previously saved superseded media are omitted. New for this checkpoint:50 P9 media members are recoverable from completecheckpoint07, and two failedP10 media members from completecheckpoint08, with exact member hashes, actual CRC verification and verified remote locators. All377 P9 and309 P10 nonmedia records remain. All P11 media stay here because its completed root review/promotion followed checkpoint08freeze, and all failedP12/currentP12_R1 media stay here. Existing older exact-member omission receipts remain in force. No earlier saved checkpoint was overwritten or deleted.

Redundant external scratch snapshots04 and05 were removed only after full retained-part/whole/member CRC+SHA+manifest and saved-locator guards. Every transport file and the immutable input and active project remain. CP06 was not reclaimed: the current actual space estimate did not require it. Resource measurements and exact receipts are retained. The canonical packager SHA256 isfde9b6bf00264df335b8d201121e960d2a94c206d258e121762d6ca0dd3e8b9c.

Resume from this complete archive and its exact referenced earlier-media checkpoints, finish the paused P12_R1 build, promote only after all required actual checks, admit the fully reviewed nilpotent-inflation proof, complete the separate small-sumset FIRST/comparison, and keep working through the original inventory. Continue fixed45-minute checkpoints and hourly formal reviews; next checkpoint10 is03:17:55UTC. Never treat this outgoing message or a successful save as completion.
'''
target=P/'SERIES_BOOK_VI_C4_checkpoint_09_out.md'
assert not target.exists()
target.write_text(note)
print(json.dumps({'path':str(target),'bytes':target.stat().st_size,'sha256':sha(target),'at_utc':now.isoformat(),'status':'Prepared from actual current38-admission and paused production state.'},indent=2))
