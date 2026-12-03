"""Suppress layout glue around blocks whose entire ink is canceled.

The full source block remains as the argument of ArchiveFullBlock. Unknown
commands, surviving rules, delimiters, labels, or words prevent suppression.
This conservative check does not choose a reading or change source files.
"""
import re
import csv
import hashlib
from functools import lru_cache
from pathlib import Path
from archive_walker import CMD, group_end


def mask_comments(text):
    return re.sub(r"(?<!\\)%[^\n]*", lambda m: " " * len(m[0]), text)


def entirely_canceled(payload):
    text = mask_comments(payload)
    removed = 0
    while True:
        match = re.search(r"\\(?:deleted|xout)\s*\{", text)
        if not match:
            break
        end = group_end(text, match.end() - 1)
        if end < 0:
            return False
        text = text[:match.start()] + text[end + 1:]
        removed += 1
    if not removed:
        return False
    for name in ("ArchiveFitMath", "ArchiveFit"):
        while True:
            match = re.search(r"\\" + name + r"\s*\{", text)
            if not match:
                break
            opening = match.end() - 1
            end = group_end(text, opening)
            if end < 0:
                return False
            text = text[:match.start()] + text[opening + 1:end] + text[end + 1:]
    # Only alignments with no printed delimiters/rules qualify. Cases, matrices
    # with fences, arbitrary column specifications and tags are left alone.
    text = re.sub(r"\\begin\{array\}\{[lcr\s]*\}", "", text)
    text = re.sub(r"\\(?:begin|end)\{aligned\}|\\end\{array\}", "", text)
    text = re.sub(r"\\(?:quad|qquad|displaystyle|textstyle|scriptstyle|scriptscriptstyle|relax)(?![A-Za-z])", "", text)
    text = re.sub(r"\\[,:;!]", "", text)
    text = re.sub(r"\\(?:hspace|vspace)\*?\{[-+.\d\s]*(?:em|ex|pt|mm|cm)\}", "", text)
    text = re.sub(r"\\\\(?:\[[-+.\d\s]*(?:em|ex|pt|mm|cm)\])?", "", text)
    return not re.sub(r"[\s{}&$]", "", text)


def guard_empty_blocks(text):
    masked = mask_comments(text)
    candidates = []
    # Tokenize control sequences: the second slash of a row break such as
    # \\[-2pt] is not a display opener. A character regex can consume the next
    # real display and miss a fully canceled aligned block.
    opening = None
    for match in CMD.finditer(masked):
        if match.group(1) == "[":
            opening = match.start()
        elif match.group(1) == "]" and opening is not None:
            if entirely_canceled(text[opening + 2:match.start()]):
                candidates.append((opening, match.end()))
            opening = None
    for match in re.finditer(r"\\(?:diagram|figure)\s*\{", masked):
        opening = match.end() - 1
        end = group_end(text, opening)
        if end >= 0 and entirely_canceled(text[opening + 1:end]):
            candidates.append((match.start(), end + 1))
    # An outer canceled diagram can contain other candidate blocks. Guard it
    # once, preserving its full literal payload in order.
    selected = []
    for start, end in sorted(candidates, key=lambda p: (p[0], -p[1])):
        if not selected or start >= selected[-1][1]:
            selected.append((start, end))
    for start, end in reversed(selected):
        text = text[:start] + r"\ArchiveFullBlock{" + text[start:end] + "}" + text[end:]
    return text


@lru_cache(maxsize=1)
def _page_boundary_layout():
    path = Path(__file__).resolve().parent / 'reports' / 'READING_PAGE_LAYOUT.tsv'
    if not path.exists():
        return {}
    with path.open(encoding='utf-8', newline='') as handle:
        return {row['page']: row for row in csv.DictReader(handle, delimiter='\t')}


def reading_page_boundary(rendered, original, page, form):
    """Apply an explicitly measured locator gap to an entirely canceled page.

    This is separate from the generic empty-block guard. Exact source hashes
    and an inklessness check prevent a local layout decision from spreading to
    changed source content. Full serialization is returned byte-for-byte.
    """
    if form != 'reading':
        return rendered
    row = _page_boundary_layout().get(page)
    if not row:
        return rendered
    digest = hashlib.sha256(original.encode()).hexdigest()
    if digest not in {row['source_sha256_fr'], row['source_sha256_en']}:
        raise ValueError('Reading locator layout source has changed: ' + page)
    body = mask_comments(original)
    body = re.sub(r'\\(?:scanpage|mspage)\{[^{}]*\}', '', body)
    if not entirely_canceled(body):
        raise ValueError('Reading locator gap requires an entirely canceled body: ' + page)
    gap = float(row['after_skip_pt'])
    if not 0 < gap <= 28:
        raise ValueError('Unexpected local locator gap: ' + page)
    return rendered + '\n' + r'\par\vspace{' + f'{gap:g}pt' + '}\n'
