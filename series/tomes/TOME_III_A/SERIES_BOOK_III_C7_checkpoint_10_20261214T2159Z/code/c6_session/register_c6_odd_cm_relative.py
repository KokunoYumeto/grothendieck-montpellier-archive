"""Install the reviewed odd-CM relative section after root's explicit GO.

Prepared only: do not execute while another integration writer is active.
Current register counts are read at execution; no build is invoked.
"""
from pathlib import Path
from datetime import datetime, timezone
import collections
import csv
import hashlib
import json
import re

A = Path(__file__).resolve().parents[2]
B = A.parent
W = A / "records/work_in_progress"
REL = "chapters/01ax_odd_cm_relative_quotients.tex"
LABEL = "thm:c6ocm-relative-main"
PREFIX = "C6-A-ODD-CM-RELATIVE-"

EXPECTED = {
    W / "01ax_odd_cm_relative_quotients.tex": "430df754c9b68614e60429426c867d0f075ed097767bf92bab27e758db53cbd0",
    W / "C6_odd_cm_relative_postfreeze_comparison.md": "8afd7ce76fcf9f1408cbe248b21820449586256d8ac53e5cbaae1b4a655226a0",
    W / "C6_odd_cm_relative_independent.tex": "8c0a5339807dd079bc097fc639e3ea6500e5e2e9ec7b25aa4ff11003fd094bea",
    W / "C6_odd_cm_relative_independent_exposure.md": "c9341c21594bd832627c8a9eeb6b0e0c6d741601f5a2f65cad29d3602237346f",
    A / "code/c6_odd_cm_relative_independent_controls.py": "baae3122d9072cc61c3544d5b511daccaebf4163639e160f74232c3e1bf8d071",
    W / "C6_odd_cm_relative_independent_controls.txt": "42d4c5d82c4cc24393caa25e2ff7caee22bb6e123801b023c99325764cafcb32",
    W / "C6_odd_cm_relative_root_controls.txt": "42d4c5d82c4cc24393caa25e2ff7caee22bb6e123801b023c99325764cafcb32",
    W / "C6_odd_cm_relative_independent_freeze.txt": "a92f43ff15cc505287d76b49e28d5ac8cfe77995509518884bbd04c7e3e074c9",
}
NATIVE = {
    "A-e883239ecae66903c000": ("152.4", "thm:joint-odd-cm-gate", "11da54b27be51da73f98f11d9f5221f74463c6581238e3741e44eb3286a9b05b"),
    "A-747209439e7c4ef149f2": ("152.3", "thm:odd-harmonic-cm-gate", "7999842ccfe57b2d6a79d19799931179c8963cf02c83a7e56d5d442f3e19f22c"),
    "A-cbd8c6b377d6718560b3": ("152.224", "thm:main-odd-cm-domain", "539e599a6fab72d22e4d0eb48657bb88c008ac232c0a23e04be1b91bfce0cd5e"),
    "A-fbf630b69bcf4ffa3934": ("152.174", "cor:full-odd-harmonic-arithmetic-image", "6ff872c4a9edc4fa48af47e258d518f4edaa0ba151ced6fbd232b21e7e5d0dfe"),
}


def load(name):
    with (A / name).open(newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        return reader.fieldnames, list(reader)


def save(name, fields, rows):
    with (A / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main():
    now = datetime.now(timezone.utc).isoformat()
    for path, digest in EXPECTED.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, path
    src = (W / "01ax_odd_cm_relative_quotients.tex").read_text()
    new_labels = re.findall(r"\\label\{([^{}]+)\}", src)
    assert len(new_labels) == len(set(new_labels))
    assert src.count(r"\begin{theorem}") == src.count(r"\begin{proof}") == 1
    assert all(r"\label{" + alias + "}" in src for _, alias, _ in NATIVE.values())
    old_labels = set()
    for path in (A / "chapters").glob("*.tex"):
        old_labels.update(re.findall(r"\\label\{([^{}]+)\}", path.read_text()))
    assert not old_labels.intersection(new_labels)
    assert not (A / REL).exists()
    references = set(re.findall(r"\\(?:eqref|ref)\{([^{}]+)\}", src))
    assert references <= old_labels | set(new_labels)
    statement = next(m.group() for m in re.finditer(r"\\begin\{theorem\}.*?\\end\{theorem\}", src, re.S)
                     if r"\label{" + LABEL + "}" in m.group())
    body = A / "TOME_BODY.tex"
    body_text = body.read_text()
    marker = r"\input{chapters/01aw_joint_odd_cm_image.tex}"
    assert body_text.count(marker) == 1 and REL not in body_text

    tables = {name: load(name) for name in (
        "INVENTORY.tsv", "CHECK_EVENTS.tsv", "LIBRARY_LINKS.tsv",
        "PROVENANCE.tsv", "HUMAN_ACCESS_TIERS.tsv")}
    ih, inv = tables["INVENTORY.tsv"]
    eh, events = tables["CHECK_EVENTS.tsv"]
    lh, links = tables["LIBRARY_LINKS.tsv"]
    ph, provenance = tables["PROVENANCE.tsv"]
    th, tiers = tables["HUMAN_ACCESS_TIERS.tsv"]
    before = dict(collections.Counter(row["status"] for row in inv))
    by_id = {row["row_id"]: row for row in inv}
    original_sources = {row["row_id"]: row["source_statement"] for row in inv}
    for rid, (_, _, digest) in NATIVE.items():
        assert by_id[rid]["status"] == "", rid
        assert hashlib.sha256(by_id[rid]["source_statement"].encode()).hexdigest() == digest, rid
        assert not any(row["eid"] == by_id[rid]["source_id"] for row in links), rid
    assert not any(row.get("check_id", "").startswith(PREFIX) for row in events)
    assert not any(row["statement"] == LABEL for row in provenance)
    assert not any(row["statement_id"] == LABEL for row in tiers)

    record = (REL + "; records/work_in_progress/C6_odd_cm_relative_independent.tex; "
              "records/work_in_progress/C6_odd_cm_relative_independent_exposure.md; "
              "records/work_in_progress/C6_odd_cm_relative_postfreeze_comparison.md")
    new_events = []

    def event(suffix, actor, kind, scope):
        row = dict(statement_id=LABEL, date=now,
                   who="GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / " + actor,
                   type=kind, outcome="PASS at the exact recorded scope", scope=scope,
                   record=record, check_id=PREFIX + suffix)
        events.append(row)
        new_events.append(row)

    event("SOURCE", "cubic_tame_fresh", "targeted proof check",
          "After the complete 22:26:54.043918 UTC freeze, read all fields and complete proof blocks of indexed records 128/129/300/350; 350 has an empty individual proof. Read original standalone 9560-9725, all 130 root-note lines, all 328 lines of 01g, all 432 lines of 01k, complete residual theorem/proof 01l453-543 and closing scope through547, and all 907 lines of 01aw. Separate historical odd_cm_gate.tex/joint_odd_cm_gate.tex files are not claimed as opened. No new human-primary-source reading.")
    event("INDEPENDENT", "cubic_tame_fresh", "independent re-proof",
          "Qualified statement-led whole conjunction of all four native cells fixed 22:26:54.043918 UTC: 607 proof lines, 108 exposure lines, 217 program lines. No identified target proof was read before fixing it; prior shared CM/component-proof exposure and broad metadata uncertainty remain explicit, so pristine blindness is not claimed. Derives the entire pro-odd chain, natural relative pro-two maps, original X2 kernel, both exact arithmetic/full quotient pairs, internal harmonic matching and all four infinite indices. Actual joint CM image, original relative/kernel identifications and coprime-relative extension are accepted established components with no transferred independent credit.")
    event("ROOT", "root", "targeted proof check",
          "Root read all 607 frozen proof lines, all 108 exposure lines and all 217 program lines; reran once at 22:28:12.518869 UTC with byte-identical output. Root read all 500 proposal lines at22:34 and the complete 140-line postfreeze comparison by22:35:10. Re-derived normality, the full pro-odd chain, no-product relative scope, original X2 argument, arithmetic matching, Cayley injectivity in full split/inert orders, cubing onto the pro-five subgroup, original five/thirteen witnesses and whole-odd projector. No mathematical correction was needed.")
    event("COMPARISON", "cubic_tame_fresh and root", "targeted proof check",
          "One strongest theorem carries the three complete main aliases and the full harmonic-corollary alias, with all original equations and four catalogue links. Common assembly is printed once. Both existing transfer and central-cocycle methods are cited at precise full-proof homes; 01g's displayed G=RH hypothesis is not silently imposed on the no-product 01k extension argument. Complete Cayley infinitude is printed; native split Gaussian (6,6^-1), split Eisenstein (14,14^-1), raw/corrected two-primary scope, binomial infinite-order check and whole-odd arithmetic organization are retained as instances of the existing commutator construction, not extra independent methods. Original source_statement cells and frozen artifacts remain unchanged.")
    event("CONTROLS", "cubic_tame_fresh; root rerun", "computation or formal certificate",
          "Definition-based 217-line program was read in full and root reran it at22:28:12.518869 UTC. Identical SHA-256 42d4c5d82c4cc24393caa25e2ff7caee22bb6e123801b023c99325764cafcb32. A fixed-domain finite chain checks odd successive indices5,3,7,11, relative quotients and invariant characters into C2/C4/C8/C16, unchanged original F2 restriction kernel, joint arithmetic matching and internal factorization. Full quadratic-ring Cayley and Eisenstein-cube counts modulo5^n are1,5,25,125,625; seven adverse cases pass. Finite diagnostic algebra only, not actual arithmetic existence or infinite assertions.")

    for rid, (number, _, _) in NATIVE.items():
        row = by_id[rid]
        row.update(
            statement=statement, printed_label=LABEL, status="proved",
            place="Chapter 1; " + REL + "; pending scheduled CP09 pagination.",
            credited_to="Received GT_AFTER_H17/arithmetic-quotient AI authors; established actual CM, Kummer, residual and coprime-relative components; cubic_tame_fresh and root at the disclosed current scopes.",
            reason="The single strongest theorem proves every native clause, including the original X2 kernel, relative pro-two quotient, both arithmetic/full infinite indices, and complete harmonic image, quotient and internal factorization.",
            origin="Received AI results with qualified statement-led whole-conjunction reconstruction and complete source-aware integration.",
            statement_faithfulness="Complete literal statements and full available indexed proofs compared; record350 has no separate proof. All original source_statement bytes remain unchanged.",
            formal_or_ai_check="Qualified statement-led whole conjunction with shared-component and broad-metadata exposure retained; complete root review and definition-based finite rerun. No pristine-blindness or independent deep-component claim.",
            human_expert_review="No human expert manuscript review claimed.",
            processing_state="Whole native conjunction integrated once after complete proof, comparison and root review.",
            publication_boundary="Only maximal pro-two relative quotients are identified for later subgroups; original N and X2 remain fixed. No G=UH/G=RH/G=P_DH inference, no ordinary relative-quotient isomorphism, and no new human-source or deep-component proof credit.")
        checks = json.loads(row["checks"])
        checks.setdefault("this_run", []).extend(new_events)
        row["checks"] = json.dumps(checks, ensure_ascii=False, separators=(",", ":"))
        links.append(dict(eid=row["source_id"], library_number=number, tome="TOME_III_A",
                          label=LABEL, theorem_number="", page=""))
    assert all(row["source_statement"] == original_sources[row["row_id"]] for row in inv)

    provenance.append(dict(
        statement=LABEL, role="Complete conjunction of three odd-CM main statements and harmonic-image corollary",
        names="Received GT_AFTER_H17/arithmetic-quotient AI authors; cubic_tame_fresh and root; named human inputs retain their established component credits",
        sources="C5AArithmeticQuotientNov2026; C5AArithmeticQuotient2026; existing canonical Kummer, residual, coprime-relative and actual joint-CM proofs",
        locators="Native152.4/152.3/152.224/152.174; indexed records128/129/350/300; standalone9560-9725; 01g transfer/cocycle, 01k no-product extension, 01l original kernel and 01aw actual joint image.",
        new_and_whose="Qualified separate whole-conjunction assembly and full local Cayley infinitude argument. Existing transfer/cocycle and primary-power/commutator constructions remain single printed methods; exact native five/thirteen witnesses and whole-odd organization are retained. No fresh proof or source-reading credit for accepted deep components.",
        read="All607 fresh proof,108 exposure,217 program and500 proposal lines, entire140-line comparison; exact source scopes in C6-A-ODD-CM-RELATIVE-SOURCE/ROOT. No additional human-primary reading.",
        checked_by="GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root and cubic_tame_fresh",
        checked_at=now))
    tiers.append(dict(
        statement_id=LABEL, tier="d",
        scope="Current whole deduction from exactly identified established GT/Kummer/CM and coprime-relative interfaces. Qualified statement-led freeze precedes identified target-proof reading, with shared-component and metadata uncertainty retained. No independent proof of accepted deeper components, additional human-source reading or human expert review.",
        evidence=record + "; C6-A-ODD-CM-RELATIVE-SOURCE/INDEPENDENT/ROOT/COMPARISON/CONTROLS",
        recorded_at=now))

    # All preflight checks precede the authorized mutations.
    (A / REL).write_text(src)
    body.write_text(body_text.replace(marker, marker + "\n" + r"\input{" + REL + "}", 1))
    for name, (fields, rows) in tables.items():
        save(name, fields, rows)
    after = dict(collections.Counter(row["status"] for row in inv))
    note = ("\n## Complete odd CM relative restrictions integrated — " + now + "\n\n"
            "Four complete native occurrences are printed in one strongest theorem after the exact joint-image section. "
            "The original relative pro-two quotient and original X2 kernel survive both strict odd CM restrictions; "
            "full/arithmetic quotient images, both infinite indices and internal harmonic factorization are proved. "
            "The complete Cayley argument, native arithmetic witnesses at five/thirteen and whole-odd projector organization are retained. "
            "Qualified independence and all accepted-component/source-reading limits remain explicit. "
            "Five actual scoped checks, four catalogue links, one theorem provenance and one human-access row are added; no auxiliary occurrence. "
            "All original source_statement cells remain unchanged. No build was run.\n\n"
            "Execution counts: inventory " + str(len(inv)) + "; statuses " + json.dumps(after, sort_keys=True)
            + "; checks " + str(len(events)) + "; links " + str(len(links))
            + "; provenance " + str(len(provenance)) + "; human-access " + str(len(tiers)) + ".\n")
    for path in (B / "PROGRESS_LEDGER.md", A / "NEW_FINDINGS.md", A / "REPORT.md", A / "OPEN_DECISIONS.md"):
        with path.open("a") as f:
            f.write(note)
    with (A / "DECISIVE_STEPS.md").open("a") as f:
        f.write("\n## C6: original relative objects through both odd CM restrictions\n\n"
                "The entire quotient R/E is pro-odd at every later subgroup. The existing no-product finite extension argument "
                "preserves invariant relative two-primary characters, while a separate quotient argument preserves the kernel "
                "in the original X2. The exact actual joint image supplies arithmetic matching. Injective norm-one Cayley families "
                "at coefficient five are infinite pro-five groups, and cubing is onto the Eisenstein principal subgroup, so "
                "both target quotients are infinite already arithmetically. The source's explicit five/thirteen arithmetic "
                "commutators and its whole-odd organization retain the same existing method and precise Tate correction scope.\n")
    print(json.dumps(dict(at=now, inventory=len(inv), before=before, after=after,
                          checks=len(events), links=len(links), provenance=len(provenance),
                          tiers=len(tiers), chapter_lines=len(src.splitlines())), indent=2))


if __name__ == "__main__":
    main()
