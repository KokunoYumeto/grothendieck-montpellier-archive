"""Give source marks persistent IDs and explicitly project uncertainty choices.

This changes only generated book markup.  The diplomatic source remains intact.
The full argument of every uncertainty is retained alongside its reading form.
"""
from __future__ import annotations

import collections
import re

import archive_walker as walker

LINKED = {"unsure", "illegible", "scanpage", "mspage"}
TRACKED = LINKED | {"deleted", "xout", "overtyped", "ArchiveFullBlock"}
FORMATTING = {"text", "textrm", "textit", "textbf", "textsf", "emph", "mathrm", "mathit", "mathbf", "mathsf", "mathcal", "mathbb"}


def alternative_bar(argument: str, mode: str):
    """First top-level alternative bar; math delimited inside text is opaque.

    In mathematical mode, top-level bars follow the archive's explicit
    alternative convention.  This routine makes no new absolute-value reading.
    """
    candidates = walker.top_level_bars(argument)
    if mode == "math":
        return candidates[0] if candidates else None
    math = False
    i = 0
    eligible = set(candidates)
    while i < len(argument):
        if argument[i] == "%":
            j = argument.find("\n", i)
            i = len(argument) if j < 0 else j + 1
            continue
        if argument[i] == "{":
            end = walker.group_end(argument, i)
            if end < 0:
                raise ValueError("Unbalanced uncertainty argument")
            i = end + 1
            continue
        if argument.startswith((r"\(", r"\["), i):
            math = True
            i += 2
            continue
        if argument.startswith((r"\)", r"\]"), i):
            math = False
            i += 2
            continue
        if argument[i] == "\\":
            match = walker.CMD.match(argument, i)
            i += len(match.group(0)) if match else 1
            continue
        if argument[i] == "$":
            math = not math
        elif i in eligible and not math:
            return i
        i += 1
    return None


def annotate(text: str, page: str, form: str):
    # A mark copied solely into a TeX phantom has dimensions but no printed
    # ink.  This differs from a doubt whose own argument contains a phantom:
    # the latter can have a visible question mark or graphic underline.
    phantom_ranges = []
    for match in re.finditer(r"\\(?:phantom|hphantom|vphantom)\s*\{", text):
        opening = match.end() - 1
        closing = walker.group_end(text, opening)
        if closing >= 0:
            phantom_ranges.append((opening + 1, closing))
    occurrences = sorted([dict(n) for n in walker.occurrences(text) if n["macro"] in TRACKED], key=lambda n: (n["start"], -n["end"]))
    counters = collections.Counter()
    roots, stack, inventory = [], [], []
    for node in occurrences:
        node["children"] = []
        name = node["macro"]
        node["arg_start"] = text.find("{", node["start"], node["end"]) + 1
        if node["arg_start"] == 0:
            # The walker can expose a one-token archive argument.  Keep it
            # unchanged; the package's fallback mark still carries context.
            node["arg_start"] = node["end"] - len(node["arg"])
        node["arg_end"] = node["arg_start"] + len(node["arg"])
        node["bar"] = alternative_bar(node["arg"], node["mode"]) if name == "unsure" else None
        node["selected_start"], node["selected_end"] = node["arg_start"], node["arg_end"]
        node["selection_prefix"], node["selection_suffix"] = "", ""
        if name == "unsure" and node["bar"] is not None:
            node["selected_end"] = node["arg_start"] + node["bar"]
        elif name == "unsure":
            # A single formatting command does not turn an alternative into
            # mathematical punctuation. Evidence cases:12/106 and141/014.
            wrapper = re.match(r"\s*\\([A-Za-z]+)\s*\{", node["arg"])
            if wrapper and wrapper[1] in FORMATTING:
                opening = wrapper.end() - 1
                closing = walker.group_end(node["arg"], opening)
                if closing >= 0 and not node["arg"][closing + 1:].strip():
                    inner = node["arg"][opening + 1:closing]
                    bar = alternative_bar(inner, "text" if wrapper[1].startswith("text") else node["mode"])
                    if bar is not None:
                        node["selected_start"] = node["arg_start"] + opening + 1
                        node["selected_end"] = node["selected_start"] + bar
                        node["selection_prefix"] = node["arg"][:opening + 1]
                        node["selection_suffix"] = node["arg"][closing:]
        while stack and node["start"] >= stack[-1]["end"]:
            stack.pop()
        if stack:
            if node["end"] > stack[-1]["end"]:
                raise ValueError(f"Crossing source marks on {page}:{node['line']}")
            stack[-1]["children"].append(node)
        else:
            roots.append(node)
        node["ancestors"] = list(stack)
        stack.append(node)
        if name in LINKED:
            counters[name] += 1
            node["id"] = f"{page}-{name}{counters[name]:04d}"
            visible = True
            cause = ""
            if form == "reading":
                for parent in node["ancestors"]:
                    if parent["macro"] in {"deleted", "xout"}:
                        visible, cause = False, "inside cancellation"
                        break
                    if parent["macro"] == "ArchiveFullBlock":
                        visible, cause = False, "inside explicitly documented graphical cancellation"
                        break
                    if parent["macro"] == "unsure" and not (parent["selected_start"] <= node["start"] and node["end"] <= parent["selected_end"]):
                        visible, cause = False, "inside unselected alternative"
                        break
                    if parent["macro"] == "overtyped" and node["start"] < parent["arg_end"]:
                        visible, cause = False, "inside superseded overtyping"
                        break
            selected = node["selection_prefix"] + text[node["selected_start"]:node["selected_end"]] + node["selection_suffix"] if form == "reading" else node["arg"]
            if form == "reading" and name == "unsure" and not re.sub(r"%[^\n]*|[\s{}]", "", selected):
                visible, cause = False, "empty selected reading"
            if any(start <= node["start"] and node["end"] <= end for start, end in phantom_ranges):
                visible, cause = False, "inside nonprinting phantom layout copy"
            inventory.append({"page": page, "id": node["id"], "kind": name, "line": node["line"],
                              "visible": int(visible), "reason": cause, "mode": node["mode"],
                              "source_argument": node["arg"], "reading_argument": selected})

    def effective(start, end, nodes):
        out, cursor = [], start
        for node in nodes:
            if node["start"] < start or node["end"] > end:
                continue
            out.append(text[cursor:node["start"]])
            if node["macro"] in {"deleted", "xout", "ArchiveFullBlock"}:
                pass
            elif node["macro"] == "unsure":
                out.append(node["selection_prefix"] + effective(node["selected_start"], node["selected_end"], node["children"]) + node["selection_suffix"])
            elif node["macro"] == "overtyped":
                opening = text.find("{", node["arg_end"] + 1, node["end"])
                if opening >= 0:
                    out.append(effective(opening + 1, node["end"] - 1, node["children"]))
            else:
                out.append(effective(node["start"], node["end"], node["children"]))
            cursor = node["end"]
        out.append(text[cursor:end])
        return "".join(out)

    node_by_id = {n.get("id"): n for n in occurrences if n.get("id")}
    if form == "reading":
        for record in inventory:
            if record["kind"] != "unsure" or not record["visible"]:
                continue
            n = node_by_id[record["id"]]
            ink = n["selection_prefix"] + effective(n["selected_start"], n["selected_end"], n["children"]) + n["selection_suffix"]
            ink = re.sub(r"%[^\n]*", "", ink)
            ink = re.sub(r"\\(?:" + "|".join(FORMATTING | {"uline", "uuline", "underline", "displaystyle", "textstyle", "scriptstyle", "scriptscriptstyle", "handwritten"}) + r")(?![A-Za-z])", "", ink)
            ink = re.sub(r"\\[\[\]()]|[\s{}$]", "", ink)
            if not ink:
                record["visible"] = 0
                record["reason"] = "selected reading has no ink after cancellations"
                n["no_reading_ink"] = True

    def region(start, end, nodes):
        out, cursor = [], start
        for node in nodes:
            if node["start"] < start or node["end"] > end:
                continue
            out.append(text[cursor:node["start"]])
            out.append(render(node))
            cursor = node["end"]
        out.append(text[cursor:end])
        return "".join(out)

    def render(node):
        if node["macro"] == "ArchiveFullBlock":
            # The generated marker denotes an explicitly supplied graphical
            # cancellation. Retain its exact existing X/strokes in the full
            # form; add no linewise strike. Inventory was collected first, so
            # child IDs remain stable when the reading payload is omitted.
            return region(node["arg_start"], node["arg_end"], node["children"]) if form == "full" else ""
        if node["macro"] == "unsure":
            a, b = node["arg_start"], node["arg_end"]
            full = region(a, b, node["children"])
            bars = walker.top_level_bars(full)
            for position in reversed(bars):
                full = full[:position] + r"\allowbreak{}|\allowbreak{}" + full[position + 1:]
            reading = node["selection_prefix"] + region(node["selected_start"], node["selected_end"], node["children"]) + node["selection_suffix"]
            if node.get("no_reading_ink"):
                reading = ""
            body = r"\ArchiveDoubt{" + full + "}{" + reading + "}"
        else:
            body = region(node["start"], node["end"], node["children"])
        if node["macro"] in LINKED:
            return r"\ArchiveSourceMark{" + node["id"] + "}{" + body + "}"
        return body

    from reading_layout import guard_empty_blocks, reading_page_boundary
    rendered = guard_empty_blocks(region(0, len(text), roots))
    return reading_page_boundary(rendered, text, page, form), inventory
