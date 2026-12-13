"""Prepare the scheduled checkpoint 12 note from the actual current state."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv
import hashlib
import json

ROOT=Path(__file__).resolve().parents[2]
BOOK=ROOT/'TOME_IV'
now=datetime.now(timezone.utc)
due=datetime(2026,12,11,7,19,3,tzinfo=timezone.utc)
assert now>=due, 'Checkpoint 12 is not due yet.'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
inventory=read(BOOK/'INVENTORY.tsv')
formal=read(BOOK/'records/STATEMENT_STATUS.tsv')
states=dict(Counter(r['status'] for r in inventory))
tier_key=next(k for k in formal[0] if 'tier' in k.lower())
tiers=dict(Counter(r[tier_key] for r in formal))
counts={name:len(read(BOOK/name)) for name in ['PROVENANCE.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INTEGRATION_LINKS.tsv']}
assert len(inventory)==7034 and len(formal)==350
assert counts['CHECK_EVENTS.tsv']==951
review_path=BOOK/'records/progress/REVIEW_07.json'
review=json.loads(review_path.read_text())
assert review['decision']=='continue' and review['consecutive_reviews_without_movement']==0
checker_path=ROOT/'work_analysis/conformal_quote_followup/checker_live_checkpoint_12/CHECKER_RUN_RECEIPT.json'
checker=json.loads(checker_path.read_text())
assert checker['checker_unchanged'] and checker['quote_candidate_count']==77
poll_path=BOOK/'records/TELEGRAM_FOLDER_RECHECK_CHECKPOINT_12_FINAL.json'
poll=json.loads(poll_path.read_text())
assert poll['latest_message_observed']=='007' and poll['new_message_after_007'] is False
note=rf'''# SERIES_BOOK_IV checkpoint 12 — outgoing note

Prepared {now.isoformat()} for the scheduled 07:19:03 UTC snapshot. TOME_IV continues. Review 07 records eight actual undecided-row proof checks since Review 06, each matched to its exact event and full proof-check receipt; consecutive reviews without mathematical movement remain zero. Four of those checks are new since checkpoint 11. No compilation, source-credit edit, provenance amendment or packaging step is counted as mathematical movement. The next review is due at 08:19:03 UTC; the next checkpoint at 08:04:03 UTC.

## Current authoritative state

The inventory retains all 7,034 rows: {json.dumps(states)}. Eight chapters have been admitted. The 350 formal entries have tiers {json.dumps(tiers)}; tiers (b) and (c) have no entries. There are no tier-(c) searches or tier-(c) claims stated by an available human text to list. Human provenance rests on the inspected human sources and accepted human theorem statements. AI contributions retain their original identities, settings, run names and dates in their designated contribution records. No human expert review is recorded.

The current tables contain {counts['PROVENANCE.tsv']} provenance rows, {counts['CHECK_EVENTS.tsv']} checking events, {counts['LIBRARY_LINKS.tsv']} library links and {counts['records/INTEGRATION_LINKS.tsv']} integration links. The completed Chapter 8 current-page binding covers every current statement and context, its historical Gates and proof-check dates, all 672 library-link rows, and the complete visual chain for the 378-page CC0 edition and 381-page Reader edition. Those source and page-binding changes made no inventory promotion.

The original completion checker was rerun, unchanged, with the complete source overlay and current 951-event input. It reports 5,358 unfinished statement cells and 258 required result-link lines caught by its literal GitHub-URL check. Its 77 quotation candidates have the preserved individual reviews. The checker and required result links remain unchanged; the tome has not passed completion.

## New mathematical checks and corrections

The sealed cote 91 packet and actual root checks cover IV-I-00042–IV-I-00045. All four inventory rows remain undecided pending exact manuscript placement; their mathematical outcomes and remaining gates are individual.

- **IV-I-00042.** The compatible-lift functor is represented by \(J/\rho(\ker(i,\beta))\), with both inverse maps, uniqueness and flat base change proved. The complete field-valued diagram refutes the main-line separate-kernel formula \(R_1+R_2\). The original human margin already gives the combined maps; its further cokernel phrase remains ambiguous. The geometric reduction is retained as disclosed human input.
- **IV-I-00043.** The doubled-origin example satisfies every listed hypothesis and refutes the separation claim. The original has finitely many closed \(Z_i\), each flat and finitely presented over \(S\). The separated-target repair proves the closed diagonal by an exact relative-morphism construction. General scheme representability under the source conditions (a), (b), (c) remains the explicit gate. The typed letter's Matsumura and Murre credits are retained.
- **IV-I-00044.** The exact dimension set over a compatible target section is \(\{{\sum_i\ell_i d_i:d_i\in D_i(\bar y)\}}\), with Artinian lengths, all component choices and empty endpoints. The pure-dimension consequence is \(nd\). Three separate controls detect the reversed displayed formula, the failure of mere reversal for mixed dimensions, and the missing length weights in an unqualified point-sum reading. Grothendieck's original Artinian-factor argument is credited. A frozen notation error was repaired by the actual nilpotent quotient maps and reversed closed immersions, with the exact diff and original freeze preserved.
- **IV-I-00045.** The line with two doubled points has a section functor represented by four points, with explicit branch/gluing inverse maps for every test scheme. It gives \(n=2\), \(\nu=1\), contradicting the claimed \(n^\nu\) bound in the source's retained nonfinite finite-type domain. Separatedness proves evaluation injectivity. The retained zero-cardinality example still refutes the unqualified separated-only count; the proved full-domain bound is \(\max(1,n)^\nu\). Restriction to the split quadratic subscheme gives an explicit isomorphism of the four-point functors, with its different component count kept explicit.

Root read all 612 frozen proof lines, the exact corrected-map diff, the complete report and four verdicts, the admitted-scope comparisons, and the load-bearing original images and primary Stacks passages. Actual root check time was 07:07:37 UTC. The selected SA03 prepared proof bodies remain unavailable. Supplying the files behind SA03-K91-01–04 and the line-aligned cote-91 transcription would complete that comparison; work continues from the original scans.

## Chapter 9 and the recovered arithmetic rows

The private arithmetic chapter assembles all 17 core and nine spherical formal blocks with complete proofs and exact source/context bindings. The root has read the entire assembled mathematics and every declared formula/wording transport. The separate reviewer read the complete frozen chapter and checked its preserved source and contribution history. The original 39-page private preview has complete actual-view coverage, with exact pixel reuse for unchanged pages. An additive candidate amendment is being finalized; no Chapter 9 authority row or master file has been admitted at this snapshot.

The amendment preserves all 26 formal statements and proofs. It adds the bounded source context supporting IV-I-01402, corrects the cubic's source-credit wording in the metadata, and puts chapter-scoped roles and inherited AI-credit clauses in the required provenance fields. All old freezes, actual dates and exact deltas are retained. A preadmission audit also found a current-assembly identity string inherited from a helper; exact current-field correction is required before admission, while every inherited writer/check identity remains unchanged. The earlier 13 canonical records, 90 auxiliary occurrences, 17 inherited events and six related-history objects remain intact.

IV-I-01399 has an approved ordinary documentary placement: the six originally named pages and the additional Version I page were viewed. Version I is on physical page 15, archival folio 14; Version II is on physical page 32, folio 31. The catalogue dates other named Notes and supplies no date for the spherical-map calculation.

The source-recovery report treats physical pages 4, 6 and 11 in full, with adjoining-page and notation searches recorded. The exact canonical IV-I-01402 statement consists of missing definitions on the named cancelled fragments plus the live quotient identity. Both are supported by the original views and complete quotient proof, so its additive candidate disposition is known, cited. The separate scalar shorthand \(\beta=0\), \(\alpha=\pm1\) retains its unresolved intended antecedents. The explicit augmentation with \(\alpha=2\), \(\beta=1\) and zero named positive-index elements proves that the visible equations alone do not force those scalar conclusions.

IV-I-02319's broader identification request remains held. The recovery proves the legible product rearrangements, exact transposition and graph maps with their inverses, and a finite power-set control with successive cardinalities \(4,4,1,1,2\). The intended coefficient algebra, basis/degree/operator data, recursion endpoint, power object and ambient category remain unidentified. The source report and exact clause verdicts locate each remaining item; they do not claim that no antecedent exists elsewhere in the archive. Further antecedent pages defining those symbols would move this request.

The decisive arithmetic inputs retain full credit to L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026, with the exact Lean filenames and predicates at every application. The existing audit covers the 41 supplied statements. No Lean execution or inspection of withheld main proofs is claimed.

## Telegrams and continuation

Messages 001–007 have been taken in. Message 007 corrects the wording on Toën's closing slide and supersedes message 006's transcription of that quotation. The printed book already paraphrases the passage and attributes the letter's reported year to Toën, so it required no prose replacement. The intake records preserve that the exact primary letter date and page remain unverified. This run claims no new video-frame inspection from reading that telegram. The incoming folder was listed again for this checkpoint; no message above 007 was present.

The next private research pass treats the exact canonical rows IV-I-00046–IV-I-00049 from cote 91. It is research and proof checking while Chapter 9 is finalized; no later chapter is being written.

The ZIP contains all current own deliverables, proofs, records and working packets. Original inputs, human source files and page images, the transcript, prior ZIPs, and superseded complete candidate/build copies are excluded. Exact source hashes, differences and actual review receipts remain. GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV.
'''
out=BOOK/'SERIES_BOOK_IV_checkpoint_12_out.md'
assert not out.exists()
out.write_text(note)
receipt={
 'prepared_at':now.isoformat(),'due_at':due.isoformat(),'note_sha256':sha(out),
 'inventory_sha256':sha(BOOK/'INVENTORY.tsv'),'states':states,'tiers':tiers,'table_counts':counts,
 'admitted_chapters':8,'new_inventory_dispositions_since_checkpoint_11':0,
 'actual_new_root_undecided_row_checks_since_checkpoint_11':4,
 'actual_new_root_undecided_row_checks_since_review_06':8,
 'last_incoming_message':'007','incoming_poll_sha256':sha(poll_path),
 'formal_review_sha256':sha(review_path),'next_formal_review_due':'2026-12-11T08:19:03+00:00',
 'next_checkpoint_due':'2026-12-11T08:04:03+00:00',
 'checker_receipt_sha256':sha(checker_path),'packager_sha256':sha(BOOK/'code/package_checkpoint.py')
}
(BOOK/'records/CHECKPOINT_12_PREPARATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
