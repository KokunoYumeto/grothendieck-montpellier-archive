"""Record the current state for the scheduled eleventh checkpoint."""
from pathlib import Path
from datetime import datetime, timezone
import collections
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / 'TOME_IV'
now = datetime.now(timezone.utc).isoformat()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: list(csv.DictReader(p.open(), delimiter='\t'))
inventory = read(BOOK / 'INVENTORY.tsv')
formal = read(BOOK / 'records/STATEMENT_STATUS.tsv')
states = dict(collections.Counter(r['status'] for r in inventory))
tier_key = next(k for k in formal[0] if 'tier' in k.lower())
tiers = dict(collections.Counter(r[tier_key] for r in formal))
counts = {name: len(read(BOOK / name)) for name in [
    'PROVENANCE.tsv', 'CHECK_EVENTS.tsv', 'LIBRARY_LINKS.tsv',
    'records/INTEGRATION_LINKS.tsv']}
review = json.loads((BOOK / 'records/progress/REVIEW_06.json').read_text())
assert len(inventory) == 7034 and len(formal) == 350
assert counts['CHECK_EVENTS.tsv'] == 947
poll = {
    'observed_at_utc': '2026-12-11T06:31:54+00:00',
    'folder_id': '1lNvjwqQ8ACPEACzzfwH6Iw0Zu8qAWbjR',
    'operation': 'Direct-child metadata search, trashed=false, topn=100',
    'observed_message_numbers': ['001', '002', '003', '004', '005', '006'],
    'observed_additional_folder': 'SERIES_BOOK_IV_in_006',
    'latest_message_id': '19ftT6TWwvHTta7WOPVTCGRt7_o2jYfPr',
    'new_message_after_006': False,
    'scope': 'Actual folder listing; no absent message is inferred from a filename search elsewhere.'
}
(BOOK / 'records/TELEGRAM_FOLDER_RECHECK_CHECKPOINT_11.json').write_text(
    json.dumps(poll, indent=2) + '\n')
note = rf'''# SERIES_BOOK_IV checkpoint 11 — outgoing note

Prepared {now} for the scheduled snapshot at 2026-12-11 06:34:03 UTC. Work continues on TOME_IV. The next formal hourly review is due at 07:19:03 UTC. Review 06 recorded the Chapter 8 admission and four actual undecided-row proof checks; its count of consecutive reviews without mathematical movement is zero. Four further actual row checks have been recorded since that review. Builds, credit work, quotation decisions and this checkpoint receive no mathematical-movement credit.

## Authoritative state and provenance census

All 7,034 inventory rows remain. Their states are {json.dumps(states)}. Eight chapters have historical admission transactions. The 350 admitted formal statements have access tiers {json.dumps(tiers)}. Tiers (b) and (c) have zero entries; there are no tier-(c) searches to list, and no tier-(c) entry is stated in a human text held or opened by this run. No entry's human provenance rests on AI material. AI contributions retain their named model, setting, run and original dates in the designated contribution fields. Human expert review is none recorded.

Current tables contain {counts['PROVENANCE.tsv']} provenance rows, {counts['CHECK_EVENTS.tsv']} checking events, {counts['LIBRARY_LINKS.tsv']} library links and {counts['records/INTEGRATION_LINKS.tsv']} integration-label links. The original Chapter 8 admission receipt and all earlier writer/check histories are preserved. No status was promoted by the subsequent prose or source-credit changes.

## Exact proof checks completed since checkpoint 10

IV-I-00029–IV-I-00032 each received an actual root proof check at 05:58:02 UTC. The 427-line independent derivation, exact source comparisons and four individual outcomes are retained. The semilinear control uses the split quadratic algebra and the factor swap, and gives the actual evaluation-at-one map to the scalar-coordinate formula. The quadratic product proof works over every commutative base ring; the origin-change calculation never cancels a factor of four; the tensor-trace calculation retains its characteristic-two control and the adjacent étale hypotheses. These rows remain undecided in the inventory until their exact chapter placement is completed.

IV-I-00033–IV-I-00036 each received an actual root proof check at 06:26:34 UTC. The frozen 441-line independent proof, every individual verdict and post-comparison map are retained. The following corrections and controls are proved there, with the original source statements kept separately.

- IV-I-00033: over \(k=\mathbb F_2(t)\), the quadratic norm construction gives \(\operatorname{{Spec}} k[a,b]/(ta^2-1)\). The explicit action and its inverse prove the torsor assertion after the finite faithfully flat extension \(k[\sqrt t]/k\); the separability and valuation argument excludes an étale point. This tests both the original margin's fpqc wording and the prepared fppf wording without identifying the two topologies. The positive quadratic étale case has its complete split calculation and descent proof. The extension of structure group to \(\mu_4\) is given by its actual quotient map and is checked on points.
- IV-I-00034: the closed-subscheme hypothesis makes each component \(\operatorname{{Spec}}(k/I_j)\); transitivity identifies all the ideals, and injectivity of \(k\to\Gamma(Y,\mathcal O_Y)\) forces the common ideal to vanish. The missing-closedness control is \(D(2)\subset\operatorname{{Spec}}\mathbb Z\). The wrong-target control is the closed point \(\operatorname{{Spec}}\mathbb F_2\). Empty and infinite component sets and nilpotents are treated explicitly.
- IV-I-00035: the pushout relation gives \(\mu(i_1\otimes i_2)=\chi j\). In splitting coordinates the projection is \(\pi p(\eta,\zeta)=\chi\zeta+(b_1\otimes b_2)\eta\). The prepared sweep report omits \(\chi\) on the first term; the original source has it. The transported change of coordinates is \((\eta,\zeta)\mapsto(\eta,\zeta-U\eta)\), with the full cocycle computed without division. The controls \(\chi=3\) and \(\chi=0\) distinguish the claimed coefficients.
- IV-I-00036: the descended bilinear map is constructed from \(B=\lambda_1\pi_1\otimes f_2+\lambda_2f_1\otimes\pi_2-\chi f_1\otimes f_2\), with \(B|_K=\lambda_1\lambda_2\rho\). It satisfies \(Fj=\lambda_1\lambda_2\) and \(F\mu(i_1\otimes i_2)=\chi\lambda_1\lambda_2\). The alternative coefficient \(2-\chi\) fails the stated controls. The comparison with the later quadratic construction is an explicit module/extension isomorphism carrying the trace, with its inverse; no unconstructed algebra structure is asserted.

The last four rows also retain undecided inventory states pending placement. Their checks count in Review 07. No repeated event was added for the later LaTeX formatting repair of verdict metadata.

## Chapter 8 and the current complete builds

The quotation follow-up was applied as a guarded, exact transaction: 30 prose passages rewritten, 33 residual overlap candidates decided individually, source credit added at the exact 39 affected contribution records, and 104 printed statement cells refreshed without a status change. The full 77-candidate current table has matching individual review decisions. Original mathematical check dates, writer history, result identifiers, labels and the protected mathematical tokens are preserved by the recorded diffs and hashes.

Incoming messages 001–006 have been taken in. Message 006's historical request is now integrated in the opening and Chapters 1 and 3, using the bounded Toën lecture transcript passages and the exact Esquisse pages actually read. No audio/video read is claimed. The original transcript is excluded from the checkpoint. The incoming folder was listed again at 06:31:54 UTC and contained no message numbered above 006.

The coordinated current builds contain 378 CC0 pages and 381 Reader pages. The logs show no LaTeX error, undefined reference/citation or missing glyph, and the maximum overfull box is 1.36009 pt. The geometric page measurements find no unexplained line end more than 4 pt outside the text block. The Reader's known question marks and microtype warning scopes retain their exact comparisons; changed raw log line numbers are not called byte identity.

The Reader's actual new-page views and exact prior-pixel chain cover all 381 pages. Root has actually viewed current CC0 physical pages 2–129, the separate worker has actually viewed pages 194–378, and page 1 has exact prior-pixel identity. The remaining CC0 pages 130–193 are being viewed by that worker. Final whole-edition page binding is still pending when this note is prepared. Chapter 9 manuscript writing remains held until that current binding is complete.

The unchanged completion checker was rerun against the current 947-event input. It still reports 5,358 unfinished statement cells and 258 required result-link lines triggering its literal GitHub-URL heuristic. The 77 quotation candidates are individually reviewed. The checker and the required links remain unchanged; these outstanding findings are not hidden.

## Arithmetic preparation and active source work

The 17-formal arithmetic core and nine-formal spherical supplement have complete frozen proofs and independent comparisons. Root has read all 26 statement-level gate drafts and their 16 exact narrow amendments. Complete human-source mappings and inherited-credit bindings now preserve the 13 canonical rows, 17 original events, six related-history objects and 90 auxiliary occurrences. Ten canonical rows have full proof/citation scope, while the other three retain their individual holds. These are preparation records, not a claim that Chapter 9 is printed or admitted.

The height step proves the exact Gauss-norm/product-formula identity \(\log M(F)=\deg(F)h(\alpha)\) for a primitive minimal polynomial, and obtains the finite coefficient bound. The source comparison locates an omitted positive-part sign in one intermediate display of Goel–Lunia–Ray; \(\alpha=1/2\) is the explicit control. The identity used in the chapter has its own full proof. Rohde's cyclic-cover theorem is matched by \(u=1/(x-2)\), \(Y=uy/c\), \(c^5=-2\), which sends \(y^5=x(1-x)\) to \(Y^5=u^3(u+1/2)(u+1)\). The inverse is printed in the working proof. The separate Fourier-basis display supplies the missing imaginary unit in Rohde's printed eigenvector expression. Newly downloaded human source pages were personally read by the gate worker; root's review of the worker's maps and receipts does not claim new root views of those PDFs.

L. Alpöge and an anonymous collaborator, statements at https://alpo.ge/statements_only, 7 Dec 2026, retain full credit with the exact Lean filename at each use. The 41 accepted theorem statements retain their recorded read scopes. No execution of the proof assistant or inspection of withheld main proofs is claimed.

Active independent work now treats IV-I-00042–IV-I-00045 at cote 91: compatible lifts of relations, separatedness under restriction of scalars, geometric-fibre dimensions, and the exact section-count bound. Original scans are being read to determine the hypotheses before any conclusion is frozen. The SA03 prepared report bodies and cote-91 transcription are absent from the inspected uploaded ZIP contents; no absence of mathematical results is inferred. Supplying the files behind SA03-K91-01–04 and the line-aligned cote-91 pages would sharpen that comparison. Work proceeds from the original source without waiting.

## Contents and continuation

The checkpoint contains all current own deliverables and working packets, with exact changes, hashes and actual review receipts. Supplied originals, downloaded human sources, whole-page source renders, the unpublished transcript, earlier ZIPs and obsolete complete candidate/build copies are excluded. The newer exclusion rules have an exact diff against checkpoint 10. The full current proofs, current manuscripts, current builds and original historical receipts remain.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV. Work continues under the unchanged completion and hourly-progress rules.
'''
out = BOOK / 'SERIES_BOOK_IV_checkpoint_11_out.md'
assert not out.exists()
out.write_text(note)
receipt = {
    'prepared_at': now, 'due_at': '2026-12-11T06:34:03+00:00',
    'note_sha256': sha(out), 'inventory_sha256': sha(BOOK / 'INVENTORY.tsv'),
    'states': states, 'tiers': tiers, 'table_counts': counts,
    'admitted_chapters': 8, 'new_inventory_dispositions_since_checkpoint_10': 0,
    'actual_new_root_undecided_row_checks_since_checkpoint_10': 8,
    'actual_new_root_undecided_row_checks_since_review_06': 4,
    'last_incoming_message': '006',
    'formal_review_sha256': sha(BOOK / 'records/progress/REVIEW_06.json'),
    'next_formal_review_due': '2026-12-11T07:19:03+00:00',
    'packager_sha256': sha(BOOK / 'code/package_checkpoint.py')
}
(BOOK / 'records/CHECKPOINT_11_PREPARATION.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
