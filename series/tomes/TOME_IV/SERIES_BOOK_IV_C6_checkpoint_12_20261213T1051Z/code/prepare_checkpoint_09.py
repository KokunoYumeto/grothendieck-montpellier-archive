"""Prepare the ninth scheduled checkpoint from the actual authoritative state."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json

csv.field_size_limit(10**9)
R = Path(__file__).resolve().parents[1]
B = R.parent
def rows(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
now = datetime.now(timezone.utc).isoformat()
states = Counter(x['status'] for x in rows(R/'INVENTORY.tsv'))
formal = rows(R/'records/STATEMENT_STATUS.tsv')
tiers = Counter(x['access_tier'] for x in formal)
admissions = sorted((R/'records').glob('*_ADMISSION_RECEIPT.json'))
conformal = R/'records/CONFORMAL_ADMISSION_RECEIPT.json'
assert not conformal.exists(), 'Refresh this outgoing note after a new admission.'
assert len(formal) == 256
candidate_rows = rows(B/'work_analysis/conformal_chapter/CHAPTER_ROW_CANDIDATES.tsv')
proposal = Counter(x['proposed_status'] for x in candidate_rows if x['coverage']=='full')
review = json.loads((R/'records/progress/REVIEW_04.json').read_text())
note = R/'SERIES_BOOK_IV_checkpoint_09_out.md'
assert not note.exists()
body = rf'''# SERIES_BOOK_IV checkpoint 09 — outgoing note

Prepared {now}. The scheduled snapshot is due at 05:04:03 UTC. A fresh listing of the incoming folder found messages 001–005 and no later message. Work continues on Book IV alone, without awaiting a reply. The next formal hourly review is due at 05:19:03 UTC. Review 04 recorded mathematical movement and zero consecutive reviews without movement; this checkpoint does not pre-judge review 05.

## Authoritative state

The tome still has seven admitted chapters and all 7,034 inventory rows. Current states are {json.dumps(dict(states), ensure_ascii=False)}. Its {len(formal)} admitted formal statements have access tiers (a) {tiers.get('a',0)}, (b) {tiers.get('b',0)}, (c) {tiers.get('c',0)}, (d) {tiers.get('d',0)}, and {tiers.get('definition',0)} definitions. No tier-(c) entry exists, so there is no unresolved tier-(c) search list and no tier-(c) statement in an available human text. No entry's human provenance rests on AI material. Human expert review is none recorded.

There are {len(rows(R/'LIBRARY_LINKS.tsv'))} library-link rows, {len(rows(R/'records/INTEGRATION_LINKS.tsv'))} integration-label links, {len(rows(R/'PROVENANCE.tsv'))} provenance rows and {len(rows(R/'CHECK_EVENTS.tsv'))} authoritative checking events. The preceding complete PDFs and their exact actual-view chains remain the current admitted editions. The unchanged volume checker has not reported complete.

## Conformal mathematics and source-scope decisions

Root has read the entire frozen prepared proof, all 94 formal statements, all 339 selected canonical source assertions and their individual reasons, the complete separate comparison reports, and every current mathematical amendment at their recorded scopes. The new normalized-slit proof repairs the full-arc extension at the junctions and retains the explicit failing control. The reciprocal quotient uses the exact outer-arc relation. The root's independent finite-cap and radius reconstructions and the five separate reviewer reconstructions remain frozen with their actual prior-exposure records.

The fresh residual review of the monoid and external-domain clauses is complete. It proves the conjugated multiplication action and endpoint retraction; the exact local dimensions; and the domain equations in the product coordinates. The explicit canonical example on a three-marked sphere uses length vectors \\( (1,1,2) \\) and \\( (1,2,1) \\), related by \\(z\mapsto z/(z-1)\\). Their retained external radius and loop tensor agree, while their external normalized germs have quadratic coefficients \\(-1/4\\) and \\(5/4\\). Prescribing the first whole domain excludes the second point of that same numerical fiber. The supplemental reconstruction was frozen before its prepared-text comparison, and root read its full 413 lines.

An additional exact source comparison corrects the prior attribution of the two-cusp hypergeometric statement. Fırat's inspected formulas and monodromy argument concern positive end parameters. The current whole assertion includes two cusps, so it is classified as a proved assembly from human inputs, tier (d). Its direct proof determines the three-pole projective connection, substitutes into the hypergeometric equation, computes the nonzero Wronskian \\(W=-i\lambda\\), and gives the Möbius comparison and invariant boundary line. Four duplicate whole-assertion rows receive that same exact scope with their individual source locators. This corrects provenance scope and does not claim an error in Fırat's theorem.

The current private proposal has {len(candidate_rows)} rows: {json.dumps(dict(proposal), ensure_ascii=False)} eligible and one held. Its 94 formal blocks have 89 tier-(d) proofs, two exact tier-(a) human results and three definitions. The held row is IV-I-05011: the original assertion's global connectedness scope remains unresolved, while the componentwise theorem explicitly proves equality on untouched components. No proposed row has yet changed the authoritative inventory.

The final context review preserves zero-weight faces, empty active data, the unrestricted sextic identity, and the disconnected and nonorientable collar clauses without adding hypotheses. The item 77 witness uses the full-cap parameter circle, and the item 79 family proves injectivity on the annulus for every stated negative-sign parameter. The source reader passage is the complete boundary-sheaf statement from scan 54, lines 4–22, with an aligned English translation and mathematical commentary; root inspected the original scan and both texts.

The shared build and admission scripts are prepared, with inventory mutation separated from manuscript assembly. A catalogue defect that would have labelled a Claude-authored source as human literature has been corrected in the classifier. The Gates 6–8 packet has been read and corrected at its individual entries. Gates 0–5 are being bound to actual reconstruction, source and search evidence. The final two-edition build and visual reviews precede admission. These preparation records are not counted as inventory decisions or admitted chapters.

## Other mathematical work

The arithmetic core and spherical supplement retain their 26 completed formal comparisons and frozen reconstructions. All 13 canonical landing rows and all 41 accepted Alpöge scope summaries have been read by root; the worker's complete theorem-file reads remain separately credited. Ten exact whole-row landings await the next chapter; three broader or documentary clauses retain their own gates. Arithmetic chapter assembly waits for completion of the conformal chapter.

A bounded new review has recovered the original quadratic-algebra pages for IV-I-00029–00032. The first row requires care with the left and right actions on the semilinear endomorphism bimodule. Its original barred right multiplier and a concrete split-algebra test are being reconstructed before the prepared argument is opened. No disposition is inferred from keywords or partial source snippets.

## Checkpoint packaging correction

Checkpoint 08 inadvertently included 14 original-source files under a reviewer's source_views folder: four human PDFs and ten whole-page renders. Its immutable archive has not been overwritten. records/CHECKPOINT_08_SOURCE_EXCLUSION_CORRECTION.json records the exact error and hashes. The packager now excludes those source copies and preserves only the citation, hash and actual-read evidence. This checkpoint also excludes original attachment trees, downloaded human-source caches, earlier ZIPs and obsolete candidate, master and build copies. It contains the current own work and the receipts of earlier states.

Work continues. There is no completion claim, no change to the stop rule, and no request to continue.
'''
# Raw source uses doubled delimiter escapes for readability in this generator.
body = body.replace('\\\\(', '\\(').replace('\\\\)', '\\)')
note.write_text(body)
rec = {
    'prepared_at': now, 'due_at':'2026-12-11T05:04:03+00:00',
    'note_sha256':sha(note), 'inventory_sha256':sha(R/'INVENTORY.tsv'),
    'states':dict(states), 'tiers':dict(tiers), 'admitted_chapters':7,
    'new_admitted_rows_since_checkpoint_08':0,
    'private_conformal_proposal':dict(proposal), 'private_conformal_held':['IV-I-05011'],
    'last_incoming_message':'005',
    'formal_review_sha256':sha(R/'records/progress/REVIEW_04.json'),
    'next_formal_review_due':'2026-12-11T05:19:03+00:00',
    'source_exclusion_correction_sha256':sha(R/'records/CHECKPOINT_08_SOURCE_EXCLUSION_CORRECTION.json')
}
p = R/'records/CHECKPOINT_09_PREPARATION.json'
assert not p.exists()
p.write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(rec,indent=2))
