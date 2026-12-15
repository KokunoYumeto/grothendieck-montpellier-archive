"""Print the fixed library links in theorem headings; preserve mathematical text."""
from pathlib import Path
import csv
import re
from collections import defaultdict

TOME = Path(__file__).resolve().parents[1]
INDEX = TOME.parent.parent / "inputs/TOME_I_A/index/LIBRARY.tsv"
library = {r["eid"]: r for r in csv.DictReader(INDEX.open(), delimiter="\t")}
with (TOME / "LIBRARY_LINKS.tsv").open() as stream:
    reader = csv.DictReader(stream, delimiter="\t")
    fields, rows = reader.fieldnames, list(reader)

# These three newly derived statements have no fixed library number.
rows = [r for r in rows if r["library_number"] or r["eid"] in library]
by_label = defaultdict(set)
for row in rows:
    eid = row["eid"]
    # The explicitly named correction links to the original fixed result page.
    if eid == "E:OBJ_H037:h037-15-refined":
        eid = "E:OBJ_H037:h037-15"
    source = library[eid]
    seen = set()
    while source["survivor"]:
        assert source["eid"] not in seen, "Library survivor cycle"
        seen.add(source["eid"])
        source = library[source["survivor"]]
    row["library_number"] = source["library_number"]
    by_label[row["label"]].add((source["library_number"], source["url"]))

claims = {
    "c6adic:compatible-tuples": ("Lemma", "Stabilizing two generating tuples"),
    "c6ps:projective-separation": ("Lemma", "Separation of projective modules"),
    "c6ps:coefficient-map": ("Proposition", "Grothendieck's coefficient-map obstruction"),
    "c6ps:infinite-coefficients": ("Proposition", "Nonprojectivity from coefficient differentials"),
    "c6ps:formal-exponential": ("Lemma", "The formal exponential"),
    "c6ps:coefficient-adjustment": ("Lemma", "Adjusting the coefficient field of a lift"),
    "c6ps:zero-variable": ("Proposition", "The zero-variable boundary"),
}
allowed = {"theorem", "lemma", "proposition", "corollary", "example", "definition", "remark"}
found = defaultdict(int)
inserted = 0
for path in sorted((TOME / "chapters").glob("*.tex")):
    text = path.read_text()
    # Superseded, unlinked footer numbers; their fixed links now sit in headings.
    text = re.sub(r"% C2 LIBRARY START[^\n]*\n.*?% C2 LIBRARY END\n?", "", text, flags=re.S)
    for label, values in by_label.items():
        needle = "\\label{" + label + "}"
        if needle not in text:
            continue
        assert text.count(needle) == 1, (path, label)
        found[label] += 1
        link = ", ".join(
            "\\href{" + url.replace("#", "\\#") + "}{results library~" + number + "}"
            for number, url in sorted(values)
        )
        link = "{\\normalfont\\small " + link + "}"
        position = text.index(needle)
        if label in claims:
            kind, title = claims[label]
            start = text.rfind("\\numberedclaim", 0, position)
            if (start >= 0 and "\\label{" not in text[start:position]
                    and "\\paragraph{" not in text[start:position]
                    and text[start:position].strip().endswith("}")
                    and position - start < 1600):
                continue
            old_start = text.rfind("\\paragraph{", 0, position)
            if label == "c6adic:compatible-tuples":
                old_start = text.rfind("\\par\\medskip\\noindent\\textbf{", 0, position)
            assert old_start >= 0 and position - old_start < 200, (path, label)
            heading = "\\numberedclaim{" + kind + "}{" + title + "; " + link + "}\n"
            text = text[:old_start] + heading + text[position:]
            inserted += 1
            continue
        begin = list(re.finditer(r"\\begin\{([^}]+)\}", text[:position]))[-1]
        assert begin.group(1) in allowed, (path, label, begin.group(1))
        between = text[begin.end():position]
        if "results library~" in between:
            # A later exact alias may add another fixed library destination.
            relative = between.index("{\\normalfont\\small ")
            cursor, depth = relative, 0
            while cursor < len(between):
                char = between[cursor]
                if char == "{": depth += 1
                elif char == "}":
                    depth -= 1
                    if depth == 0:
                        cursor += 1
                        break
                cursor += 1
            assert depth == 0, (path, label)
            if between[relative:cursor] != link:
                left, right = begin.end() + relative, begin.end() + cursor
                text = text[:left] + link + text[right:]
                inserted += 1
            continue
        opening = begin.end()
        while text[opening].isspace():
            opening += 1
        if text[opening] == "[":
            cursor, braces, brackets = opening + 1, 0, 1
            while brackets:
                char = text[cursor]
                if cursor == 0 or text[cursor - 1] != "\\":
                    if char == "{": braces += 1
                    elif char == "}": braces -= 1
                    elif char == "[" and not braces: brackets += 1
                    elif char == "]" and not braces: brackets -= 1
                cursor += 1
            closing = cursor - 1
            text = text[:closing] + "; " + link + text[closing:]
        else:
            text = text[:begin.end()] + "[" + link + "]" + text[begin.end():]
        inserted += 1
    path.write_text(text)
assert set(found) == set(by_label), set(by_label) - set(found)
assert all(n == 1 for n in found.values()), dict(found)
with (TOME / "LIBRARY_LINKS.tsv").open("w", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
print(f"Printed {inserted} new heading links; {len(found)} linked results, {len(rows)} table rows.")
