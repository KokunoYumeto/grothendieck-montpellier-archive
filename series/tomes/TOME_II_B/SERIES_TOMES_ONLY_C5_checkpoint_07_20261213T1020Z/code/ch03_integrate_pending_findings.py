"""Integrate reviewed surface findings and record the precise post-CP14 root review."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "records/CH03_PENDING_FINDINGS_AND_DELTA_ROOT_REVIEW.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert not OUT.exists()
    proposed = BASE / "records/CH03_GLOBAL_PENDING_FINDINGS_PROPOSED.tex"
    findings = BASE / "chapters/00_ch03_new_findings.tex"
    surface = BASE / "chapters/03_surface_zero_cycles.tex"
    assert sha(surface) == "c84906e5aca239ddfa49c82cd9c6d3daeadaa48f16be61ed5d4f2a93adf265cb"
    text = proposed.read_text()
    text = "\n".join(line for line in text.splitlines() if not line.startswith("%"))
    parts = re.split(r"(?=\\paragraph\{)", text)
    entries = [p for p in parts if p.startswith(r"\paragraph{")]
    assert len(entries) == 19
    known = [p for p in entries if r"\paragraph{The credited nested-Hilbert input.}" in p]
    assert len(known) == 1
    entries = [p for p in entries if p not in known]
    assert len(entries) == 18
    revised = []
    for entry in entries:
        if r"\textbf{OPEN in this tome:}" not in entry:
            pos = entry.index("\n") + 1
            entry = entry[:pos] + r"\textbf{Proved under the stated hypotheses:} " + entry[pos:]
            entry = entry.replace("the locally\nchecked construction", "the construction")
            entry = entry.replace("locally checked ", "")
            entry = entry.replace("locally\nchecked ", "")
            entry = entry.replace("separately checked local ", "")
        entry = entry.replace("every smooth projective complex surface", "every smooth connected projective complex surface")
        revised.append(entry.strip())
    fragment = "\n\n\\subsection*{Surface constructions and the remaining global verification}\n\n" + "\n\n".join(revised) + "\n"
    assert fragment.count(r"\textbf{OPEN in this tome:}") == 4
    assert fragment.count(r"\textbf{Proved under the stated hypotheses:}") == 14
    old_surface = surface.read_text()
    old_clause = r"For a smooth projective complex surface with \(p_g=0\), its"
    new_clause = r"For a smooth connected projective complex surface with \(p_g=0\), its"
    assert old_surface.count(old_clause) == 1
    new_surface = old_surface.replace(old_clause, new_clause, 1)
    history = BASE / "records/history/ch03_before_pending_findings"
    history.mkdir(exist_ok=False)
    before = {}
    for path in (findings, surface):
        before[str(path.relative_to(BASE))] = sha(path)
        (history / path.name).write_bytes(path.read_bytes())
    findings.write_text(findings.read_text().rstrip() + fragment)
    surface.write_text(new_surface)
    rows = {}
    for name, count in [("FORMAL_ENVIRONMENTS", 17), ("METHODS_AND_ANCHORS", 24),
                        ("KNOWN_INPUTS", 26), ("FORMAL_STATUS_REFRESH", 8),
                        ("PARITY_SCOPE_WORDING_REFRESH", 3)]:
        p = BASE / ("records/CH03_POST_CP14_DELTA_" + name + ".tsv")
        with p.open(newline="") as stream:
            items = list(csv.DictReader(stream, delimiter="\t"))
        assert len(items) == count
        rows[name] = {"path": str(p.relative_to(BASE)), "sha256": sha(p), "rows": count,
                      "read_scope": "All core mathematical statements/scopes, dispositions and exposure/use limits; repeated original-record JSON excluded from this root pass, exact original review separately attributed."}
    stamp = datetime.now(timezone.utc).isoformat()
    receipt = {
        "created_utc": stamp,
        "actor": "/root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
        "human_checked": False,
        "proposal_path": str(proposed.relative_to(BASE)),
        "proposal_sha256": sha(proposed),
        "proposal_all19_entries_read": True,
        "findings_integrated": {"total": 18, "global_OPEN": 4, "local_proved_under_stated_hypotheses": 14},
        "known_nested_input": "Retained as its own formal/known-input obligation and source-cited explanation; excluded from the new-findings list because it is explicitly known.",
        "connectedness_precision": "The motivic proposed statement now explicitly says connected, matching the global surface setting. A disconnected union would require a componentwise formulation. No global proof is promoted, and no mathematical proof body changes.",
        "history_path": str(history.relative_to(BASE)),
        "before": before,
        "after": {str(p.relative_to(BASE)): sha(p) for p in (findings, surface)},
        "post_checkpoint14_delta_core_review": rows,
        "scope_refinements_accepted": [
            "Projective-injective mixed tensors and external-parity cancellation replace ambiguous reductive-super wording, without claiming supermodule semisimplicity.",
            "The incidence scalar lemma keeps its generic hypotheses; its now separately proved family and rational-quadratic extensions have their own geometric assumptions.",
            "Exact higher-diagonal primary matches replace stale unopened flags. Rational-point versus degree-one-cycle, field and adequate-equivalence scopes remain distinct; Voisin Section5 is not repaired by Section3 or by the NOY replacement of a particular conclusion.",
        ],
        "IDX_02218": {
            "source_id": "E:DOSSIER_MOTIFS:MP-SA05-2003",
            "root_read": "Complete available exact_source_statement, scope/status/label fields read.",
            "accepted_secondary_families": ["CH03-F006", "CH03-F007"],
            "accepted_secondary_labels": ["prop:ch03-contraction-matrix", "lem:ch03-modified-diagonal"],
            "exact_scope": "The embedded witness explicitly states the full ambient Poincare-dual contraction-kernel answer and the modified-diagonal cohomological degree4n correction. These need cross-references in addition to the existing low-factor/equality/cancelled-material joins.",
            "limit": "No missing source tail is reconstructed; the blank relations heading remains a documentary limit; historical source checks are not made new proof events.",
        },
        "masters_modified": False,
        "chapter_admitted": False,
        "final_build_layout_pending": True,
    }
    with OUT.open("x") as stream:
        json.dump(receipt, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    with (BASE / "NEW_FINDINGS.md").open("a") as stream:
        stream.write("\n## Surface constructions and OPEN global proposals\n\n")
        stream.write("Eighteen reviewed entries are now printed in the New findings: fourteen local constructions at their stated hypotheses and four global OPEN proposals. The known nested-Hilbert input remains separately inventoried and cited. No claim of literature priority or of a successful strict global reproof is made.\n\n")
        for entry in revised:
            heading = re.search(r"\\paragraph\{([^}]+)\}", entry).group(1)
            labels = re.findall(r"\\ref\{([^}]+)\}", entry)
            state = "OPEN in this tome" if "OPEN in this tome:" in entry else "proved under the stated local hypotheses"
            stream.write("- " + heading + " " + state + "; " + "; ".join(labels) + ".\n")
        stream.write("\nExact integrated prose, proof anchors, source proposal and root scope decisions are recorded in records/CH03_PENDING_FINDINGS_AND_DELTA_ROOT_REVIEW.json; all classical imports retain their precise source credits.\n")
    print(json.dumps({"receipt": str(OUT), "sha256": sha(OUT), "surface_sha256": sha(surface), "created_utc": stamp}))


if __name__ == "__main__":
    main()
