"""Prepare the fifth scheduled checkpoint note without changing any decision."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import csv,json,hashlib

R=Path(__file__).resolve().parents[1]
W=R.parent
def rows(p):return list(csv.DictReader(p.open(),delimiter='\t'))
inventory=rows(R/'INVENTORY.tsv')
state=Counter(x['status'] for x in inventory)
status=rows(R/'records/STATEMENT_STATUS.tsv') if (R/'records/STATEMENT_STATUS.tsv').exists() else rows(R/'STATEMENT_STATUS.tsv')
tiers=Counter(x['access_tier'] for x in status)
changes=json.loads((R/'records/BASIS_ADMISSION_CHANGES.json').read_text())
conv=json.loads((W/'work_analysis/convolution_chains/SOURCE_STATUS_DECISIONS.json').read_text())
now=datetime.now(timezone.utc).isoformat()
note=R/'SERIES_BOOK_IV_checkpoint_05_out.md'
assert not note.exists()
body=rf"""# SERIES_BOOK_IV checkpoint 05 — outgoing note

Prepared {now}. Messages 001–004 remain incorporated. Messages 002 and 003 were reread after their modified timestamps changed; their sender corrected the date from 11 December to 10 December, with no change to the instructions. The current folder listing still contains messages 001–004 and the already received source packet.

## Actual integration since checkpoint 04

Chapter 4 was admitted at 01:21:40.601304 UTC with 26 formal statements and 81 new complete source-row decisions. The current inventory has {json.dumps(dict(state))}. Chapters 1–4 are integrated. Chapter 5 is being written and independently compared; its partial source is included, but it is not yet in either master PDF and is not counted as admitted.

The 81 newly decided rows are:

{', '.join(x['row_id'] for x in changes)}.

Their exact before/after statements, source scopes, statuses, proof labels and reasons are preserved in records/BASIS_ADMISSION_CHANGES.json. No prepared disposition is counted as decided. There are {len(status)} admitted formal status rows, {len(rows(R/'LIBRARY_LINKS.tsv'))} library links and {len(rows(R/'CHECK_EVENTS.tsv'))} check events.

## Corrections and proof checks since the previous note

The complete original cote 87 physical pages 38–39 were compared with their supplied text. The inherited topological interval control is now proved with exact maps: for a finite Poincaré homology sphere \(H\), the join with a triangular circle gives the lower-sphere poset, and removing or adjoining a fixed circle edge identifies the offending interval with the nonempty face poset of \(H\). Replacing one top element by two gives a whole order complex homeomorphic to a sphere while preserving the same interval. The opposite face-poset control and the triangle-circle dimension check are also written. The no-empty-bottom convention is essential and explicitly tested. The finite map program checked 166 complexes, 498 interval isomorphisms and 29,343 ordered pairs. Cannon's actual theorem and relevant proof sections were read. Full proof and source scope: work_analysis/incidence_order/TOPOLOGICAL_INTERVAL_CONTROL.md and records/sources/INCIDENCE_ROOT_TOPOLOGICAL_CONTROL.json. The affected broader rows, including IV-I-03825 and IV-D-00136, await Chapter 5's exact full-row dispositions.

The root's separate convolution reproof was frozen before opening the prepared proof. All 44 prepared formal items, 190 selected source rows, and 36 actual draft assertions behind integration records have now been compared. The frozen calculation checked 400 cyclic generator products, 3,048 orbit cases and 12,192 weighted profiles. The fresh post-comparison program reproduced the source's exact transposition pair in \(S_3\), the failed independent left translation, and square/cube witnesses at eleven composite cyclic orders.

The correction to the entrywise sorted-sum line in Madiman–Wang–Woo, arXiv:1710.00812v4, Lemma 6.9, is tested on the odd prime universe of size three: \((1,0,0)+(0,1,0)\) has second sorted coordinate one, but the sum of the separate second sorted coordinates is zero. Subadditivity of largest-\(k\) sums proves the lemma's stated conclusion and supports its inspected use. This local correction does not claim a whole-paper audit. Welch's printed pages 1–12 were read in text and images; the subgroup-ratio argument uses finite positive measures. The root also supplied a different direct integer proof by disjoint monotone paths, to retain beside the prime-reduction proof.

The exact source rows checked in this working convolution comparison are:

{', '.join(x['inventory_row_id'] for x in conv)}.

Their individual scopes and destination proofs are in work_analysis/convolution_chains/SOURCE_STATUS_DECISIONS.json; the separate root assessment and exposure boundary are in work_analysis/convolution_root_independent/POST_FREEZE_COMPARISON.md. They remain undecided in the authoritative inventory until chapter integration. These working comparisons are not counted as movement under message 002.

The conformal working packet now contains all 72 inherited formal statements and 20 additional complete arguments, with 1,199 source occurrences and 282 historical checks preserved. Its exact row crosswalk is still being completed. The connected nonorientable collar assertion is supported at the scope explicitly fixed by the library unit. The earlier fragment's unrecovered global connectedness convention is retained as a narrow source-scope question, beside the componentwise theorem and the original dated untouched-component check.

## Provenance census

For the 134 admitted formal statements, access tiers are: (a) {tiers.get('a',0)}, (b) {tiers.get('b',0)}, (c) {tiers.get('c',0)}, (d) {tiers.get('d',0)}; {tiers.get('definition',0)} formal definitions have the separate definition designation. There is no tier-(c) entry, hence no tier-(c) search list or held human text supporting one. No admitted statement's human provenance rests on AI material. AI contributions and historical checks remain separately credited. No human expert review is recorded.

## Sources or clarifications that would help

Please supply the exact permitted Hexagon locator for Hua's reflected four-point convolution example on \(\mathbb Z\), or the corresponding published text. The prepared bibliography points to his modern reading's repository; the task requires his Hexagon publications. The root opened hexagon:2611.00125v3: Section 63 treats orientation and Stokes maps, and no convolution-example locator has yet been established there. Hua's contribution credit and the complete calculation are retained; no unrelated published theorem is cited as its location.

The earlier requests remain useful: an accessible full Hinson GE2-function-ring source, and a sharper original field qualifier at cote 67 physical page 86. These requests do not suspend the work.

## Build and continuation

The current complete PDFs are the admitted four-chapter editions: 149 physical pages for the CC0 edition and 152 for the reader edition. Every page of each was actually viewed. Both final logs have no errors, undefined references/citations, missing characters or overfull boxes above two points; the maximum overfull is 1.36009 points. Every-page right-edge measurement has no violation above four points. Their exact PDF, log and visual-review receipts are included.

The unchanged structural checker still reports not complete: 5,530 empty or placeholder statement fields and 98 URL-heuristic matches, with the required results-library URL conflict recorded. Nothing in that checker was changed or concealed. All 7,034 rows remain present. The next formal hourly review is due at 02:19:03 UTC; the preceding review recorded movement and zero consecutive reviews without it. Work continues through Chapter 5 and the remaining inventory.
"""
note.write_text(body)
receipt={'prepared_at':now,'note_sha256':hashlib.sha256(note.read_bytes()).hexdigest(),
 'inventory_sha256':hashlib.sha256((R/'INVENTORY.tsv').read_bytes()).hexdigest(),
 'states':dict(state),'tiers':dict(tiers),'new_admitted_rows_since_checkpoint_04':len(changes),
 'admitted_chapters':4,'next_formal_review_due':'2026-12-11T02:19:03+00:00'}
p=R/'records/CHECKPOINT_05_PREPARATION.json'
assert not p.exists()
p.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
