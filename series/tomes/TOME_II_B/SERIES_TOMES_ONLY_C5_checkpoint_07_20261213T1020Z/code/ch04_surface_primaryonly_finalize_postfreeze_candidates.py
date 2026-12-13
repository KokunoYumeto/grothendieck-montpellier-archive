#!/usr/bin/env python3
"""Preserve first drafts, apply scoped presentation fixes, and check structure.

This script touches only this worker's postfreeze candidates and receipts.
It does not compile, integrate, or modify the shared bibliography.
"""
from pathlib import Path
import hashlib
import json
import re
import datetime

ROOT = Path("/workspace/scratch/5bf771930fc0/TOME_II_B")
REC = ROOT / "records/derivations"
CODE = ROOT / "code"
hilbert = CODE / "ch04_surface_primaryonly_hilbert_alternative_postfreeze.tex"
geometric = CODE / "ch04_surface_primaryonly_geometric_tate_postfreeze.tex"

for p in (hilbert, geometric):
    dest = REC / (p.stem + "_v1.tex")
    if not dest.exists():
        dest.write_bytes(p.read_bytes())

s = hilbert.read_text()
s = s.replace(
    r" Y\in|dL|_V|,",
    r" Y\in|d(L|_V)|,",
)
s = s.replace(
    r" \longrightarrow1" + "\n"
    r" \qquad" + "\n"
    r" \citep[IX, Theorem~6.1, p.~253]{CH04surfSGA1}." + "\n"
    r"\]",
    r" \longrightarrow1." + "\n"
    r"\]" + "\n"
    r"This is \citet[IX, Theorem~6.1, p.~253]{CH04surfSGA1}.",
)
s = s.replace(
    "The usual projective finite-group quotient construction, or the ample\n"
    "line bundle constructed below, gives projectivity.  Geometric\n",
    "For the projective quotient construction, tensor an ample line bundle\n"
    "on \(B\) with its translate to obtain an equivariant ample line bundle.\n"
    "Its invariant section ring defines the quotient: an orbit polynomial\n"
    "makes each section integral over the invariant ring, and products of\n"
    "sections give invariant sections nonvanishing on finite orbits.\n"
    "Thus the quotient is projective, and the local calculations identify\n"
    "it with the length-two Hilbert functor.  Geometric\n",
)
s = s.replace(
    r"\label{rem:ch04-surface-hilbert-chow-descent}" + "\n"
    "The geometric cover statement",
    r"\label{rem:ch04-surface-hilbert-chow-descent}" + "\n"
    r"\proofidea" + "\n"
    "A cover descends through Hilbert--Chow by its Stein factor.\n"
    r"\begin{enumerate}" + "\n"
    r"\item Count the connected components above each geometric fibre." + "\n"
    r"\item Use normality over a strict henselian local ring to identify" + "\n"
    "every rank-one Stein factor with that ring.\n"
    r"\item Recover the original cover by pullback and normality." + "\n"
    r"\end{enumerate}" + "\n"
    "The geometric cover statement",
)
s = s.replace(
    "point or\n"
    r"\(\mathbf P^1\).  A degree-\(n\)",
    "point or\n"
    r"\(\mathbf P^1\); the latter has no nontrivial connected finite etale" + "\n"
    r"cover \citep[IX, Corollary~5.5, p.~249]{CH04surfSGA1}." + "\n"
    r"A degree-\(n\)",
)
s = s.replace(
    "Its Stein factor over the symmetric square is finite and normal.\n",
    "Its Stein factor over the symmetric square is finite and normal\n"
    r"\citep[III, 4.3.1--4.3.2, p.~131]{CH04surfEGAIII}." + "\n",
)
s = s.replace(
    r"\end{lemma}" + "\n\n"
    r"\begin{proof}" + "\n"
    "A class in the kernel is an additive-group torsor",
    r"\end{lemma}" + "\n\n"
    r"\proofidea" + "\n"
    "Translate a trivialized additive torsor into a constant cocycle.\n"
    r"\begin{enumerate}" + "\n"
    r"\item Describe the action in a trivialization by constants." + "\n"
    r"\item Use fixed points to make those constants vanish on generators." + "\n"
    r"\item Descend the resulting invariant section through the quotient." + "\n"
    r"\end{enumerate}" + "\n\n"
    r"\begin{proof}" + "\n"
    "A class in the kernel is an additive-group torsor",
)
s = s.replace(
    r"\begin{proof}[Proof of Proposition~\ref{prop:ch04-surface-hilbert-correspondence}]",
    r"\proofidea" + "\n"
    "The two correspondences are adjoint for the surface pairings.\n"
    r"\begin{enumerate}" + "\n"
    r"\item Insert the complete-intersection class \(md\,f^*A^2\)." + "\n"
    r"\item Apply the Hilbert-square pairing to compute \(vu\)." + "\n"
    r"\item Represent the fixed class on \(Y\), then push back and remove" + "\n"
    "the known ample-divisor term over the original field.\n"
    r"\end{enumerate}" + "\n\n"
    r"\begin{proof}[Proof of Proposition~\ref{prop:ch04-surface-hilbert-correspondence}]",
)
hilbert.write_text(s)

s = geometric.read_text().replace(
    r"For \(p:S_{k'}\longrightarrow S\), pushforward",
    r"For \(\rho:S_{k'}\longrightarrow S\), pushforward",
)
geometric.write_text(s)

def structural_check(p):
    data = p.read_bytes()
    text = data.decode()
    plain = "\n".join(line.split("%", 1)[0] for line in text.splitlines())
    stack = []
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", plain):
        kind, env = m.groups()
        if kind == "begin":
            stack.append(env)
        else:
            if not stack or stack.pop() != env:
                raise RuntimeError(f"Unbalanced environment in {p}: {m.group()}")
    if stack:
        raise RuntimeError(f"Unclosed environments in {p}: {stack}")
    labels = re.findall(r"\\label\{([^}]+)\}", plain)
    if len(labels) != len(set(labels)):
        raise RuntimeError(f"Duplicate labels in {p}")
    if r"\chapter" in plain or r"\section{" in plain:
        raise RuntimeError(f"Fragment has an unintended top-level heading: {p}")
    if re.search(r"\\\[[\s\S]*?\\cite[p|t][\s\S]*?\\\]", plain):
        # Check each actual display separately; the broad regex may span displays.
        for disp in re.findall(r"\\\[([\s\S]*?)\\\]", plain):
            if r"\citep" in disp or r"\citet" in disp:
                raise RuntimeError(f"Citation inside display math in {p}")
    braces = 0
    for m in re.finditer(r"(?<!\\)[{}]", plain):
        braces += 1 if m.group() == "{" else -1
        if braces < 0:
            raise RuntimeError(f"Closing brace without opener in {p}")
    if braces:
        raise RuntimeError(f"Unbalanced braces in {p}: {braces}")
    cites = sorted(set(k.strip() for m in
        re.finditer(r"\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}", plain)
        for k in m.group(1).split(",")))
    return {
        "path": str(p), "sha256": hashlib.sha256(data).hexdigest(),
        "bytes": len(data), "labels": labels, "citation_keys": cites,
        "proof_mechanisms": plain.count(r"\proofidea"),
        "proof_environments": len(re.findall(r"\\begin\{proof\}", plain)),
        "structure_check": "passed",
    }

results = [structural_check(p) for p in (hilbert, geometric)]
main = ROOT / "chapters/04_surface_reduction.tex"
main_sha = hashlib.sha256(main.read_bytes()).hexdigest()
assert main_sha == "1f1074258af5681aad46d846cd6d4d191d98f71d3d04a9cd2b4ab7f6c812a33c"
all_labels = []
for p in (main, hilbert, geometric):
    all_labels.extend(re.findall(r"\\label\{([^}]+)\}", p.read_text()))
assert len(all_labels) == len(set(all_labels))
receipt = {
    "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "phase": "POSTFREEZE_CANDIDATE_PRESENTATION_CHECK",
    "results": results, "unchanged_main_candidate_sha256": main_sha,
    "shared_wrapper_bibliography_and_masters_edited": False,
    "compiled": False,
    "verification_scope": "Environment/brace balance, distinct labels, heading scope, citation inventory, and unchanged main proof; no mathematical proof assistant or TeX build.",
}
out = REC / "ch04_surface_primaryonly_postfreeze_candidates_receipt_v2.json"
out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
print(json.dumps(receipt, sort_keys=True))
