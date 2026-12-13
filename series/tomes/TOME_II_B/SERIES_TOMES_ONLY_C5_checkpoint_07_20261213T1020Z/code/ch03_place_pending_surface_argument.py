"""Preserve the complete surface argument, explicitly pending independent verification.

No inventory admission is performed here.  The four global assertions receive
an honest proposed-statement environment; all local proof bodies are preserved.
"""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "records/CH03_PENDING_SURFACE_ARGUMENT_INTEGRATION.json"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    assert not OUT.exists(), "This append-only integration has already run"
    tex = BASE / "chapters/03_surface_zero_cycles.tex"
    wrapper = BASE / "chapters/03_chow_relations.tex"
    preamble = BASE / "PREAMBLE.tex"
    bib = BASE / "TOME_references.bib"
    assert sha(tex) == "83cd86d3f517dbf74da8f271fb7c11161aeb5a8b3580a0b74299511d83ad9210"
    original = tex.read_text()
    old_wrapper = wrapper.read_text()
    old_preamble = preamble.read_text()
    old_bib = bib.read_text()
    global_labels = [
        "thm:ch03-surface-integral-degree",
        "cor:ch03-surface-pg-zero-albanese",
        "thm:ch03-surface-chow-relation",
        "cor:ch03-surface-tate-consequences",
    ]
    text = original.replace(
        r"\section{Zero-cycles on surfaces with vanishing geometric genus}",
        r"\section{Proposed surface argument: verification incomplete}", 1)
    intro_old = "kernel. We construct instead a relation in the Chow group of the square,\nwith a nonzero diagonal coefficient."
    intro_new = "kernel. The proposed argument constructs a relation in the Chow group\nof the square, with a nonzero diagonal coefficient."
    assert intro_old in text
    text = text.replace(intro_old, intro_new, 1)
    boundary = r"""
\paragraph{Status of the global assertions.}
\label{scope:ch03-surface-verification}
The degree isomorphism, its Albanese extension and the resulting
motivic conclusions are \emph{open in this tome}. The full argument
is retained below, including its separately checked local results.
The required independent reconstruction of the main assertion from
its statement alone has not been achieved. Targeted comparisons
have not identified a contradictory equality, but they do not supply
that missing verification.

The remaining verification concerns the complete passage from the
actual determinant-fixed virtual class, through the Chow identity
with two retained surface factors and its selected coefficient,
to a nonzero diagonal relation for every surface in the stated
scope. In particular, the local obstruction-theoretic constructions,
the marked recursion and the conditional coefficient calculation
are not separately being declared false or unchecked. The four
global proposed statements are not used as established results.

"""
    first = text.index(r"\begin{theorem}")
    text = text[:first] + boundary + text[first:]
    for label in global_labels:
        marker = "\\label{" + label + "}"
        pos = text.index(marker)
        begin = text.rfind(r"\begin{", 0, pos)
        env_match = re.match(r"\\begin\{(theorem|corollary)\}", text[begin:])
        assert env_match, label
        env = env_match.group(1)
        ending = text.index("\\end{" + env + "}", pos)
        block = text[begin:ending + len("\\end{" + env + "}")]
        block = block.replace("\\begin{" + env + "}", r"\begin{proposal}", 1)
        block = block.replace("\\end{" + env + "}", r"\end{proposal}", 1)
        block = block.replace(marker + "\n", marker + "\n\\textbf{Status: open in this tome.}\\par\n", 1)
        text = text[:begin] + block + text[ending + len("\\end{" + env + "}"):]
    formal_pattern = re.compile(r"\\begin\{(lemma|proposition|theorem|corollary|proposal)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}.*?\\end\{\1\}", re.S)
    formal = list(formal_pattern.finditer(text))
    assert len(formal) == 19, len(formal)
    anchors = {}
    insertions = []
    for item in formal:
        label = item.group(2)
        anchor = "proof:" + label.split(":", 1)[1]
        assert anchor not in text
        if label == global_labels[0]:
            target = r"\begin{proof}[Proof of Theorem~\ref{thm:ch03-surface-integral-degree}]"
            start = text.index(target)
        elif label == global_labels[1]:
            target = r"\begin{proof}[Proof of Corollary~\ref{cor:ch03-surface-pg-zero-albanese}]"
            start = text.index(target)
        else:
            start = text.index(r"\begin{proof}", item.end())
            target_match = re.match(r"\\begin\{proof\}(?:\[[^\]]*\])?", text[start:])
            assert target_match
            target = target_match.group(0)
            next_formal = formal_pattern.search(text, item.end())
            assert next_formal is None or start < next_formal.start(), label
        insertions.append((start + len(target), "\n\\label{" + anchor + "}"))
        anchors[label] = anchor
    assert len({p for p, _ in insertions}) == 19
    for position, addition in sorted(insertions, reverse=True):
        text = text[:position] + addition + text[position:]
    text = text.replace(r"\begin{proof}[Proof of Theorem~\ref{thm:ch03-surface-integral-degree}]",
                        r"\begin{proof}[Proposed proof of Statement~\ref{thm:ch03-surface-integral-degree}]", 1)
    text = text.replace(r"\begin{proof}[Proof of Corollary~\ref{cor:ch03-surface-pg-zero-albanese}]",
                        r"\begin{proof}[Proposed proof of Statement~\ref{cor:ch03-surface-pg-zero-albanese}]", 1)
    proof_pattern = re.compile(r"\\begin\{proof\}(?:\[[^\]]*\])?(.*?)\\end\{proof\}", re.S)
    old_bodies = proof_pattern.findall(original)
    new_bodies = [re.sub(r"\n\\label\{proof:ch03-surface-[^}]+\}", "", body, count=1)
                  for body in proof_pattern.findall(text)]
    assert len(old_bodies) == len(new_bodies) == 19
    assert old_bodies == new_bodies, "A mathematical proof body changed"
    preamble_marker = r"\newtheorem{definition}[theorem]{Definition}"
    assert old_preamble.count(preamble_marker) == 1
    assert r"\newtheorem{proposal}" not in old_preamble
    new_preamble = old_preamble.replace(preamble_marker,
        preamble_marker + "\n" + r"\newtheorem{proposal}[theorem]{Proposed statement}", 1)
    pending_marker = r"\paragraph{The proposed global surface route.}"
    assert old_wrapper.count(pending_marker) == 1
    pending_start = old_wrapper.index(pending_marker)
    new_wrapper = old_wrapper[:pending_start] + r"""\paragraph{The proposed global surface route.}
The complete fixed-determinant Quot argument follows in a separate
section of this unresolved part. Its local geometric constructions
and distinct proofs are retained, but the global degree, Albanese
and motivic assertions remain open under the verification condition
stated in Section~\ref{sec:ch03-surface-zero-cycles}.
The conditional ordered coefficients $6$ and $6$ in
Proposition~\ref{prop:ch03-quot-middle-six-twelve} retain their
proved scope; they are not alone a global diagonal relation.

\input{chapters/03_surface_zero_cycles}
"""
    assert "@article{CH03-BlochKnudsenMumford1976," not in old_bib
    fragment = (BASE / "records/CH03_SURFACE_FAMILY_METHOD_REFERENCES_PROPOSED_2026-12-05.bib").read_text()
    fragment = fragment[fragment.index("@article{"):].strip()
    assert fragment.endswith("}")
    fragment = fragment[:-1].rstrip() + ",\n" + (
        "  note = {verified: Published source opened by the separately recorded local-obstruction reviewer, "
        "selected passages on pp.22--29 (p.29 partial), with pp.24--25 visually inspected. "
        "Definition1 and Theorem1, pp.23--26, and Proposition2, p.27, supply determinant compatibility "
        "with exact sequences, base change and homotopic quasi-isomorphisms. "
        "No full determinant-theorem proof audit is claimed. The cofactor lemma is a separate "
        "derivation, not a quoted theorem from this source.}\n}"
    )
    new_bib = old_bib.rstrip() + "\n\n" + fragment + "\n"
    stamp = datetime.now(timezone.utc).isoformat()
    history = BASE / "records/history/ch03_before_pending_surface_placement"
    history.mkdir(exist_ok=False)
    paths = [tex, wrapper, preamble, bib]
    before = {str(p.relative_to(BASE)): sha(p) for p in paths}
    for path in paths:
        (history / path.name).write_bytes(path.read_bytes())
    decision = (
        "\n## D016 — Complete proposed proof with an unmet independent-check requirement\n\n"
        + stamp + ". Conditions1 and5 require preservation and separate placement of all proposed proofs; "
        "condition4 requires a separate worker to reconstruct each main theorem from its statement alone. "
        "Three strict attempts at the global pg=0 surface theorem did not produce such a proof. "
        "The subsequent, explicitly exposed local and global audits are not relabelled as strict reproofs. "
        "They have not identified a concrete contradictory equality. Options were omission, promotion despite "
        "the unmet check, indefinite exclusion from the printed tome, or full printing with an explicit "
        "verification boundary. We choose the last: preserve the complete proposed argument at the end of "
        "the chapter, keep its separately checked local results and all historical checks, and print the "
        "degree, Albanese, global Chow relation and motivic assertions as OPEN proposed statements. "
        "The gap is the missing independent reconstruction of the assembled global argument, not an invented "
        "mathematical counterexample or a claim that every local step is unchecked. None of its global "
        "conclusions is used as established. This same distinction governs any comparable main assertion: "
        "record unsuccessful strict attempts and exposed audits separately, preserve the complete argument, "
        "and do not certify the assertion until its required check succeeds. Chapter admission still requires "
        "the actual occurrence application, final compilation, backlinks and layout review.\n"
    )
    with (BASE / "OPEN_DECISIONS.md").open("a") as stream:
        stream.write(decision)
    for path, content in [(tex, text), (wrapper, new_wrapper), (preamble, new_preamble), (bib, new_bib)]:
        path.write_text(content)
    receipt = {
        "created_utc": stamp,
        "actor": "/root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed",
        "human_checked": False,
        "decision": "OPEN_DECISIONS.md:D016",
        "history_path": str(history.relative_to(BASE)),
        "before": before,
        "after": {str(p.relative_to(BASE)): sha(p) for p in paths},
        "global_open_proposals": global_labels,
        "local_environments_with_their_existing_checks_retained": 15,
        "proof_anchors": anchors,
        "all_19_mathematical_proof_bodies_exactly_preserved": True,
        "mathematical_statement_content_changed": False,
        "new_bibliography_key": "CH03-BlochKnudsenMumford1976",
        "primary_reading_receipt": "code/ch03_blind_surface_local_obstruction_primary_audit_receipt_2026-12-05.json",
        "strict_main_reproofs_succeeded": 0,
        "strict_main_reproofs_unsuccessful": 3,
        "exposed_audits_promoted_to_strict": False,
        "chapter_admitted": False,
        "masters_modified": False,
        "required_followup": "Finding entries, occurrence-specific pending dispositions, final build and page/backlink/layout review remain required.",
    }
    with OUT.open("x") as stream:
        json.dump(receipt, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    note = (
        "\n## Full surface argument retained with its exact verification boundary\n\n"
        + stamp + ". The three strict unsuccessful main-theorem reconstructions remain unsuccessful. "
        "The local proof reconstructions, primary checks and later exposed global comparisons are preserved "
        "with their actual scope. DecisionD016 places the complete argument in the end-of-chapter unresolved "
        "part, retaining all19 mathematical proof bodies and adding exact proof anchors. "
        "The four global assertions are displayed as OPEN proposed statements;15 local lemmas/propositions "
        "retain their earlier checks. This is placement of unresolved work, not a claimed new proof of Bloch's "
        "surface assertion. The monograph has not yet been rebuilt or the chapter admitted. "
        "Receipt: records/CH03_PENDING_SURFACE_ARGUMENT_INTEGRATION.json.\n"
    )
    with (BASE / "records/HOW_THE_RUN_WORKED.md").open("a") as stream:
        stream.write(note)
    with (BASE / "REPORT.md").open("a") as stream:
        stream.write(note)
    print(json.dumps({"receipt": str(OUT), "sha256": sha(OUT), "candidate_sha256": sha(tex), "created_utc": stamp}))


if __name__ == "__main__":
    main()
