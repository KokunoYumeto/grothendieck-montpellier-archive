"""One-shot integration of a bounded classical-input locator and short deduction."""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parent
OUT = BASE / "records/CH03_HOLOMORPHIC_POSITIVITY_PRIMARY_ROOT.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert not OUT.exists(), "Append-only integration already recorded"
    source = ROOT / "tmp_sources/ch03_demailly2012.pdf"
    assert sha(source) == "d7c7654a7417e8322e5dcf8fe8ec818b4c1a18cf280b41f2df5a871b776d89a1"
    tex = BASE / "chapters/03_kuga_satake_geometric.tex"
    bib = BASE / "TOME_references.bib"
    assert sha(tex) == "0575464217a6d1064e8e0c976b7d981d14dbb25d78aa913585fef8490949eb26"
    controls = subprocess.run([sys.executable, str(BASE / "code/ch03_holomorphic_two_form_norm_controls.py")],
                              check=True, capture_output=True, text=True)
    data = json.loads(controls.stdout)
    assert data["total_exact_Gram_entries"] == 371
    assert all(x["required_failure_observed"] for x in data["negative_controls"])
    controls_path = BASE / "records/CH03_HOLOMORPHIC_POSITIVITY_EXACT_CONTROLS.json"
    with controls_path.open("x") as stream:
        stream.write(controls.stdout)
    history = BASE / "records/history/ch03_before_holomorphic_positivity_locator"
    history.mkdir(exist_ok=False)
    before = {}
    for path in (tex, bib):
        before[str(path.relative_to(BASE))] = sha(path)
        (history / path.name).write_bytes(path.read_bytes())
    old = tex.read_text()
    anchor = "Thus \\(\\beta\\) is nonzero on \\(H^{2,0}(B)\\).\n"
    assert old.count(anchor) == 1
    addition = r"""
Only the \((2,0)\) case of positivity is needed here. Represent
\(L\) by a K\"ahler form \(\Omega\) and \(\eta\) by its
holomorphic representative. In an \(\Omega\)-orthonormal cotangent
frame, the volume and norm formulas
\cite[Chapter~VI, equation~(4.2), p.~296, and equation~(5.1),
p.~300]{CH03-Demailly2012} give
\[
 \eta\wedge\overline\eta\wedge\Omega^{b-2}
  =(b-2)!\,\lVert\eta\rVert_\Omega^2\,dV_\Omega.
\]
The form is closed by \cite[Chapter~VI, Proposition~8.9,
p.~312]{CH03-Demailly2012}. Its integral is strictly positive
because \(\eta\ne0\), proving the required nonvanishing with
this normalization.
"""
    tex.write_text(old.replace(anchor, anchor + addition, 1))
    b = bib.read_text()
    start = b.index("@misc{CH03-Demailly2012,")
    end = b.index("\n}\n", start)
    record = b[start:end]
    marker = " No claim to reopening all antecedents.}"
    assert record.count(marker) == 1
    extra = (
        " Further root opening: Chapter VI pp.296--304 and311--313; "
        "equation(4.2), p.296, equation(5.1), p.300, and Proposition8.9, p.312, "
        "supply the volume normalization, pointwise norm and closedness used in the "
        "short holomorphic two-form positivity deduction. Pages296 and300 were also "
        "visually inspected. This is the required (2,0) case, not an attribution "
        "of a general Hodge--Riemann theorem to this passage."
    )
    replacement = record.replace(marker, marker[:-1] + extra + "}", 1)
    bib.write_text(b[:start] + replacement + b[end:])
    receipt = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "actor": "/root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
        "human_checked": False,
        "kind": "bounded known-input verification and short local positivity deduction",
        "source": {
            "path_outside_deliverable": str(source.relative_to(ROOT)),
            "sha256": sha(source),
            "version": "Jean-Pierre Demailly, Complex Analytic and Differential Geometry,21June2012 author PDF",
            "url": "https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf",
            "bibkey": "CH03-Demailly2012",
            "full_text_pages_read": list(range(296, 305)) + [311, 312, 313],
            "visually_inspected_pages": [296, 300],
            "exact_used_locators": "VI(4.2)p296; VI(5.1)p300; VI Proposition8.9p312",
            "reading_limit": "No full-book audit or independent reconstruction of Hodge theory. Sections on primitive decomposition and Hard Lefschetz were opened for context; they are not substituted for an unstated general Hodge–Riemann source.",
        },
        "mathematical_deduction": "For a nonzero holomorphic2-form eta on a compact Kähler manifold of dimension b>=2, the orthonormal exterior basis and dV=Omega^b/b! give eta wedge conjugate(eta) wedge Omega^(b-2)=(b-2)!||eta||^2dV. Distinct basis pairs have no common complementary top-degree term. The diagonal pair contributes the displayed positive coefficient. Closedness makes the integral the cohomological pairing.",
        "exposure": "The Kuga–Satake proof had already been read. This is a new bounded primary-input opening and transparent short classical deduction, not a blind theorem reproof.",
        "controls": {"path": str(controls_path.relative_to(BASE)), "sha256": sha(controls_path), **data},
        "history_path": str(history.relative_to(BASE)),
        "before": before,
        "after": {str(p.relative_to(BASE)): sha(p) for p in (tex, bib)},
        "change_scope": "Inserted the explicit short deduction and exact citations after the existing nonvanishing equation; preserved every earlier proof line. Added only this bounded verification to the existing Demailly bibliography note.",
        "target": "proof:ch03-ks-geometric-cover;eq:ch03-ks-geometric-positive-pairing",
        "masters_modified": False,
        "new_formal_statement": False,
        "global_surface_candidate_promoted": False,
        "build_gate": "Both editions must be rebuilt and the affected layout reviewed before delivery of changed PDFs.",
    }
    with OUT.open("x") as stream:
        json.dump(receipt, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    note = (
        "\n## Holomorphic two-form positivity: exact source follow-up\n\n"
        + receipt["created_utc"] + ". The consolidation review identified an exact-locator gap in the new Kuga–Satake cover proof. "
        "The existing Demailly source was opened at VI(4.2)p296, VI(5.1)p300 and Proposition8.9p312, with the surrounding sections. "
        "The required(2,0) positivity follows by the short orthonormal-frame calculation now printed beside the pairing. "
        "An independently written exact Gaussian-integer exterior-algebra program verifies371 Gram entries in dimensions2–6 and rejects missing conjugation and an indefinite Hermitian form. "
        "These finite controls verify the normalization; they do not prove general Hodge theory. "
        "This is post-exposure source verification, not a new independent main-theorem proof. "
        "Receipt: records/CH03_HOLOMORPHIC_POSITIVITY_PRIMARY_ROOT.json.\n"
    )
    with (BASE / "records/HOW_THE_RUN_WORKED.md").open("a") as stream:
        stream.write(note)
    print(json.dumps({"receipt": str(OUT), "sha256": sha(OUT), "new_geometric_sha256": sha(tex), "created_utc": receipt["created_utc"]}))


if __name__ == "__main__":
    main()
