#!/usr/bin/env python3
"""Integrate the fully reviewed B1007 result; prepared for root execution.

This helper was prepared by /root/four_state_reproof and deliberately
left unexecuted. It preserves the separate, already executed B842 helper.
"""

import hashlib
import json
from datetime import datetime, timezone

from c7_record_result import B, read, record_result


EID = "E:FINMON:C:trivial-group-opposite-corner"
ROW_ID = "B-01007"
CHAPTER = "chapters/finmon_trivial_group_opposite_corner.tex"
LABEL = "cor:finmon-trivial-group-opposite-corner"
AFTER = "chapters/finmon_opposite_corner_action_groupoid"
DRAFT = "work_notes/c7_b1007_trivial_group_opposite_corner_draft.tex"
RECEIPT = "work_notes/c7_b1007_root_print_review.json"
EXPECTED = {
    DRAFT: "dfa7655a39acb0962dd7c87b22e7b2edb9458bd1b991996381a7c9aba0bf2729",
    "work_notes/c7_b1007_trivial_group_corner_statement_derivation.md":
        "06cbdb47ecdbfd9ee68ff53fb1caa38278c1bafb07c792569781e0b613f09568",
    "work_notes/c7_b1007_definition_controls.py":
        "454e88a5794d098bddbfdc568ae920c21c60e88ebb751371553ea4057f429b17",
    "work_notes/c7_b1007_definition_controls.json":
        "d66d5b65dffb50321f2f10f36439a80156508bddecc4fbb800addc6e8251a424",
    "work_notes/c7_b1007_original_comparison_and_worker_review.md":
        "a39e902f47c21294a9f7794a1828aebbaf754e3f6725b4967282194ef7ba883c",
}


def main():
    for relative, expected in EXPECTED.items():
        actual = hashlib.sha256((B / relative).read_bytes()).hexdigest()
        assert actual == expected, (relative, actual, expected)

    source = B.parents[1] / "inputs/TOME_VI_B/index/LIBRARY_UNITS.jsonl"
    raw = next(
        line for line in source.read_bytes().splitlines(keepends=True)
        if json.loads(line)["id"] == EID
    )
    unit = json.loads(raw)
    assert hashlib.sha256(unit["statement"].encode()).hexdigest() == (
        "fcea82489f6926edc37b36fdc12d6bd53a85687a76b4b04b60aeec5ebe244c6d"
    )
    assert hashlib.sha256(unit["proof"].encode()).hexdigest() == (
        "dcff37040ebf8e37220f8c3333da85a254b9dc37aa1dd53ab149086e15bf1534"
    )
    assert hashlib.sha256(raw).hexdigest() == (
        "a18e6b6285b1d3d6b72a334f9f6d35a056fe93191468965d71f19aa659c4c489"
    )

    _, inventory = read("INVENTORY.tsv")
    row = next(item for item in inventory if item["row_id"] == ROW_ID)
    assert row["source_id"] == EID and not row["status"]
    _, statuses = read("STATEMENT_STATUS.tsv")
    assert not any(item["printed_label"] == LABEL for item in statuses)
    _, links = read("LIBRARY_LINKS.tsv")
    assert not any(item["eid"] == EID for item in links)
    tome = (B / "TOME.tex").read_text()
    assert tome.count("\\input{" + AFTER + "}") == 1
    assert "\\input{" + CHAPTER.removesuffix(".tex") + "}" not in tome
    assert not (B / CHAPTER).exists()
    assert not (B / RECEIPT).exists()
    assert not (B / "records/c7_trivial_group_corner_integration.json").exists()

    text = (B / DRAFT).read_text()
    assert "\\tag{" not in text
    assert "\\label{" + LABEL + "}" in text
    assert (
        "\\resultslibrary{592.464}"
        "{c/0592/8/index.html\\#e-finmon-c-trivial-group-opposite-corner}"
    ) in text
    (B / CHAPTER).write_text(text)

    checks = (
        "Root fully read the separate 250-line statement-first proof, "
        "270-line definition-based control, 298-line complete report, "
        "301-line original comparison, 307-line printable draft, and the "
        "complete original JSONL row 482, including its ten-line proof and "
        "all fields. The actual orbit quotient Q, canonical section J via "
        "es, strict equation QJ=Id, and natural transformation with "
        "components (1_M,e) were checked for every arrow type, including "
        "the empty crossing set. The exact ordinary-act minimum 22 is "
        "applied without a state-count or source-order restriction. "
        "The second mixed-nerve proof was checked with its actual "
        "barycentric block realization and compatible prism homotopies. "
        "Root read the entire finite code and report without rerunning it."
    )
    credit = (
        "Original assertion: credited AI FINMON archive. Separate "
        "statement-first proof, fresh definition controls, complete original "
        "comparison, and printable draft: GPT-6 Astra Pro (OpenAI), "
        "/root/four_state_reproof. Complete root proof/code/report/source/"
        "comparison/draft review and printing: the same model, root. "
        "The proved minimal-column lemma and ordinary-act minimum 22 are "
        "the exact disclosed prerequisites. Quillen supplies the classical "
        "natural-transformation homotopy. SERIES_BOOK_VI_C7; reasoning "
        "effort not exposed; no human expert review or novelty claim."
    )
    records = "; ".join([
        "work_notes/c7_b1007_trivial_group_corner_statement_derivation.md",
        "work_notes/c7_b1007_presource_scope.json",
        "work_notes/c7_b1007_definition_controls.py",
        "work_notes/c7_b1007_definition_controls.json",
        "work_notes/c7_b1007_original_comparison_and_worker_review.md",
        "work_notes/c7_b1007_trivial_group_opposite_corner_draft.tex",
        "work_notes/c7_b1007_comparison_and_draft_scope.json",
        RECEIPT,
    ])
    stamp = record_result(
        row_id=ROW_ID,
        chapter=CHAPTER,
        label=LABEL,
        title="A trivial minimal group gives an actual equivalence",
        environment="corollary",
        after=AFTER,
        checks=checks,
        credit=credit,
        reason=(
            "The exact minimal-column structure gives en=e for every "
            "sink actor. The orbit representative alpha([s])=es defines "
            "an actual section J of the stated quotient Q. The "
            "components 1_M and e give Id_C to JQ on every arrow type, "
            "so BQ is a homotopy equivalence. The ordinary-act minimum "
            "gives |M|+|T|>=21 and hence the exact inequality "
            "|Mor C|>=21+|N|+|S|-|T|; a nontrivial sink forces at least 23."
        ),
        faithfulness=(
            "The full original finite two-object biset-collage statement "
            "is retained: projective trivial right QN-module, trivial "
            "minimal local group, actual orbit quotient, full homotopy "
            "equivalence, exact arrow inequality, and exclusion at at "
            "most 22 arrows. Empty S is included in the comparison. "
            "No finite-target or coefficient-only weakening is used."
        ),
        records=records,
        human_names="Daniel Quillen",
        human_sources="Quillen1973",
        human_loci=(
            "Higher algebraic K-theory I, Section 1, Proposition 2: "
            "natural transformations induce homotopies. Printed "
            "lem:finmon-projective-coinvariants-minimal-column and "
            "thm:finmon-act-cone-minimum-twenty-two supply the exact "
            "structural and numerical prerequisites."
        ),
        human_reading=(
            "Worker read the supplied primary natural-transformation "
            "passage during B842. The printed minimal-column proof was "
            "read in full, and the entire current 304-line minimum-22 "
            "assembly was reread; its full branch proofs had previously "
            "been reviewed in the B676 work. Root's prior primary "
            "Quillen reading applies; no new full-source proof reading "
            "of Quillen is claimed."
        ),
        source_exposure=(
            "Worker sealed the complete 250-line proof at "
            "10:49:54.534928 UTC before target proof, metadata, or "
            "producer exposure. The fresh control ran once at "
            "10:51:40.995461 to 10:51:40.996506 UTC before the target "
            "was opened. The full target row 482 was then read. "
            "For source comparison the complete printed 384-line "
            "extreme-corner chapter and original B754 statement and "
            "56-line proof were read; the resulting mixed-nerve "
            "verification is separately retained. Root read the full "
            "250-line proof before opening the original, then fully "
            "read every code/report/comparison/draft line and all "
            "target fields. No historical computation was replayed."
        ),
        scope=unit["statement"],
        original_statement=unit["statement"],
        events=[
            (
                "/root/four_state_reproof",
                "independent re-proof",
                "Complete statement-first proof sealed before target "
                "exposure. Actual Q and J, strict QJ=Id, full naturality "
                "of (1_M,e), empty-S case, and exact transfer of the "
                "proved ordinary minimum 22 are all displayed.",
            ),
            ("root", "targeted proof check", checks),
            (
                "/root/four_state_reproof",
                "computation or formal certificate",
                "Fresh definition-only finite control passed 473 checks. "
                "The identity-adjoined left-zero monoid gives a literal "
                "ten-arrow collage, six-arrow quotient, full Q/J lists, "
                "and every functor/naturality equation. Omitting triviality "
                "of the minimal group gives N=C2, M=1, and its regular "
                "two-state left action: the complete normalized degrees "
                "0,1,2 give H1(F2) dimensions 1 and 0 for source and "
                "interval quotient, although (1+g)/2 proves projectivity. "
                "This establishes the specified omission witness; no "
                "higher-homology or historical-census claim is made. "
                "Root read all code and output without replay.",
            ),
        ],
        source_tier_basis=(
            "Complete separate statement-first proof, full root "
            "proof/code/report/original/comparison/draft review, actual "
            "functor homotopy and mixed-nerve maps, and exact finite "
            "hypothesis-omission witness."
        ),
        literature_keys=["FinArchiveTwenty", "Quillen1973"],
    )

    review = {
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "original_id": EID,
        "original_record_sha256_with_newline": hashlib.sha256(raw).hexdigest(),
        "printed_at_utc": stamp,
        "draft_sha256": EXPECTED[DRAFT],
        "chapter": CHAPTER,
        "chapter_sha256": hashlib.sha256((B / CHAPTER).read_bytes()).hexdigest(),
        "root_reading_scope": checks,
        "comparison": (
            "The exact mathematical statement and supplied proof have "
            "no defect. The direct section proof and mixed-nerve "
            "verification identify the same actual quotient and section."
        ),
        "new_control_execution_by_root": False,
        "prepared_by": "/root/four_state_reproof",
        "execution_reserved_to": "root after reading this helper",
    }
    (B / RECEIPT).write_text(json.dumps(review, indent=2) + "\n")
    (B / "records/c7_trivial_group_corner_integration.json").write_text(
        json.dumps(review, indent=2) + "\n"
    )
    with (B / "DECISIVE_STEPS.md").open("a") as handle:
        handle.write(
            "\n## C7 B1007: the actual section of a trivial-group corner quotient\n\n"
            "The decisive equation is en=e for every sink actor. It "
            "makes alpha([s])=es well defined on generated orbits, gives "
            "the actual section J, and proves naturality of the "
            "components (1_M,e) in Id_C to JQ. The exact ordinary minimum "
            "then gives the displayed arrow inequality. The new "
            "work_notes/c7_b1007_definition_controls.py constructs the "
            "literal positive collage and verifies 473 equations and "
            "boundary checks. Its omission witness keeps projectivity "
            "but takes minimal group C2: the regular two-state collage "
            "has H1(F2) of dimension one, while its interval quotient "
            "has dimension zero. This finite check is scoped to the "
            "displayed categories; the universal equivalence follows "
            "from the complete printed functors and homotopy.\n"
        )
    with (B / "HOW_THE_RUN_WORKED.md").open("a") as handle:
        handle.write(
            "\n## C7 B1007: retaining an actual homotopy equivalence\n\n"
            "After the action-groupoid comparison, four_state_reproof "
            "selected the exact unresolved trivial-minimal-group "
            "corollary and sealed a direct quotient/section proof before "
            "reading its original proof. The section uses the canonical "
            "representative es, and every naturality equation is printed. "
            "Fresh finite controls were executed before source exposure. "
            "The original proof used mixed-nerve spans; its complete "
            "realization method is retained with barycentric coordinates "
            "and compatible prism homotopies. Root fully read every "
            "proof, program, output, source, comparison, and draft before "
            "printing the exact result. The ordinary-act bound is used "
            "at its established full finite scope.\n"
        )


if __name__ == "__main__":
    main()
