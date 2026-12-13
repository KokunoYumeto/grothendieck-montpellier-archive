"""Complete two exact inherited clauses and prepare reviewed library annotations."""
from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "chapters/03_regular.tex"
text = CHAPTER.read_text()
before = hashlib.sha256(text.encode()).hexdigest()

statement = r"""Projectivizing \(M(v)\) identifies exactly all unit multiples of the primitive column. The natural quotient chain is
\[
 \operatorname{Prim}(A_N^2)/\{1,-1\}\longrightarrow
 \operatorname{Prim}(A_N^2)/\mu_2(A_N)\longrightarrow
 \operatorname{Prim}(A_N^2)/A_N^\times,
 \qquad \mu_2(A_N)=\{u:u^2=1\}.
\]
The kernel of \(\SL_2(A_N)/\{I,-I\}\to\operatorname{Ad}(\SL_2(A_N))\) is \(\mu_2(A_N)/\{1,-1\}\). At \(N=15\), the three displayed sets have \(96,48,24\) elements, while these two groups have orders \(1440,720\), respectively.
"""
proof = r"""For the projective assertion, an equality \(M(w)=\lambda M(v)\) with a unit \(\lambda\) gives the same image summand, hence \(w=uv\) with \(u\) a unit. Conversely \(M(uv)=u^2M(v)\), so every such multiple has the same projective class. This proves the stated quotient chain as actual maps preserving the primitive-column representative. The scalar-kernel computation of Lemma~\ref{rf:lem-ring-adjoint-group}, restricted to determinant one and then divided by the global signs, gives the asserted group kernel. Multiplication by units acts freely on primitive columns: from \(uv=v\), a linear functional taking \(v\) to one gives \(u=1\). At level fifteen, \(J_2(15)=192\), \(|\mu_2(A_{15})|=4\), and \(|A_{15}^{\times}|=8\), giving the three counts. The group orders are \(15\cdot192/2=1440\) and \(15\cdot192/4=720\).
"""
start = text.index("Projectivizing ")
end = text.index(r"\end{lemma}", start)
text = text[:start] + statement + text[end:]
start = text.index("For the projective assertion, an equality ")
end = text.index(r"\end{proof}", start)
text = text[:start] + proof + text[end:]
assert "\t" not in text

old = r"Let \(m\ge2\) and let \(W_\tau\)"
assert text.count(old) == 1
text = text.replace(old, r"Let \(m\ge1\) and let \(W_\tau\)")
rank_one = r"""\paragraph{The rank-one case.}
For \(m=1\), the same statements include the unique pinned action \(z\mapsto1-z\), with parameter scheme \(\Spec\Z\). In the quadratic formulas the products are empty, so
\[
 q=z^2,\qquad f=z^2-z,\qquad
 \det H=2,\quad\det K=-1,\quad\Delta_q=1,\quad\Delta_F=-1.
\]
Indeed, the two flag-frame points are \(0,1\), and their interchange is the unique affine involution moving them. For a quadratic polynomial \(az^2+bz+d\), invariance under that interchange is \((a+b)(1-2z)=0\), hence \(b=-a\) by the constant coefficient. The direction projective quadric is empty: in its only projective chart \(z\) is invertible and \(z^2=0\). The compactification \(z(z-t)=0\) consists of the disjoint sections \([t:z]=[1:0],[1:1]\); their defining linear forms are an invertible coordinate pair. Its centre equation is \(2o=1\). The finite-face incidence criterion uses the same direct-summand and minor argument in this rank, including the two distinct point sections. Thus the normal-form, invariant-polynomial, smoothness and finite-incidence statements include \(m=1\).

"""
marker = r"\section{Universal incidence for the nine integral models}"
assert text.count(marker) == 1
text = text.replace(marker, rank_one + marker)
math_hash = hashlib.sha256(text.encode()).hexdigest()

with (ROOT.parent / "work_analysis/regular_figures/CHAPTER_LIBRARY_LINK_CANDIDATES.tsv").open(newline="") as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
links = defaultdict(dict)
for row in rows:
    links[row["label"]][row["library_number"]] = row["url"]
assert r"\resultid{" not in text
for label, entries in links.items():
    marker = r"\label{" + label + "}"
    assert text.count(marker) == 1, label
    position = text.index(marker)
    end_of_line = text.index("\n", position) + 1
    content = "; ".join(
        r"\href{" + url.replace("#", r"\#") + "}{results library " + number + "}"
        for number, url in sorted(entries.items(), key=lambda item: tuple(map(int, item[0].split("."))))
    )
    text = text[:end_of_line] + r"\resultid{" + content + "}\n" + text[end_of_line:]
assert hashlib.sha256(re.sub(r"^\\resultid\{.*\}\n", "", text, flags=re.M).encode()).hexdigest() == math_hash
CHAPTER.write_text(text)
receipt = {
    "at": datetime.now(timezone.utc).isoformat(),
    "who": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root",
    "before_sha256": before,
    "chapter_sha256": hashlib.sha256(CHAPTER.read_bytes()).hexdigest(),
    "mathematical_text_sha256_excluding_resultid_lines": math_hash,
    "changes": [
        "Restored the LaTeX escaping in the just-inserted exact adjoint-quotient clause and proof; no failed insertion was compiled or admitted.",
        "Extended the declared rank range to m>=1 and printed all rank-one formulas, direct proofs, empty direction quadric, two compactified sections and centre equation.",
        "Inserted exact results-library annotations after complete label lines, preserving aliases."
    ],
    "scope_rows_completed": ["IV-I-05428", "IV-I-05738", "IV-I-05736", "IV-I-05740", "IV-I-05732"],
    "library_link_rows": len(rows),
    "linked_labels": len(links),
    "inventory_changes": 0
}
(ROOT / "records/REGULAR_SCOPE_COMPLETION_FINAL.json").write_text(json.dumps(receipt, indent=2) + "\n")
(ROOT / "records/REGULAR_LINK_PREPARATION.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
