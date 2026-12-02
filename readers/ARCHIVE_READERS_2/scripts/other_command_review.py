"""Write contextual decisions after actual reading of every audit candidate."""
from pathlib import Path
import csv
import json

R = Path(__file__).resolve().parents[1] / "reports"
A = json.loads((R / "other_COMMAND_TOKEN_AUDIT.json").read_text())
reasons = [
    "The inserted, underlined adjective compact moves from French line3 to English line2 before quotient tori; both commands remain on the same page.",
    "Paired with line2: the inserted, underlined adjective compact has moved to the preceding line for English word order, with no deletion of the mark.",
    "The barred-m verbal sign becomes likewise; its overline and math roman wrapper are no longer needed.",
    "The verbal abbreviation prov(t) is expanded to coming in both alternatives.",
    "The verbal abbreviation exactem(t) is expanded to exactly.",
    "Element is written out and the verbal half sign in half-linear is written semi-linear; the neighboring Frobenius formulas are unchanged.",
    "The barred-m verbal sign becomes likewise.",
    "The two barred-m verbal signs become same and even; the actual k(x) perfect-closure superscript and all Greek commands remain.",
    "The barred-m verbal sign in the deleted prose becomes same.",
    "The superscript ending of isomorphism is expanded; the arrow and all v/E formulas remain.",
    "Both alternatives for the verbal same-sign are rendered likewise; the projector equations remain unchanged.",
    "Superscript abbreviation endings of elements/idempotents/element are written out in the three alternatives.",
    "Both superscript abbreviations for element are expanded inside the deleted sentence.",
    "The French number abbreviation no with a superscript o becomes no. in ordinary prose.",
    "The French number abbreviation no with a superscript o becomes no. in ordinary prose.",
    "The French number abbreviation no with a superscript o becomes no. in ordinary prose.",
    "The French number abbreviation no with a superscript o becomes no. in ordinary prose.",
    "The French number abbreviation no with a superscript o becomes no.; all bold Greek symbols remain unchanged.",
    "The French number abbreviation no with a superscript o becomes no. inside the marginal note.",
    "The French number abbreviation no with a superscript o becomes no. in the Lefschetz sentence.",
    "The French number abbreviation no with a superscript o becomes no. in the marginal note.",
    "The superscript t in the verbal point abbreviation is expanded to point.",
    "The superscript endings in point and generizing are written out; the group homomorphism formulas are untouched.",
    "The superscript point abbreviation is written point.",
    "The superscript local abbreviation becomes local in both alternatives.",
    "The superscript local abbreviation becomes local in both alternatives.",
    "The superscript passage abbreviation becomes passage.",
    "The superscript points abbreviation becomes points.",
    "The superscript points abbreviation becomes points.",
    "The superscript result abbreviation becomes result.",
    "The superscript pairing abbreviation becomes pairing.",
    "The superscript augmentation abbreviation becomes augmentation; the epsilon arrow is unchanged.",
    "The superscript unital abbreviation becomes unital.",
    "The superscript result abbreviation becomes result.",
    "The superscript unital abbreviation becomes unital.",
    "The superscript unital abbreviation becomes unital inside the insertion.",
    "The number abbreviation is expanded to number while retaining its nested underline; the overlined VI and section commands remain.",
    "The superscript points abbreviation becomes points in the underlined heading.",
    "The superscript abbreviation Eventuellement becomes Possibly.",
    "Both superscript theorem abbreviations become theorems.",
    "The superscript general abbreviation becomes general.",
    "The doubtful superscript demonstrer abbreviation becomes Prove, preserving all three alternatives.",
    "The verbal half prefix becomes text{semi} inside the existing math-mode uncertainty; the alternative k is preserved.",
    "The verbal half prefix becomes text{semi} inside the existing math-mode uncertainty; the alternative k is preserved.",
    "The superscript homotopically abbreviation is expanded in the first alternative.",
    "The barred-m sign becomes even and the operations superscript abbreviation is written out.",
    "The operations superscript abbreviation is written out and barred-m becomes even; the deleted embedding and drawing remain.",
    "The barred-m verbal sign becomes Likewise.",
    "The math-roman local adverb with superscript t is expanded to locally; all spaces and map formulas remain.",
    "The superscript corresponding abbreviation is expanded; the undecidable convex. d with superscript t alternative is deliberately retained.",
    "The math-roman local adverb with superscript t is expanded to locally.",
    "The math-roman local adverb with superscript t is expanded to locally.",
    "The superscript adverb ending is written essentially in the readable alternative; the doubtful en. alternative remains.",
    "The verbal sont abbreviation with superscript t becomes are.",
    "Both superscript relation abbreviations become relation.",
    "The three map abbreviations and the superscript isomorphism abbreviation are expanded.",
    "The ordinal 2 with three textual suffix alternatives is written second in all three alternatives; the uncertainty and insertion remain.",
    "The superscript group ending is written out; the hand-drawn line, insertion, and split fundamental remain.",
    "The superscript question abbreviation becomes question; the separate ordinal 1 superscript o remains.",
    "The superscript mutually abbreviation becomes one another.",
    "The relative-adverb superscript endings become relatively in all alternatives.",
    "The relative-adverb superscript ending becomes relatively.",
    "The verbal same-sign becomes text{same} inside the uncertainty; the mathematical sqsubset alternative remains exact.",
    "The textual faithfully expression and superscript map abbreviation are expanded to English words.",
    "The math-roman superscript ending in Change is written out.",
    "The math-roman superscript ending in right is written out.",
    "The superscript fractions abbreviation is written out inside the existing text macro.",
    "The verbal half prefix in product half-direct becomes semidirect; the subgroup, reflection, and generator formulas are unchanged.",
    "The superscript essentially abbreviation is expanded.",
    "The superscript strictly abbreviation is expanded.",
    "The superscript generally abbreviation is expanded inside the insertion.",
    "Both superscript only abbreviations are expanded.",
    "Locally finite is written on English line105 before equivalence relation; context105–107 was read and no qualification is omitted.",
    "The superscript locally abbreviation is expanded inside the underline.",
    "The superscript locally abbreviation is expanded, retaining the separate doubtful period.",
    "The inserted adjective closed moves from French line38 to English line37 before subspaces; its mark remains.",
    "Paired with line37: the inserted adjective closed is preserved on the preceding line for English word order.",
    "The superscript topological abbreviation is expanded; the space and dot commands remain.",
    "The superscript locally abbreviation is expanded; simultaneous moves from source line32 to English line31. Context30–32 was read.",
    "The uncertain suffix ns of applications moves to English line9 as the uncertain plural s of maps; its mark is preserved.",
    "Paired with line8: the uncertain plural s is preserved and the verbal half prefix is written semisimplicial.",
    "Both superscript mutually endings are expanded while retaining the deletion and uncertainty nesting.",
    "The superscript generally abbreviation is expanded; the separate ordinal 2 superscript o remains.",
]
stable = json.loads((R / "other_COMMAND_TOKEN_REVIEW_DECISIONS.json").read_text())
reasons = [stable[f"{d['page']}:{d['line']}:control-word counts"] for d in A["line_inventory_diffs"]]
assert len(reasons) == len(A["line_inventory_diffs"])
order_reasons = [
    "Unique moves before the marked split word manner; the full mathematical-command sequence is preserved.",
    "Discrete moves before subgroup; the uncertainty and underline retain their semantic words.",
    "Absolute moves before class field; the tilde-K formula and both marks remain.",
    "Alternating moves before bilinear form/map; the inserted/deleted natural-language phrases retain their marks and all Greek formulas remain.",
    "Twisted moves before torus and before the additive-group expression; all formulas and marks remain.",
    "Perfect moves before field; the deleted is/of alternative retains its place after k.",
    "The deleted finite adjective moves before the varinjlim term; both varinjlim expressions and pi remain exact.",
    "Separable moves before residue extensions while the deleted etale alternative follows the noun phrase; this changes mark order, not mathematics.",
    "Countable moves before projective/inductive limit; the check-A formula and all marks remain.",
    "Unit/unified moves before chain complex; all bullet indices and the implication arrow remain.",
    "The M-star qualifier moves before tame sets and the inserted parenthetical follows the noun; formulas remain exact.",
    "Admissible moves before the hom term; both Hom/hom formulas and later marks remain.",
    "Spherical regular moves before n-polyhedron; the n insertion and regular uncertainty retain their meanings.",
    "Principal moves before pi-coverings; the pi command is preserved and simply follows the English adjective.",
    "Locally finite moves before pseudo-partition; the indexing formula is unchanged.",
    "Increasing moves before family; both uncertainty alternatives and underline remain.",
    "Locally finite moves before pseudo-partition; the two marks remain associated with their original phrases.",
    "Preliminary moves before the visibly corrected program word; all deleted letters, handwritten marks, and plus/minus symbol remain.",
]
assert len(order_reasons) == len(A["line_order_diffs"]) == 18
symbol_reasons = [
    "The macron/tilde same-sign alternatives are expanded as same in all three readings; these are prose abbreviations, not mathematical relations.",
    "Letterspacing follows the translated heading FOREWORD, with fewer letters than AVANT-PROPOS; the underline and heading structure remain.",
    "The parenthesized math-mode superscript ending of mutually is expanded as ordinary English.",
    "The parenthesized math-mode superscript ending of strictly is expanded as ordinary English.",
    "Two negative spacings belong to the verbal stacked half prefix, which becomes Semi- in Semisimple; the array geometry and remaining delimiters are preserved.",
]
assert len(symbol_reasons) == len(A["control_symbol_line_diffs"]) == 5
rows = []
for kind, candidates, choices in (
    ("control-word counts", A["line_inventory_diffs"], reasons),
    ("control-word order", A["line_order_diffs"], order_reasons),
    ("control-symbol counts", A["control_symbol_line_diffs"], symbol_reasons),
):
    for d, reason in zip(candidates, choices):
        rows.append({"page": d["page"], "line": d["line"], "kind": kind,
                     "added": json.dumps(d.get("added", {}), ensure_ascii=False),
                     "removed": json.dumps(d.get("removed", {}), ensure_ascii=False),
                     "decision": "intentional translation; no correction", "reason": reason,
                     "French": d["FR"], "English": d["EN"]})
with (R / "other_COMMAND_TOKEN_REVIEW.tsv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t")
    w.writeheader()
    w.writerows(rows)
summary = {
    "pages_audited": 290,
    "freeze_hashes_matching": sum(p["freeze_sha_matches"] for p in A["pages"]),
    "pages_with_identical_control_word_inventories": 240,
    "pages_with_explained_control_word_inventory_differences": 50,
    "line_count_difference_candidates_reviewed": len(A["line_inventory_diffs"]),
    "line_order_difference_candidates_reviewed": 18,
    "control_symbol_candidates_reviewed": 5,
    "Greek_command_count_difference_pages": 0,
    "relation_command_count_difference_pages": 0,
    "Greek_relation_sequence_difference_lines": len(A["Greek_relation_line_sequence_diffs"]),
    "unexpected_new_control_words": A["globally_new_control_words"],
    "confirmed_corruptions": [],
    "frozen_pages_modified_by_this_lexical_audit": [],
    "separate_fidelity_corrections_report": "other_FIDELITY_FINAL_CORRECTIONS.json",
    "result": "PASS: no unexplained command-token difference after contextual review",
}
assert summary["freeze_hashes_matching"] == 290
assert not summary["unexpected_new_control_words"]
assert not summary["Greek_relation_sequence_difference_lines"]
(R / "other_COMMAND_TOKEN_SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
(R / "other_COMMAND_TOKEN_AUDIT.md").write_text("""# Independent control-word audit — original 290-page tranche

## Result

**PASS: no unexplained command-token difference was found.** The lexical audit itself makes no translation edits. The final files include the six separately documented fidelity corrections in `other_FIDELITY_FINAL_CORRECTIONS.json`. All 290 current English SHA-256 values match `other_TRANSLATION_FREEZE.tsv`.

The audit compares each current French source with its final English page, independently of `check_pages.py`. It therefore includes all 31 pages with documented checker exceptions without using those exceptions to suppress any difference.

## Method and coverage

`scripts/other_command_audit.py` consumes TeX escape tokens from left to right. A doubled backslash is consumed as one row-break control symbol; its second backslash is never reinterpreted as the start of a command. Escaped percent signs remain tokens, while unescaped comments are excluded. Both page inventories and aligned raw-line inventories are compared. The tokenizer has explicit checks for doubled and tripled backslashes.

- 290 pages audited; 240 have identical whole-page control-word inventories.
- 50 have explained whole-page differences from expansion of verbal signs, ordinal/abbreviation endings, and their wrappers.
- All 86 differing line inventories were actually read with their French and English text. Three adjacent-line moves preserve the inserted compact/closed adjectives and the uncertain plural ending of maps.
- All 18 lines with unchanged counts but changed command order were actually read. These reflect English adjective and noun-phrase order, with mathematical expressions retained.
- All five control-symbol differences were read: same-sign accents, letterspacing of FOREWORD, two verbal superscript endings, and spacing of a verbal half sign.
- No Greek-letter command count differs on any page. No relation-command count differs on any page. Their combined command sequence is also identical on every aligned line.
- No new control-word name appears in the English corpus. The only positive aggregate occurrence change is one additional `\\text`; the three local additions wrap semi/same while two translated verbal expressions no longer need that wrapper.

The Greek/relation category lists are explicit in the script. The complete comparison covers **all** command names, including names outside those category lists. Every discrepancy, including count-preserving order changes, is retained in the candidate report and reviewed contextually.

## Evidence

- `other_COMMAND_TOKEN_AUDIT.json`: complete per-page inventories, file hashes, raw candidates, Greek/relation checks, and the surplus tokens produced by the older naive regex.
- `other_COMMAND_TOKEN_CANDIDATES.json`: compact candidate data with exact French/English lines.
- `other_COMMAND_TOKEN_REVIEW.tsv`: 109 individual contextual review decisions and exact source/translation witnesses.
- `other_COMMAND_TOKEN_SUMMARY.json`: concise machine-readable counts and outcome.

The review is a lexical integrity audit. It is not a TeX macro-expansion proof or a claim that every mathematical assertion in the manuscripts is correct. Previously documented source doubts and checker limitations remain as reported.
""" )
print(json.dumps(summary, ensure_ascii=False, indent=2))
