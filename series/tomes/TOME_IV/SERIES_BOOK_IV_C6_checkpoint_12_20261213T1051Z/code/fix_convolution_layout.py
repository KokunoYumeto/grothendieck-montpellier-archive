"""Apply four exact layout repairs found by the first complete book build."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

R = Path(__file__).resolve().parents[1]
P = R / "chapters/06_convolution.tex"
receipt = R / "records/CONVOLUTION_LAYOUT_REPAIRS.json"
assert not receipt.exists()
before = P.read_text()
repairs = [
    (
        r""" X_i*X_j=kX_{i+j},\qquad
 X_i*(J-X_j)=k(J-X_{i+j}),\qquad
 (J-X_i)*(J-X_j)=(N-2k)J+kX_{i+j}.""",
        r""" \begin{aligned}
 X_i*X_j&=kX_{i+j},\\
 X_i*(J-X_j)&=k(J-X_{i+j}),\\
 (J-X_i)*(J-X_j)&=(N-2k)J+kX_{i+j}.
 \end{aligned}""",
    ),
    (
        r""" E_i=[-i,i]\ (0\le i\le m),\qquad
 F_j=[m-j,m+1+j]\ (0\le j<m),\qquad F_m=C_N.""",
        r""" \begin{aligned}
 E_i&=[-i,i]\ (0\le i\le m),\\
 F_j&=[m-j,m+1+j]\ (0\le j<m),\qquad F_m=C_N.
 \end{aligned}""",
    ),
    (
        r""" \sum_x(w(x)-t)_+=ab-\sum_x\min\{w(x),t\},\qquad
 M_k(w)=\min_{t\geq0}\left(kt+\sum_x(w(x)-t)_+\right).""",
        r""" \begin{aligned}
 \sum_x(w(x)-t)_+&=ab-\sum_x\min\{w(x),t\},\\
 M_k(w)&=\min_{t\geq0}\left(kt+\sum_x(w(x)-t)_+\right).
 \end{aligned}""",
    ),
]

def displayed_symbols(text):
    for token in [r"\begin{aligned}", r"\end{aligned}", r"\qquad", r"\\", "&"]:
        text = text.replace(token, "")
    return re.sub(r"\s", "", text)

after = before
for old, new in repairs:
    assert after.count(old) == 1
    assert displayed_symbols(old) == displayed_symbols(new)
    after = after.replace(old, new, 1)
old_title = "Elementary abelian two-groups, after Huczynska--Rakhmonov--Yip"
new_title = "Elementary abelian two-groups"
assert after.count(old_title) == 1
after = after.replace(old_title, new_title, 1)
credit = r"""The setwise theorem and common-order conclusion are
Huczynska--Rakhmonov--Yip, Theorem~1.3, Section~3, and
Proposition~4.6 \cite{ConvHRY2026}. The compression argument below
is their human proof; the explicit core data are checked here."""
assert credit in before and credit in after
P.write_text(after)
record = {
    "at": datetime.now(timezone.utc).isoformat(),
    "who": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root",
    "before_sha256": hashlib.sha256(before.encode()).hexdigest(),
    "after_sha256": hashlib.sha256(after.encode()).hexdigest(),
    "display_repairs": [{"before": a, "after": b} for a, b in repairs],
    "exact_display_symbol_identity": True,
    "display_identity_map": "Delete only aligned wrappers, alignment markers, row separators, qquad spacing and whitespace from each exact recorded before/after pair; every remaining symbol agrees.",
    "caption_repair": {"before": old_title, "after": new_title},
    "credit_paragraph_preserved_byte_for_byte": credit,
    "scope": "Three display line breaks and one shorter caption; all displayed equations, ranges, surrounding hypotheses, proof prose and the exact human source credit are preserved.",
}
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({key: value for key, value in record.items()
                  if key not in {"display_repairs", "credit_paragraph_preserved_byte_for_byte"}}, indent=2))
