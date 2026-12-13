"""Write the independent gate record, only for the inspected flags chapter."""
import csv
import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOW = datetime.now(timezone.utc).isoformat(timespec="seconds")
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode"
chapter = (ROOT / "chapters/01_flags.tex").read_text()
sha = hashlib.sha256(chapter.encode()).hexdigest()

# label, verdict, personally inspected input, attacked step, nearest work
data = [
("def:flags-filtration", "definition checked",
 "Grothendieck, cote 76, scans 36--38; the supplied English transcription was read at these pages.",
 "Compared finite fibers, attachment quotient, recursive boundary filtration, open-stratum coverings and the boundaryless manifold clause. Empty nonincident sheets and repeated incidences remain allowed.",
 "Brisson 1993, section 3, pp. 393--395: the explicit inclusion uses each embedded closed cell as its normalization. No identification of all repeated-incidence objects with embedded-cell decompositions is asserted."),
("lem:flags-chambers", "proof checked",
 "Vince 1983, section 2, pp. 3--4, and Theorems 3.1--3.3 with proofs, pp. 7--8; Voevodsky 1990, section 2.0; Hatcher 2002, Appendix pp. 534--535.",
 "Derived the full equivalence relation from positive coordinates. Closedness gives Hausdorffness, preserved coordinates give closed-chamber embeddings, and barycentric chains of actual faces give the subdivision. The two-dart negative control detects erasure of distinct actual faces.",
 "Vince's earlier colored-graph quotient agrees by the identity on simplex coordinates on each connected free colored-action component: complementary-color paths are exactly the quotient orbits. Voevodsky gives orbit faces and Hatcher the subdivision. The general lemma also allows fixed involutions, so no extension of Vince's graph definition is silently asserted."),
("lem:flags-sheet", "independent re-proof checked",
 "Grothendieck, scans 36--38, supplies normalized finite boundary maps; Hatcher Theorem 1.38, p. 67, supplies the connected-cover application.",
 "The connected cluster-set and closed-graph derivation was frozen before proof comparison. Boundary half-balls, dimension zero, reverse extension and uniqueness were checked separately. Finiteness of both maps is used for the two directions.",
 "Searches for finite-to-one boundary extension and closed-ball sheet extension found no inspected human proof of this exact compound assertion. Elementary compactness and covering inputs are credited; no novelty or absence theorem is claimed."),
("lem:flags-parameter", "independent re-proof checked",
 "Grothendieck, scans 37--40, gives the isotopy question. The extension proof uses the preceding compactness argument.",
 "Joint continuity follows from connected product half-balls, including interval endpoints. The inverse family follows from a compact continuous bijection; continuity of interior inverses is not presupposed.",
 "The nearest inspected cellwise isotopy argument is Bonk--Meyer Lemma 5.11(iii), pp. 142--144 of the 2016 author version. This parameter lemma supplies the lift for repeated normalized incidences."),
("lem:flags-coordinates", "independent re-proof checked",
 "Voevodsky, sections 3.5--3.6; Hatcher Appendix p. 535; Alexander 1923, pp. 406--407; Bonk--Meyer Lemma 5.11(ii), pp. 142--144.",
 "Transport target coordinates by the unique closed-sheet lift. At every smaller incidence the competing maps extend the same open sheet; uniqueness proves equality. Radial extension of the prescribed boundary homeomorphism gives the normalized ball coordinate.",
 "Brisson Theorem 2, pp. 409--412, and Bonk--Meyer Lemma 5.11(ii) reconstruct embedded-cell cases. Using those closed cells as normalizations identifies their flags with this construction. The printed induction also handles repeated boundary occurrences."),
("lem:flags-residues", "independent re-proof checked",
 "Hatcher Theorem 3.26, p. 236, supplies the mod-two fundamental class; local homology supplies the link groups.",
 "Top cycles have constant coefficients across adjacent facets, so their dimension counts facet-adjacency components. Vertex-star adjacency and paths in the connected one-skeleton give the pseudomanifold case. Boolean interval moves and link moves join flags with a fixed partial flag. Zero-dimensional links were checked separately.",
 "Vince Theorems 3.1--3.3 identify residues with partial-flag completion sets under his nondegeneracy and residual-connectivity conditions; their proofs were read. Voevodsky sections 3.3--3.6 give the flag-action setting. The present homological proof supplies the exact normal residue connectivity used here."),
("prop:flags-cascade", "independent re-proof checked",
 "Grothendieck, scan 40, Theorem 3; Voevodsky, sections 2.0 and 3.5--3.6.",
 "Higher changes preserve truncated incidences, and connected residues connect all completions. Normalized boundary homeomorphisms give the lower internal-orbit bijections, including repeated incidences.",
 "Grothendieck states the higher-generator quotient formula. The chapter's maps identify Brisson's regular embedded-cell and Voevodsky's reconstruction cases within this formula."),
("lem:flags-manifold", "imported inputs and both deductions checked",
 "Edwards 1980, section 8, pp. 118--119; Putman, Theorem 5.1, pp. 15--16; Morgan--Tian 2007, Corollary 0.2(a), p. 6 and footnote p. 5. Freedman 1982, Corollary 1.3' (Siebenmann), pp. 367--368; Hatcher Corollary 4.33, pp. 367--368.",
 "Necessity places a punctured coordinate ball between conical stars. In dimension four, link-of-link tests first give closed surface links, then actual closed three-manifold vertex links. Perelman identifies the latter. The alternative proper-homotopy product and selected-end compactification were checked independently.",
 "Edwards states the criterion outside dimension four. The dimension-four conclusion follows by the printed local deductions from the named human inputs. The Freedman route gives the open-cone chart without deriving a homeomorphism of its three-dimensional link through that route."),
("thm:flags-recognition", "independent re-proof checked",
 "Grothendieck, scan 43; Voevodsky section 2.0; Cardoze--Miller--Phillips Definition 3, p. 6, Theorem 3, pp. 9--10; Edwards section 8 and the dimension-four inputs.",
 "Attacked the full sufficiency induction. Internal quotients inherit sphere boundaries by equivariant bijections; the commuting residual square transfers every lower residual test. A fixed generator would give a one-sided chamber facet and incorrect local homology. The recursive boundary filtration, finite fibers, coverings and exact flag recovery follow. Suspended-sphere and suspended-torus controls test the ambient condition.",
 "Vince's quotient and nondegenerate incidence correspondence, Brisson Theorem 2, and Cardoze--Miller--Phillips Theorem 3 cover the explicitly identified chamber, embedded-cell and orthogonality pieces. No inspected human source found in the recorded searches states the whole finite normalized-ball three-test recognition theorem. The earlier AI theorem remains its source, without a new priority claim."),
("prop:flags-orthogonality", "two-route algebraic proof checked",
 "Cardoze--Miller--Phillips 2006, Definition 3, author p. 6, and Theorem 3 with proof, pp. 9--10.",
 "Checked direct injectivity from the orbit intersection and the reverse induction through higher quotient subgroups using adjacent tests. Root's enumeration compares the tests; the independent simplex-based program evaluates literal residual maps before comparing orthogonality.",
 "The displayed orbit-intersection equation is the human orthogonality axiom. The chapter proves its equivalence with the residual-map and adjacent-test presentations."),
("ex:flags-two-darts", "examples and exact failures checked",
 "Alayrangues--Daragon--Lachaud--Lienhardt 2008, section 2.4, pp. 8--9 and Figure 14 caption, p. 16. The separate dihedral calculation preserves its original AI-record credit.",
 "Doubling the triangle gives a sphere, but the lower quotient is a singleton. The boundary-sphere and residue failures are computed. The regular dihedral action also satisfies every independent-product freeness test; its higher subgroup is the whole group, so its lower quotient again has one point.",
 "The two-dart chamber sphere is a human example. Its normalized-boundary and orthogonality failures are the precise use here. The stronger dihedral calculation is not attributed to those human authors."),
("lem:flags-isotopy", "independent re-proof checked",
 "Alexander 1923, pp. 406--407, full argument; Bonk--Meyer Lemma 5.11(ii)--(iii), pp. 142--144 of the 30 December 2016 author version, full proof; Grothendieck scans 37--40.",
 "Normalized lifts agree on each lower incidence by unique extension. Lift the skeletal boundary isotopy jointly continuously, extend it radially, then use the relative Alexander deformation. The endpoint displacement bound and gluing to higher balls were checked.",
 "Bonk--Meyer proves realization and isotopy for isomorphic embedded-cell decompositions of a two-sphere. The printed normalization inclusion identifies that case exactly; the present induction handles the repeated-incidence and higher-dimensional scope."),
("thm:flags-cascades", "independent re-proof checked",
 "Grothendieck, scans 39--42, Theorem 2 and proposed cone inverse; Alexander pp. 406--407; Bonk--Meyer Lemma 5.11(ii)--(iii).",
 "Cone each internal-orbit bijection and verify every lower incidence. For two maps with the same cascade, the cellwise inverse composite extends and glues to the unique flag-fixing factor. The parameter lemma proves constancy of the cascade along any admissible isotopy. The polygon control tests necessity of orbit bijectivity.",
 "The embedded two-sphere isomorphism case maps exactly to Bonk--Meyer through the stated normalization inclusion. No inspected human source located in the recorded searches covers the full noninjective admissible-map assertion. The earlier AI Theorem E remains credited."),
("lem:flags-sides", "independent re-proof checked",
 "Grothendieck, scans 38--39; Cardoze--Miller--Phillips Definition 3, p. 6.",
 "Distinct image halves give a neighborhood homeomorphism; coincident halves omit the other target half. A top internal-orbit bijection descends to normalized lower occurrences, and the two residual bijections identify those with global lower flags. Circle folds test the side condition.",
 "The two-incidence switch is Grothendieck's construction. The half-ball map and quotient diagram give the exact morphism restriction used by the equivalence."),
("thm:flags-equivalence", "independent re-proof checked",
 "Grothendieck, scan 39, Theorem 1 and scan 43; Voevodsky section 2.5; Alexander; Bonk--Meyer Lemma 5.11; Jones--Singerman exact passages for the comparison.",
 "Checked object reconstruction, lower-orbit propagation, map realization, flag-fixing isotopy, composition and naturality in the isotopy category. Composing with a filtration-preserving homeomorphism preserves the restricted property. Fold and polygon controls each test an omitted morphism requirement.",
 "Voevodsky has a fully faithful covering-space construction and Bonk--Meyer the identified embedded-sphere isomorphism case. The printed functors establish the comparison at their stated scopes. The earlier AI Theorem C is not recast as a human result."),
("prop:flags-fold", "explicit counterexample checked",
 "Grothendieck, scans 37--39, gives the admissible-map and full-flag assertions being tested.",
 "The six-step walk closes, maps every open edge homeomorphically to an open edge, has finite fibers, and folds at the two listed vertices. At a fold the two local incidences have the same image, so the top generator fails to commute. Root enumerated all closed six-step walks in the stated control.",
 "This is an exact counterexample to the unrestricted morphism assertion. Source, target, map and failed commutation are printed; no broader categorical separation is inferred."),
("prop:flags-polygon", "explicit counterexample checked",
 "Grothendieck, scan 39; Hatcher section 2.2, p. 134, degree properties, and Example 2.32, p. 137.",
 "Modulo-index reduction commutes with every displayed generator. Top-orbit cardinalities and boundary winding degree both obstruct a normalized disk homeomorphism. The frozen re-proof and root's six finite polygon controls agree.",
 "The obstruction uses the classical degree invariant through the explicit boundary map. It proves the exact orbit-bijectivity restriction needed here."),
("prop:flags-darts", "primary-source correction checked",
 "Jones--Singerman 1978, section 2 p. 279, Corollary 3.2 and proof pp. 282--283, Proposition 5.5 p. 293; all independently read in the author's uploaded full text. Alexander pp. 406--407.",
 "The disk-supported polar twist is a nonidentity orientation-preserving surface homeomorphism, fixes every dart, and satisfies their literal morphism definition. It and the identity have the same dart permutation. Its scalar-parameter deformation fixes the darts throughout.",
 "Corollary 3.2 already describes the dart-fixing kernel. The calculation corrects the particular equivalence functor in Proposition 5.5 with its literal morphisms; it does not assert that no other categorical comparison exists."),
("lem:flags-suspension", "independent derivation compared and checked",
 "Hatcher Theorem 3.26, p. 236, and local homology supply normal link connectivity. Root's statement-only derivation was frozen before comparison with the supplied lemma proof.",
 "Checked the complete non-PL input scope. The suspension has two facets above each ridge. Link adjacency follows from top mod-two cycles and is preserved by suspension; partial-flag completion fibers give injectivity of the barycentric chamber map. The punctured-cone obstruction works in every stated dimension.",
 "This is the exact suspension lemma from the earlier AI recognition paper, proved from the credited elementary manifold and chamber constructions. No unproved assertion about all arbitrary pseudomanifolds is substituted."),
("thm:flags-algorithm", "independent decision reduction checked",
 "Thompson 1994, Theorem 1 p. 613 and outline pp. 613--614; Novikov's result in Volodin--Kuznetsov--Fomenko 1974, section 10 pp. 169--171, Lemmas 1--2, scans visually read; Morgan--Tian Corollary 0.2(a).",
 "The frozen derivation verifies every low-dimensional manifold promise before sphere recognition. In the negative range the effective handle construction supplies finite PL triangulations; suspension flags recover the suspension. Nontrivial fundamental group persists between conical neighborhoods and cannot factor through a punctured manifold ball.",
 "The positive input is Rubinstein--Thompson; the negative effective family is Novikov's. The exact flag reduction is the earlier AI theorem, independently rederived. The finite torus control is not an undecidability certificate, and no fifth-dimensional decision theorem is claimed."),
("q:flags-five", "question and boundary of the proved method checked",
 "Grothendieck, scan 43; Joswig--Lofano--Lutz--Tsuruga 2022, Introduction pp. 503--504, primary publisher PDF.",
 "The remaining tests involve four-dimensional normalized boundary spheres and vertex-link simple connectivity. The proved positive procedure stops before these tests, and the proved negative construction first reaches the next ambient dimension. The question is not recorded as proved.",
 "The human discussion concerns four-sphere recognition. The chapter gives the tests reached by its construction without asserting an unproved equivalence between that problem and fifth-dimensional flag recognition."),
]

rx = re.compile(r"\\begin\{(theorem|lemma|proposition|definition|example|question)\}(?:\[([^]]*)\])?\\label\{([^}]+)\}")
printed = {m[3]: (m[1], m[2], i) for i, m in enumerate(rx.finditer(chapter), 1)}
assert set(printed) <= {r[0] for r in data}
out = []
for label, verdict, source, attack, nearest in data:
    if label not in printed:
        continue
    kind, title, number = printed[label]
    out.append(dict(statement_id=label, printed_name=f"{kind.title()} 1.{number} ({title})",
                    verdict=verdict, gate_0=source, gate_3=attack, gate_5=nearest,
                    checked_by=WHO + "; independent worker prompt_scope_audit",
                    checked_at=NOW, chapter_sha256=sha))
cols = ["statement_id", "printed_name", "verdict", "gate_0", "gate_3", "gate_5",
        "checked_by", "checked_at", "chapter_sha256"]
with (ROOT / "records/flags_statement_verdicts.tsv").open("w", newline="") as stream:
    w = csv.DictWriter(stream, fieldnames=cols, delimiter="\t")
    w.writeheader(); w.writerows(out)

intro = f"""# Independent gates 0, 3 and 5: finite flags chapter

Checker: **{WHO}**, independent worker prompt_scope_audit.
Completed at **{NOW}**. Reviewed chapter SHA-256: **{sha}**.

This audit covers exactly the {len(out)} formal statements below and their
supporting constructions in chapters/01_flags.tex. It does not certify the other
chapters, the complete inventory, a journal review, a machine-checked proof, or a
different model's independent review. Writer and checker are separate workers
using the same model. Historical source statuses remain source records.

The recognition/maps and decision derivations were frozen before reading the
supplied proofs or the new chapter proof. The exposure boundary and receipts are
in records/independent/flags_reproof.md and flags_decision_reproof.md with their
freeze receipts. Earlier introductory definitions had been read; complete
unfamiliarity with the subject is not claimed. Later source inspection and proof
comparison are separate checks. Root's additional suspension derivation likewise
has a statement-only freeze and was compared with the supplied proof afterwards.

## Result

The recognition, cascade-map, restricted-equivalence and decision arguments at
their printed scopes withstand the independent proof comparison and targeted
attacks recorded below. The human comparison includes the newly located
Bonk--Meyer cell-isotopy argument and preserves the Freedman--Siebenmann route.
The dimension-five question remains a question. Exact source-row admission uses
records/flags_admission_candidates.tsv: a checked printed theorem does not
automatically settle every broader archival row associated with it.

## Per-statement decisions

"""
body = []
for r in out:
    body.append(f"### {r['printed_name']} ({r['statement_id']})\n\n"
                f"**Verdict:** {r['verdict']}.\n\n"
                f"**Gate 0 — inspected human input:** {r['gate_0']}\n\n"
                f"**Gate 3 — exact attack and controls:** {r['gate_3']}\n\n"
                f"**Gate 5 — nearest inspected work:** {r['gate_5']}\n")
(ROOT / "records/GATES_FLAGS.md").write_text(intro + "\n".join(body))
receipt = {"checked_by": WHO, "worker": "prompt_scope_audit", "checked_at": NOW,
           "chapter": "chapters/01_flags.tex", "chapter_sha256": sha,
           "formal_statements": len(out), "gates": [0, 3, 5],
           "scope": "Only the individually reviewed finite flags chapter statements.",
           "verdict_counts": dict(Counter(r["verdict"] for r in out))}
(ROOT / "records/FLAGS_AUDIT_RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
