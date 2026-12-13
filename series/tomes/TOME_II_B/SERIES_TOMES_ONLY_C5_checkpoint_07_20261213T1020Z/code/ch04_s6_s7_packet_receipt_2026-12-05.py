#!/usr/bin/env python3
"""Freeze documentary S6/S7 statements and exposure; no proof or master mutation."""
from pathlib import Path
import datetime
import hashlib
import json
import re

B = Path(__file__).resolve().parents[1]
W = B.parent
OUT = B / "records/CH04_S6_S7_STANDALONE_PROVENANCE_2026-12-05.json"

def digest(path):
    p = Path(path)
    return {
        "path": str(p),
        "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        "bytes": p.stat().st_size,
        "lines": len(p.read_text().splitlines()),
    }

def statement(path, label):
    s = path.read_text()
    q = s.index("\\label{" + label + "}")
    m = list(re.finditer(r"\\begin\{([^}]+)\}", s[:q]))[-1]
    env = m.group(1)
    assert env != "proof"
    end = s.index("\\end{" + env + "}", q) + len("\\end{" + env + "}")
    body = s[m.start():end]
    return {
        "label": label,
        "environment": env,
        "first_line": s[:m.start()].count("\n") + 1,
        "last_line": s[:end].count("\n") + 1,
        "statement_sha256": hashlib.sha256(body.encode()).hexdigest(),
        "statement_only": body,
    }

def main():
    if OUT.exists():
        raise SystemExit("Frozen receipt already exists; use a new append-only record.")
    current = W / "source_updates/TOME_II_B_in_001/extracted/work/book/b_lefschetz_algebras.tex"
    axes = W / "source/volumes/VOL_III_A_MOTIVES/papers/axes/VOL_III_A_MOTIVES_papers_axes.tex"
    stage = W / "source/volumes/VOL_III_A_MOTIVES/continuation/axes_integration/full_geometry_referee/stage/VOL_III_A_MOTIVES_papers_axes.tex"
    heights = W / "source/volumes/VOL_III_A_MOTIVES/papers/geometric_heights/VOL_III_A_MOTIVES_papers_geometric_heights.tex"
    heights_ours = W / "source/ours/E_IIIA_02_HEIGHTS/src/paper.tex"
    incidence = W / "source/ours/E_IIIA_03_INCIDENCE/src/paper.tex"
    files = [
        B / "records/CH04_S6_INCIDENCE_STANDALONE_TARGET_2026-12-05.md",
        B / "records/CH04_S7_AXES_TRANSFER_STANDALONE_TARGET_2026-12-05.md",
    ]
    for p in files:
        text = p.read_text()
        assert "\\begin{proof}" not in text
        assert "\x08" not in text and "\r" not in text
        assert "Its truth is not assumed" in text
    sources = []
    for p, labels in [
        (current, ["thm-bl-heights-h", "thm-bl-axis-transfer"]),
        (axes, ["thm-axes-density", "thm-axes-transfer"]),
        (stage, ["thm-axes-density", "thm-axes-transfer"]),
        (heights, ["thm-height-hyperplane", "lem-height-incidence-detection", "prop-height-codim2-trace"]),
        (heights_ours, ["thm-height-hyperplane"]),
    ]:
        sources.append({**digest(p), "formal_statements": [statement(p, x) for x in labels]})
    for label in ["thm-axes-density", "thm-axes-transfer"]:
        assert statement(axes, label)["statement_only"] == statement(stage, label)["statement_only"]
    assert statement(heights, "thm-height-hyperplane")["statement_only"] == statement(heights_ours, "thm-height-hyperplane")["statement_only"]
    old = B / "records/CH04_STATEMENT_INTAKE_SANITIZED_TARGETS_2026-12-05.md"
    assert digest(old)["sha256"] == "5f6c118c8fe7eefc7d4fd30e2b13e6e56fbc728a427d9dd9a5a0784175be0ff6"
    strict = B / "records/derivations/ch03_blind_surface_final_first_attempt.md"
    # Exact preserved strict attempt, independently checked rather than promoted.
    assert digest(strict)["sha256"] == "86871f7c1764b23f300ba1e93ee76e274a4b76de13436ec82f7ff60400d2346c"
    receipt = {
        "record_kind": "CH04 source-informed standalone statement preparation, append-only freeze",
        "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "actor": "/root/blind_surface_final",
        "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode",
        "reasoning_effort": "not separately exposed",
        "human_check": False,
        "task": "Standalone S6 incidence hyperplane/fixed-part and S7 axes-transfer targets; documentary only.",
        "fresh_worker_input_files_only": [digest(p) for p in files],
        "do_not_send_this_provenance_to_a_fresh_statement_only_worker": True,
        "mathematical_admission": False,
        "proof_attempt_by_this_worker": False,
        "sources": sources,
        "additional_definition_source_metadata": digest(incidence),
        "source_ids": ["E:IIIA_02_HEIGHTS:thm-height-hyperplane", "E:AXES:thm-axes-transfer"],
        "scope_choices": [
            "S6 defines incidence with integral divisor-valued tests before passage to rational isogenies; rationalized k-points alone do not define its abelian variety.",
            "S6 explicitly retains the arbitrary smooth-axis hyperplane-pencil scope of the canonical HEIGHTS formal theorem and separately the Lefschetz-pencil restriction in current001.",
            "S6 states the normalized unit-step lowering hypothesis and finite group-scheme kernel convention.",
            "S6 makes trace and finite purely inseparable descent explicit. The usual existence/functoriality of incidence Picard objects remains a classical import that a proof must state, not a result established by this intake.",
            "S7 separates the unconditional family, Hodge-type transfer at a fixed coefficient prime, and independent Tate transfer at a fixed coefficient prime.",
            "S7 specifies a single selected set for every coefficient prime, tensor power and positive rational product polarization.",
            "S7 uses rational cycle-class images, actual Frobenius fixed vectors, and finite-field numerical rank for the pole-order assertion.",
            "S7 quantifies existence of a suitable descent field for each sufficiently large t, without fixing an arbitrary field in advance.",
            "S7 covers positive rational sums of the inherited polarization on the factors; the separate all-ample and CM-based unconditional extensions are not in this packet.",
            "The explicit standard definitions are documentary formalizations of the source terminology. No fresh primary-source proof audit is claimed."
        ],
        "semantic_read_limits_this_stage": [
            {"path": str(axes), "read": "Full formal theorem bodies 36-52 and 55-57; complete definition paragraph and density display 29-34; section/environment heading inventory."},
            {"path": str(stage), "read": "Section/environment heading inventory; selected theorem bodies mechanically compared byte-for-byte to the read axes statements, not independently displayed."},
            {"path": str(heights), "read": "Full formal statements 177-184, 632-639, 726-732; declaration/context lines 271-309; section/environment heading inventory."},
            {"path": str(heights_ours), "read": "Full formal statement 178-185; definition-location metadata only elsewhere."},
            {"path": str(incidence), "read": "Lines 48, 96 and 112 displayed individually; each is only one line of a longer paragraph. Keyword location metadata elsewhere."},
            {"path": str(current), "read": "Displayed complete windows 24-47, 382-399, 501-513, 550-567, 977-999 and 1001-1027; previously read formal S6 body retained from frozen intake."},
            {"path": "initial header-discovery call", "read": "Opening lines matching begin/end/label/newcommand/newtheorem, or a broad declaration regex, in axes lines 1-65 and HEIGHTS lines 1-250. Each displayed line was limited to 220 characters. This accidentally displayed a CM-dependency sentence fragment at axes line 54 and several contextual assertion fragments."}
        ],
        "proof_and_route_exposure": {
            "named_incidence_or_axes_proof_body_read": False,
            "statement_only_documentarian": False,
            "explicit_exposed_nonproof_environment_arguments": [
                "current001 lines 42-46: elementary argument for primitive Lefschetz decomposition.",
                "current001 lines 501-513: positive-trace correspondence-algebra semisimplicity argument.",
                "current001 lines 550-565: numerical-versus-homological/Chow distinction and parameter-cycle multiplicity normalization.",
                "HEIGHTS lines 288-296 and 299-309: cited admissible-height existence/comparison context and incidence duality normalization.",
                "E_IIIA_03_INCIDENCE lines 96 and 112: classical-incidence comparison provenance and contribution/proof-scope explanation.",
                "axes line 54, first 220 characters: ambient CM-source dependency."
            ],
            "prior_exposure_preserved": [
                "Exact accidental C.1c proof field exposure recorded in the frozen 2026-12-05 Chapter4 intake.",
                "Historical RESULTS_CITED status-field method exposure and earlier guarded context-window exposure are unchanged.",
                "All Chapter3 candidate-exposed and local derivation exposure states remain unchanged."
            ],
            "packet_content_rule": "No proof bodies, intermediate argument suggestions or source-provenance method text were copied into the two fresh-worker files."
        },
        "read_only_admission_check": digest(B / "records/CH03_CHAPTER_ADMISSION.json"),
        "chapter3_admission_scope": "Root admission at 2026-12-05T23:00:37.745859+00:00 retains the four global surface claims unresolved; independent complete-chain requirement remains unmet.",
        "preserved_frozen_inputs_checked": [digest(old), digest(strict)],
        "failed_first_patch": "Initial apply_patch was rejected at validation for JavaScript backslash escaping; no file was created by that rejected operation. Successful raw-string patch followed.",
        "writes": [str(p) for p in files] + [str(Path(__file__).resolve()), str(OUT)],
        "masters_or_existing_freezes_modified": False,
        "next_stage": "Adjudicate all 775 boundary rows, 840 structural occurrences, 86 Chapter1/2 transfers and new Chapter3 outgoing transfers with row-specific content evidence."
    }
    OUT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"receipt": digest(OUT), "fresh_packets": [digest(p) for p in files]}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
