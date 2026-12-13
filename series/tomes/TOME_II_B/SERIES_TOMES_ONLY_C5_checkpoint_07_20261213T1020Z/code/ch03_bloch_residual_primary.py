#!/usr/bin/env python3
"""Record bounded primary openings made by the root before this script.

This records source verification and an exact character-pullback control;
it is not a new independent proof of the surface theorem.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT.parent
OUT = ROOT / "records/CH03_BLOCH_RESIDUAL_PRIMARY_ROOT_CONTINUATION.json"
BIB = ROOT / "records/CH03_BLOCH_RESIDUAL_REFERENCES_PROPOSED.bib"
BLIND = ROOT / "records/CH03_BLIND_SURFACE_FINAL_ROOT_READ.json"
assert not any(p.exists() for p in (OUT, BIB, BLIND))

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

sources = [
    dict(key="CH03-HuybrechtsK3Lectures2016",
         path="tmp_sources/ch03_huybrechts_K3Global.pdf",
         sha256="59da72d5807fd05d08ce28ceaf30a030cfc7e52b92e27778d824ac86cb1dd287",
         url="https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf",
         opened_pages=[9,10,11,12,23,24,25,143,144],
         inputs=[
             {"locator":"Chapter 1, sections 2.1--2.2, pp. 9--11", "claim":"Hodge index for a general smooth complete surface: signature (1,rho-1) and the negative-definite orthogonal complement of a positive class.", "scope":"The general-surface statement precedes the K3 specialization."},
             {"locator":"Chapter 2, Theorem 1.8, p. 25", "claim":"Kodaira--Ramanujam vanishing for K_X tensor a big and nef line bundle on a smooth projective characteristic-zero surface.", "scope":"The use here is the ample case; the theorem is cited, not re-proved."},
             {"locator":"Chapter 8, Theorem 1.2, p. 144; general-surface setup p. 143", "claim":"A line bundle on a smooth projective surface is ample exactly when its square and all its curve intersections are positive.", "scope":"The statement is for general smooth projective surfaces, not just K3 surfaces."}]),
    dict(key="CH03-Demailly2012",
         path="tmp_sources/ch03_demailly2012.pdf",
         sha256="d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1",
         url="https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf",
         opened_pages=[333,334],
         inputs=[{"locator":"Chapter VII, Corollaries 2.3 and 2.5; Definition 3.1; Theorems 3.3 and 3.5, pp. 333--334", "claim":"Positive-bundle Akizuki--Nakano vanishing, with the displayed local proof, and Grauert--Riemenschneider vanishing with its displayed proof.", "scope":"Additional bounded verification; the surface draft uses the exact Huybrechts Kodaira locator instead. Antecedent proofs were not all reopened."}]),
    dict(key="CH03-EdidinGraham1996",
         path="tmp_sources/ch03_edidin_graham9508001v2.pdf",
         sha256="ca72ffd7a41b79ca07ec7cd819fbd4c1e55bb55a1fb4b43ae38f41b7a33d9155",
         url="https://arxiv.org/pdf/alg-geom/9508001v2",
         opened_pages=[1,2,3,4,5],
         inputs=[{"locator":"Section 2, Definition 1, p. 3; section 3, Propositions 1--2, p. 5", "claim":"Mixed-space equivariant Chow groups; for a split torus the rational coefficient ring is the symmetric algebra of the character lattice; a trivial action gives A_*(X) tensor R_T.", "scope":"Proposition 2's complete short proof was read. For G_m this gives CH^*(X)[t], with no negative powers before localization. This does not supply virtual localization."}])
]
for source in sources:
    path = WORK / source["path"]
    assert sha(path) == source["sha256"]
    source["bytes"] = path.stat().st_size
    source["opened_by"] = "/root"
    source["status"] = "verified at the exact bounded scope"

# A morphism f:G_m -> G_m^2, t |-> (t,1), has character pullback
# Z^2 -> Z, (a,b) |-> a. This is obtained from the character definition.
def pull_character(character):
    assert len(character) == 2
    return character[0]
positive = {
    "first_coordinate_character": pull_character((1,0)) == 1,
    "second_coordinate_character": pull_character((0,1)) == 0,
    "additivity": all(pull_character((a+c,b+d)) == pull_character((a,b)) + pull_character((c,d)) for a in range(-2,3) for b in range(-2,3) for c in range(-2,3) for d in range(-2,3)),
    "kernel_is_nontrivial_so_no_inverse": pull_character((0,1)) == pull_character((0,0)),
}
negative = {
    "wrong_second_character_is_detected": 1 != pull_character((0,1)),
    "wrong_invertibility_is_detected": (0,1) != (0,0) and pull_character((0,1)) == pull_character((0,0)),
}
assert all(positive.values()) and all(negative.values())
now = datetime.now(timezone.utc).isoformat()
record = {
    "at_utc":now, "actor":"/root; TOME_II_B",
    "model":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
    "human_check":False, "sources":sources,
    "correction":{
        "source":"Edidin--Graham alg-geom/9508001v2, p. 5, paragraph immediately after Proposition 2",
        "printed":"For f:T -> S, the symmetric-algebra arrow is printed Sym(T-hat) -> Sym(S-hat).",
        "corrected":"The arrow is Sym(S-hat) -> Sym(T-hat), in the direction of character pullback.",
        "reason":"The character arrow immediately before it and the R_S -> R_T arrow immediately after it already have the correct direction.",
        "visual_check":"The root viewed the complete rendered p. 5 after text extraction; the reversed display is visible in the PDF, not an extraction artifact.",
        "image_outside_deliverable":"tmp_sources/ch03_edidin_graham_page_review/ch03_edidin_graham9508001v2_p5.png",
        "positive_controls":positive, "negative_controls":negative,
        "mathematical_effect":"A local typographical reversal; Proposition 2 and its use for a trivial torus action are unchanged. No claim about a later published version."},
    "boundary":"Additional source openings and applicability checks only. The global surface theorem is not admitted by this receipt."
}
OUT.write_text(json.dumps(record,indent=2,ensure_ascii=False)+"\n")
BIB.write_text(r'''@misc{CH03-EdidinGraham1996,
 author={Edidin, Dan and Graham, William},
 title={Localization in equivariant intersection theory and the {Bott} residue formula},
 year={1996},
 eprint={alg-geom/9508001v2}, archivePrefix={arXiv},
 url={https://arxiv.org/abs/alg-geom/9508001v2},
 note={Verified: version 2, 3 December 1996, pp. 1--5 opened. Section 2 Definition 1 p. 3 and Section 3 Propositions 1--2 p. 5, including the complete short proof of Proposition 2. Page 5 also visually checked: the symmetric-character-ring arrow following Proposition 2 is reversed, whereas the adjacent character pullback and coefficient-ring arrow have the correct direction. This bounded correction does not change Proposition 2. No verification of a later published version is asserted.}
}
''')
attempt = ROOT / "records/derivations/ch03_blind_surface_final_first_attempt.md"
exposure = ROOT / "records/derivations/ch03_blind_surface_final_exposure_receipt_2026-12-05.json"
assert sha(attempt) == "86871f7c1764b23f300ba1e93ee76e274a4b76de13436ec82f7ff60400d2346c"
assert sha(exposure) == "ebd7edebe743ec5904a1739e9f287fc37a2ab58031a900cc134c39374e25dcd6"
BLIND.write_text(json.dumps({
    "at_utc":now,"actor":"/root; TOME_II_B",
    "model":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
    "attempt_sha256":sha(attempt),"exposure_receipt_sha256":sha(exposure),
    "read_scope":"All 725 lines read in bounded ranges 1--240, 241--500, 501--725; the earlier oversized combined display was truncated and was not treated as a complete reading.",
    "outcome":"The main integral degree theorem and Albanese theorem were not independently re-proved. Their sufficient residual gates were accurately isolated; the integral upgrade and failed-route controls are separate valid deductions conditional on the listed classical inputs.",
    "bibliography_correction":"The frozen recalled Bloch--Kas--Lieberman item gives the wrong volume and page range. The opened primary is Compositio Mathematica 33(2), beginning p. 135. The frozen note explicitly calls its bibliography unverified; it is preserved unchanged and supplies no citation authority.",
    "later_task":"A separate local universality statement was supplied after this freeze, with no candidate proof. Any resulting reconstruction is a later statement-led lemma check, not a retroactive statement-only reproof of the main theorem.",
    "admission":False,"human_check":False
},indent=2,ensure_ascii=False)+"\n")
print(json.dumps({"receipt":str(OUT),"sha256":sha(OUT),"positive_controls":len(positive),"negative_controls":len(negative),"blind_read_record":str(BLIND)},indent=2))
