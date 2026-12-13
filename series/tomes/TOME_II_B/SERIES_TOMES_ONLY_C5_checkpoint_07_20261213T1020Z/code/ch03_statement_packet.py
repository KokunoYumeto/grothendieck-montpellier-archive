#!/usr/bin/env python3
"""Extract exact Chapter 3 Theorem A/B setup and statements, never proof bodies.

Source bytes are read mechanically. Only the listed safe line ranges are
included in the packet. Refuse any range containing a proof environment.
"""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'TOME_II_B/records/research'
CAN = ROOT / 'source/volumes/VOL_III_A_MOTIVES/papers/chow_relations/VOL_III_A_MOTIVES_papers_chow_relations.tex'
DRAFT = ROOT / 'source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_chow_relations.tex'
EXPECTED = {
    CAN: 'aefb6e9e1fce0fa7f3995fcf1b3dc6b0b5298ed7b3405b2bbb0f9e1e7272942c',
    DRAFT: '8e74471a009c89b857b3b59904bc433c83a18f9a1123dab21f1e7720ac7aaa8a',
}
RANGES = [
    ('Setup: varieties, rational source ring, V, trace forms and bending', CAN, 55, 67, 'definitions'),
    ('Theorem A: full canonical statement', CAN, 68, 130, 'main theorem statement'),
    ('Known pure-super tensor input: statement only', DRAFT, 486, 501, 'cited input statement'),
    ('Unnormalized Young operator convention', DRAFT, 505, 515, 'definition'),
    ('Supporting exact-lifting lemma: statement only, not assumed proved', CAN, 283, 307, 'supporting lemma statement'),
    ('Rational-table convention', DRAFT, 727, 731, 'definition'),
    ('Controlled bad-sequence definitions', DRAFT, 736, 748, 'definitions'),
    ('Supporting elimination lemma: statement only, not assumed proved', DRAFT, 750, 757, 'supporting lemma statement'),
    ('Theorem B: full canonical statement', CAN, 154, 180, 'main theorem statement'),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    contents = {}
    for path, digest in EXPECTED.items():
        data = path.read_bytes()
        if sha(data) != digest:
            raise ValueError(f'Source version changed: {path}')
        contents[path] = data.decode().splitlines()
    rows = []
    for title, path, lo, hi, kind in RANGES:
        body = '\n'.join(contents[path][lo-1:hi])
        if '\\begin{proof}' in body or '\\end{proof}' in body:
            raise ValueError(f'Proof boundary in supposedly safe range: {path}:{lo}-{hi}')
        rows.append({'title': title, 'source_path': str(path.relative_to(ROOT)),
                     'source_sha256': EXPECTED[path], 'first_line': lo,
                     'last_line': hi, 'kind': kind, 'text': body})
    OUT.mkdir(parents=True, exist_ok=True)
    header = '''# Chapter 3: exact statement/setup packet for Theorems A and B

This packet contains definitions and theorem/lemma statements only. No inherited
proof body is included. The two supporting lemmas are obligations to verify,
not extra axioms licensed by their inclusion. The cited pure-super tensor theorem
may be checked in primary literature. All permutations on realizations use the
Koszul symmetry, and morphisms of superspaces are even.

The chapter name in `TOME_PLAN.md` is **Chow groups of geometric families,
surfaces and K3 varieties**. Theorem A is the initial general finite-relation
target; Theorem B is its explicit uniform bound. This packet does not promote
either assertion to a checked result.

## Exact source and inventory identities

| Target | Canonical label | Exact index occurrences | Draft result-table identifier |
|---|---|---|---|
| Theorem A | `thm-chow-finite-unconditional-criterion` | `E:VOL_III_A_MOTIVES:thm-chow-finite-unconditional-criterion` at index line7143 (`IDX-07142`); `E:VOL_III_A_MOTIVES_papers:thm-chow-finite-unconditional-criterion` at line7925 (`IDX-07924`) | `E:IIIA_08_CHOW:thm-chow-finite-unconditional-criterion` |
| Theorem B | `thm-chow-uniform-arity-bound` | `E:VOL_III_A_MOTIVES:thm-chow-uniform-arity-bound` at line7144 (`IDX-07143`); `E:VOL_III_A_MOTIVES_papers:thm-chow-uniform-arity-bound` at line7927 (`IDX-07926`) | `E:IIIA_08_CHOW:thm-chow-uniform-arity-bound` |
| Exact lifting | `lem-chow-covariant-polynomial-lifting` | `E:VOL_III_A_MOTIVES:lem-chow-covariant-polynomial-lifting` at line6592 (`IDX-06591`); `E:VOL_III_A_MOTIVES_papers:lem-chow-covariant-polynomial-lifting` at line7441 (`IDX-07440`) | `E:IIIA_08_CHOW:lem-chow-covariant-polynomial-lifting` |

The `E:IIIA_08_CHOW` identifiers are result-table aliases; they are not silently
substituted for the different exact inventory EIDs. Original indexed locators
refer to older archive paths; the readable canonical path and its hash appear
with each extracted range below. Equality of theorem scope does not identify
all versioned proof bodies.

## Exposure limits

The packet preparer previously read Chapter1 Frobenius/correspondence/bending
arguments and routing summaries for some Chapter3 geometric cases. The preparer
has not read the inherited TheoremA, TheoremB, or exact-lifting proof during this
task. Mechanical extraction loads source bytes but exposes only the displayed
statement/setup ranges. No inherited audit conclusions or proof methods are
included in this packet. Each worker must retain their own prior exposure
record; this packet cannot create a wholly blind status retroactively.

## Notation guide

`CH` denotes Chow groups, with rational coefficients wherever subscript Q occurs.
`A=h(X)` is the rational Chow motive; `L=Q(-n)` is the even top Tate line.
`epsilon` is trace after multiplication by the degree-one mark, with the Tate
twist cancelled. `pi=id-eta epsilon` is a projector, and `V` is its image.
`kappa_m` is the trace of the m-fold product restricted to V in each slot.
`a,b` are the dimensions of even and odd Weil cohomology. The exact theorem
below concerns the rational cycle ring mapped into K-cohomology; it does not
extend the Chow source to K. The finite expressions P_nu use only tensor
products, permutations, and rational linear combinations of kappa_1,...,kappa_2n.
Effective construction requires an exact finite presentation of the Q-algebra
generated by the structure constants; an unspecified coefficient field gives
only an existence assertion.
'''
    sections = [header]
    for row in rows:
        sections += [f'\n## {row["title"]}\n',
                     f'Locator: `{row["source_path"]}:{row["first_line"]}–{row["last_line"]}`. '
                     f'SHA256 `{row["source_sha256"]}`.\n',
                     '```latex\n' + row['text'] + '\n```\n']
    packet = OUT / 'CH03_THEOREM_AB_STATEMENTS_ONLY.md'
    packet.write_text('\n'.join(sections))
    table = OUT / 'CH03_THEOREM_AB_STATEMENT_RANGES.tsv'
    with table.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t')
        writer.writeheader(); writer.writerows(rows)
    receipt = {'created_utc': datetime.now(timezone.utc).isoformat(),
               'packet': str(packet.relative_to(ROOT)), 'packet_sha256': sha(packet.read_bytes()),
               'range_table': str(table.relative_to(ROOT)), 'range_count': len(rows),
               'proof_bodies_included': False,
               'source_hashes': {str(p.relative_to(ROOT)): h for p,h in EXPECTED.items()}}
    (OUT / 'CH03_THEOREM_AB_PACKET_RECEIPT.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt))


if __name__ == '__main__':
    main()
