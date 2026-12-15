#!/usr/bin/env python3
"""Prepared integration of B905 and its proved arbitrary-support auxiliary.
Root must inspect and execute this helper. Preparation does not edit included
sources or central records. The sealed draft is retained unchanged.
"""
import hashlib
import json
from datetime import datetime, timezone
from c7_record_result import B, record_result, record_auxiliary, read

EID = "E:FINMON:C:singleton-extreme-three-excess"
DRAFT = "work_notes/c7_b905_singleton_extreme_three_excess_draft.tex"
CHAPTER = "chapters/finmon_singleton_extreme_three_excess.tex"
AFTER = "chapters/finmon_acyclic_excess_eight"
LABEL = "lem:finmon-singleton-extreme-three-excess"
AUXILIARY = "lem:finmon-general-three-excess-cups"
INPUTS = {
    DRAFT: "7958071a890d074a9f6fee8d76d86769339e392d00ddb1b4c018c2e4d631f130",
    "work_notes/c7_b905_singleton_extreme_statement_first.md":
        "391d36e5ace32d95557e6633111938c29007dcbda2f0a62b5eef5a262325de6b",
    "work_notes/c7_b905_full_original_comparison.md":
        "a63d96973fb50130d86b9ca722b180380b96b987e246f0df7c782477b215b0f9",
    "work_notes/c7_b905_control/verify.py":
        "1b7e56e26e4e69c1d2dfbab6bbcda67ee1a3daf985ca7d028c366db59aba8584",
    "work_notes/c7_b905_control/report.json":
        "c6287e5a898a103cee1594de3b061c67bde5692ec71275c0b27358d9f17f66ee",
    "work_notes/c7_b905_control/literal_data.json":
        "b95303b1a8fc01c0213c0f4f58e6ba236fc8e54bf400e0b2df29ec3950df8bab",
}

OLD_NOTATION = r"""\[
 t_i=|\operatorname{Ob}D_i|,\quad
 n_i=|\operatorname{Mor}D_i|,\quad
 e_i=n_i-2t_i+1,\quad
 a_i=\sum_{x\in\operatorname{Ob}D_i}|C(x,v)|.
\]"""
NEW_NOTATION = r"""\[
\begin{gathered}
 t_i=|\operatorname{Ob}D_i|,\quad
 n_i=|\operatorname{Mor}D_i|,\\
 e_i=n_i-2t_i+1,\quad
 a_i=\sum_{x\in\operatorname{Ob}D_i}|C(x,v)|.
\end{gathered}
\]"""
OLD_MV = r"""\[
 H^1(BM;\mathbb Q)\longrightarrow
 H^2(BZ_1\cup_{BM}\cdots\cup_{BM}BZ_j;\mathbb Q)
 \longrightarrow
 H^2(BZ_1\cup_{BM}\cdots\cup_{BM}BZ_{j-1};\mathbb Q)
       \oplus H^2(BZ_j;\mathbb Q)
\]"""
NEW_MV = r"""\[
\begin{aligned}
 H^1(BM;\mathbb Q)&\longrightarrow
 H^2(BZ_1\cup_{BM}\cdots\cup_{BM}BZ_j;\mathbb Q)\\
 &\longrightarrow
 H^2(BZ_1\cup_{BM}\cdots\cup_{BM}BZ_{j-1};\mathbb Q)
       \oplus H^2(BZ_j;\mathbb Q)
\end{aligned}
\]"""


def main():
    for name, digest in INPUTS.items():
        assert hashlib.sha256((B / name).read_bytes()).hexdigest() == digest, name
    raw = next(line for line in
               (B.parents[1] / "inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl").read_bytes().splitlines(keepends=True)
               if json.loads(line)["id"] == EID)
    unit = json.loads(raw)
    _, inventory = read("INVENTORY.tsv")
    row = next(r for r in inventory if r["row_id"] == "B-00905")
    assert row["source_id"] == EID and not row["status"]
    _, statuses = read("STATEMENT_STATUS.tsv")
    assert not any(r["printed_label"] in (LABEL, AUXILIARY) for r in statuses)
    assert not (B / CHAPTER).exists()
    assert (B / "TOME.tex").read_text().count(r"\input{" + AFTER + "}") == 1

    text = (B / DRAFT).read_text()
    for before, after in ((OLD_NOTATION, NEW_NOTATION), (OLD_MV, NEW_MV)):
        assert text.count(before) == 1
        text = text.replace(before, after)
    assert r"\tag{" not in text
    target = B / CHAPTER
    temporary = target.with_suffix(".tex.tmp")
    temporary.write_text(text)
    temporary.replace(target)
    chapter_digest = hashlib.sha256(target.read_bytes()).hexdigest()

    checks = (
        "Root fully read and accepted the entire217-line sealed statement-first proof, "
        "including the exact bidirectional-pair count and the arbitrary finite sink-corner "
        "support-map cocycle calculation. Root then read every field of original row274, "
        "all482 printable lines, all312 new producer lines and the complete264-line control "
        "report. Root also read the full179-line comparison and accepted the exact distinction "
        "between the source's stronger unread H4 prerequisite and the cup lemma actually proved. "
        "The authorship wording correction requested by root is retained separately. "
        "Printing wraps only the unchanged four-variable notation display and the unchanged "
        "Mayer-Vietoris segment on two lines; all formulas and automatic labels are preserved."
    )
    credit = (
        "Original exact assertion and component/star method: credited AI FINMON archive. "
        "Complete statement-first marked-graph derivation, exact original comparison, general-support "
        "cup auxiliary, complete gluing proof, literal control and printable draft: GPT-6 Astra Pro "
        "(OpenAI), /root/minimum25_reproof. Root full proof, original, draft, comparison and control "
        "review and printing. The statement-first worker disclosed all already printed prerequisites. "
        "Root did not write a second statement-first derivation. SERIES_BOOK_VI_C7; reasoning effort "
        "not exposed; no human expert review, formal proof-assistant verification or novelty claim."
    )
    records = "; ".join([
        "work_notes/c7_b905_clean_statement_packet.json",
        "work_notes/c7_b905_singleton_extreme_statement_first.md",
        "work_notes/c7_b905_statement_first_scope.json",
        "work_notes/c7_b905_original_record_after_complete_save.json",
        "work_notes/c7_b905_first_original_read_receipt.json",
        "work_notes/c7_b905_full_original_comparison.md",
        "work_notes/c7_b905_comparison_wording_correction.json",
        DRAFT, "work_notes/c7_b905_printable_first_complete_scope.json",
        "work_notes/c7_b905_control/verify.py", "work_notes/c7_b905_control/report.json",
        "work_notes/c7_b905_control/literal_data.json",
        "work_notes/c7_b905_complete_scope.json",
        "work_notes/c7_b905_root_print_review.json",
    ])
    exposure = (
        "Complete217-line statement-first proof saved10:48:23.302718UTC with original proof, metadata "
        "and producers closed. Full original row274 first read10:48:34.597355UTC. The general-support "
        "auxiliary and full source-method gluing are explicitly post-comparison formulations of the "
        "sealed marked-graph method. Fresh definition control ran10:54:55.540467UTC after source "
        "comparison, importing no project producer or census. Complete482-line draft saved10:59:02UTC. "
        "Root full readings are recorded separately; no full verification of the source's stronger "
        "preceding fourth-homology assertion is claimed."
    )
    human_names = "Daniel Quillen; Allen Hatcher; Matthew Kahle"
    human_sources = "Quillen1973; Hatcher2002; FinKahle"
    human_loci = (
        "Quillen1973 section1 Proposition2 p92; Hatcher2002 section2.2 pp149-150 and section3.2 "
        "pp209-210, Proposition3.10 p210; FinKahle Lemmas5.2-5.3 and proof of Theorem3.6 pp14-15 "
        "at the exact already printed support-cycle scope."
    )
    human_reading = (
        "The exact already proved prerequisites lem:fin-rank, lem:fin-corners(2), "
        "lem:finmon-acyclic-eight-small-corners and lem:finmon-arbitrary-object-partition-cups "
        "were read in full. The natural-transformation and relative-cup constructions and the "
        "finite normalized support-cocycle proof are reproduced explicitly. The source-gluing "
        "route uses the previously printed tree and two-excess statements at their proved scopes. "
        "Prior primary-source reading records apply; no new recursive primary-source audit is claimed."
    )
    stamp = record_result(
        row_id="B-00905", chapter=CHAPTER, label=LABEL,
        title="A singleton extreme arrow with a small outside budget",
        environment="lemma", after=AFTER, checks=checks, credit=credit,
        reason="The exact outside count includes bidirectional pairs. Its marked graph is bipartite, "
               "and actual support maps kill H2 on nonsingleton full color components. A singleton "
               "arrow gives the actual exceptional-corner null-homotopy. The arbitrary-partition "
               "cup product completes the first proof. A second complete component/star gluing "
               "proof uses the proved general-support three-excess cup lemma.",
        faithfulness="The full finite connected sink assertion with outside bound2ell+3 is retained, "
                     "including arbitrary sink endomorphisms, arbitrary outside strong components "
                     "and the source-object opposite. Every rational H2-by-H2 product is zero. "
                     "No ordered-support, bounded-homology or projectivity assumption is added.",
        records=records, human_names=human_names, human_sources=human_sources,
        human_loci=human_loci, human_reading=human_reading, source_exposure=exposure,
        scope=unit["statement"], original_statement=unit["statement"],
        events=[
            ("/root/minimum25_reproof", "independent re-proof",
             "Complete217-line proof saved before original target/producers, using exact disclosed "
             "printed prerequisites. Bidirectional and parallel pairs, actual support sections, "
             "the large-corner restriction, all full color components and opposition covered."),
            ("root", "targeted proof check", checks),
            ("/root/minimum25_reproof", "computation or formal certificate",
             "Fresh literal7- and11-arrow controls with P5 sink:79 products and376 associativity "
             "equations, exact support functors/sections,200 product equations for actual "
             "P5-times-interval homotopies, normalized d-squared-zero and rational H2 ranks. "
             "Known P5 H2 is Q; full color H2 is zero. Omitting b gives residual1, and omitting "
             "its mark gives the explicit antisymmetry witness(x0,x1). Scope is two examples only."),
        ],
        source_tier_basis="Complete separately saved statement-first proof, full root review, complete "
                          "source-method gluing with the exact proved replacement, and fresh literal "
                          "finite controls with positive and deliberately failing cases.",
        literature_keys=["FinArchiveTwenty", "Quillen1973", "Hatcher2002", "FinKahle"],
    )
    auxiliary_stamp = record_auxiliary(
        label=AUXILIARY, title="Three excesses with arbitrary support",
        chapter=CHAPTER, after=AFTER, parent_eid=EID, credit=credit, checks=checks,
        records=records,
        scope="For every connected finite category with k objects and n arrows, including identities, "
              "n-2k+1<=3 implies all rational degree-two products vanish. Arbitrary support and all "
              "strong components are covered by the bidirectional-pair count. This statement asserts "
              "cup vanishing, without asserting fourth-homology vanishing.",
        exposure=exposure, human_names=human_names, human_sources=human_sources,
        human_loci=human_loci, human_reading=human_reading,
    )
    receipt = {
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "printed_at_utc": stamp, "auxiliary_printed_at_utc": auxiliary_stamp,
        "original_id": EID, "library_number": "592.259", "chapter": CHAPTER,
        "draft_sha256": INPUTS[DRAFT], "chapter_sha256": chapter_digest,
        "original_record_sha256": hashlib.sha256(raw).hexdigest(),
        "original_statement_sha256": hashlib.sha256(unit["statement"].encode()).hexdigest(),
        "original_proof_sha256": hashlib.sha256(unit["proof"].encode()).hexdigest(),
        "root_check_scope": checks, "input_hashes": INPUTS,
        "layout_changes": ["four-variable notation display wrapped on two lines",
                           "same Mayer-Vietoris segment wrapped on two lines"],
        "source_scope": "Exact target completely proved. The source's stronger preceding H4 assertion "
                        "was not verified here; its needed cup consequence is independently proved "
                        "in the printed general-support auxiliary and used in the full gluing proof.",
    }
    for name in ("work_notes/c7_b905_root_print_review.json",
                 "records/c7_singleton_extreme_integration.json"):
        (B / name).write_text(json.dumps(receipt, indent=2) + "\n")
    with (B / "DECISIVE_STEPS.md").open("a") as out:
        out.write("\n## C7 B905: the exceptional corner and bidirectional count\n\n"
                  "The exact original outside-arrow count is2ell+delta+P+b+R. The marked graph includes "
                  "bidirectional pairs, so an odd marked cycle costs at least four. Actual support "
                  "functors with unique-arrow sections kill degree-two restrictions on full nonsingleton "
                  "color components, even when they contain the unbounded sink corner. An actual "
                  "singleton-arrow natural transformation handles an isolated sink. The new literal "
                  "P5-sink controls preserve a nonzero sink H2 while checking both cases. Omitting b "
                  "fails by residual1; erasing its mark fails antisymmetry at(x0,x1). All universal "
                  "cups and the complete alternative component/star gluing are proved in print.\n")
    with (B / "HOW_THE_RUN_WORKED.md").open("a") as out:
        out.write("\n## C7 B905: retaining the complete statement-first and source methods\n\n"
                  "minimum25_reproof sealed the complete marked-graph proof before the original. "
                  "Root read every line. The later full source comparison revealed a component/star "
                  "gluing proof using a stronger preceding H4 claim. Its needed cup consequence was "
                  "proved from the sealed method and the entire gluing route retained, with no claim "
                  "to have checked that stronger precursor. Root reviewed both proofs, the exact "
                  "comparison, every new literal-control line and its complete output. The original "
                  "and the new general-support auxiliary are printed separately with their actual "
                  "scopes and attribution. First-save bytes remain unchanged.\n")
    print("Printed source SHA256", chapter_digest)


if __name__ == "__main__":
    main()

