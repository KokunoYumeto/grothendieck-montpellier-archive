"""Exact PDF geometry and bounded raster helpers for the Chapter 5 delta audit.

Adapted from the actually used Chapter 4 public bibliography-delta driver.
Extraction and rendering never constitute actual visual review.
"""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import unicodedata
import fitz
from PIL import Image, ImageDraw

def now():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    with Path(path).open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def stable(value):
    if isinstance(value, bytes):
        return {'bytes_sha256': hashlib.sha256(value).hexdigest()}
    if isinstance(value, dict):
        return {key: stable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [stable(item) for item in value]
    if isinstance(value, (fitz.Point, fitz.Rect, fitz.Quad, fitz.Matrix)):
        return list(value)
    return value


def signature(value):
    return hashlib.sha256(json.dumps(value, default=stable, sort_keys=True,
        ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()


def write(path, value):
    assert not path.exists(), f'Preserve earlier record: {path}'
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def normalized(text):
    return ' '.join(unicodedata.normalize('NFKC', text).split())


def span_text(span):
    return ''.join(char['c'] for char in span.get('chars', []))


def is_running_counter(span, page):
    x0, y0, _, _ = span['bbox']
    region = ((y0 < 65 and x0 >= page.rect.width * .8)
              or (y0 >= page.rect.height - 65
                  and page.rect.width * .4 < x0 < page.rect.width * .6))
    text = span_text(span).strip()
    return (region and text == page.get_label()
            and bool(re.fullmatch(r'(?:[0-9]+|[ivxlcdm]+)', text, re.I)))


def strip_nonvisual_ids(block):
    # Extraction block numbers and vector sequence numbers can change when
    # earlier pages change. List order, every actual coordinate and style remain.
    return {key: value for key, value in block.items() if key not in {'number', 'seqno'}}


def counter_masked_raster(old_page, new_page, mapping):
    """An exact raster check only for already eligible bounded transfers."""
    scale = 1.5
    rectangles = []
    for row in mapping['old_counters'] + mapping['new_counters']:
        x0, y0, x1, y1 = row['bbox']
        rectangles.append([x0 - 2, y0 - 2, x1 + 2, y1 + 2])
    rectangles = [list(row) for row in sorted(set(tuple(r) for r in rectangles))]
    overlaps = []
    hashes = []
    for name, page in [('old', old_page), ('new', new_page)]:
        for block in page.get_text('rawdict')['blocks']:
            for line in block.get('lines', []):
                for span in line['spans']:
                    if not span_text(span).strip() or is_running_counter(span, page):
                        continue
                    for rectangle in rectangles:
                        if not (fitz.Rect(span['bbox']) & fitz.Rect(rectangle)).is_empty:
                            overlaps.append({'edition': name, 'text': span_text(span),
                                             'bbox': list(span['bbox']), 'mask': rectangle})
        graphic_rectangles = [b['bbox'] for b in page.get_text('dict')['blocks'] if b.get('type') == 1]
        graphic_rectangles += [list(d['rect']) for d in page.get_drawings()]
        for box in graphic_rectangles:
            for rectangle in rectangles:
                if not (fitz.Rect(box) & fitz.Rect(rectangle)).is_empty:
                    overlaps.append({'edition': name, 'kind': 'graphic', 'bbox': list(box), 'mask': rectangle})
        pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
        image = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)
        draw = ImageDraw.Draw(image)
        for x0, y0, x1, y1 in rectangles:
            draw.rectangle([math.floor(x0 * scale), math.floor(y0 * scale),
                            math.ceil(x1 * scale), math.ceil(y1 * scale)], fill='white')
        hashes.append(hashlib.sha256(image.tobytes()).hexdigest())
        image.close()
    return {'dpi': 108, 'counter_mask_rectangles_pt': rectangles,
            'mask_overlap_with_other_text': overlaps,
            'old_masked_raster_sha256': hashes[0], 'new_masked_raster_sha256': hashes[1],
            'exact_equal': hashes[0] == hashes[1] and not overlaps,
            'scope': 'Exact raster equality after masking only the recorded running counters. Mask overlap with any other text or graphic disqualifies transfer.'}


def collect(pdf, name):
    doc = fitz.open(pdf)
    pages, all_lines, graphic_boxes = [], [], []
    global_edges = Counter()
    for index, page in enumerate(doc):
        raw = page.get_text('rawdict')
        lines, body_lines, full_blocks, body_blocks, counterless_blocks = [], [], [], [], []
        counters, page_graphics = [], []
        for raw_block in raw['blocks']:
            block = strip_nonvisual_ids(raw_block)
            full_blocks.append(block)
            if block.get('type') == 1:
                counterless_blocks.append(block)
                box = block['bbox']
                page_graphics.append({'kind': 'image', 'bbox': list(box)})
                if box[3] >= 65 and box[1] < page.rect.height - 65:
                    body_blocks.append(block)
                continue
            body_kept, counterless_kept = [], []
            for line in block.get('lines', []):
                text = ''.join(span_text(span) for span in line['spans'])
                box = list(line['bbox'])
                lines.append({'text': text, 'bbox': box})
                in_body = box[1] >= 65 and box[1] < page.rect.height - 65
                if in_body:
                    body_kept.append(line)
                    body_lines.append(text)
                    if box[2] - box[0] >= 280:
                        global_edges[round(box[2], 2)] += 1
                spans = []
                for span in line['spans']:
                    if is_running_counter(span, page):
                        counters.append({'text': span_text(span).strip(), 'bbox': list(span['bbox'])})
                    else:
                        spans.append(span)
                if spans:
                    replacement = dict(line)
                    replacement['spans'] = spans
                    replacement['bbox'] = [min(s['bbox'][0] for s in spans),
                        min(s['bbox'][1] for s in spans), max(s['bbox'][2] for s in spans),
                        max(s['bbox'][3] for s in spans)]
                    counterless_kept.append(replacement)
            if body_kept:
                body_blocks.append({'type': block.get('type'), 'lines': body_kept})
            if counterless_kept:
                counterless_blocks.append({'type': block.get('type'), 'lines': counterless_kept})
        drawings = [strip_nonvisual_ids(row) for row in page.get_drawings()]
        body_drawings = []
        for drawing in drawings:
            box = drawing['rect']
            page_graphics.append({'kind': 'vector', 'bbox': list(box)})
            if box.y1 >= 65 and box.y0 < page.rect.height - 65:
                body_drawings.append(drawing)
        boxes = {'rect': page.rect, 'cropbox': page.cropbox,
                 'mediabox': page.mediabox, 'rotation': page.rotation}
        body_text = normalized(' '.join(body_lines))
        body_edges = Counter(round(line['bbox'][2], 2) for line in lines
                             if 65 <= line['bbox'][1] < page.rect.height - 65
                             and line['bbox'][2] - line['bbox'][0] >= 280)
        pages.append({'physical_page': index + 1, 'printed_label': page.get_label(),
            'rect': list(page.rect), 'body_text': body_text,
            'body_text_sha256': signature(body_text),
            'full_text_sha256': signature(page.get_text()),
            'body_geometry_sha256': signature([boxes, body_blocks, body_drawings]),
            'counterless_geometry_sha256': signature([boxes, counterless_blocks, drawings]),
            'full_geometry_sha256': signature([boxes, full_blocks, drawings]),
            'running_counters': counters, 'line_count': len(lines),
            'body_right_modes': body_edges.most_common(3)})
        all_lines.append(lines)
        graphic_boxes.append(page_graphics)
        if (index + 1) % 250 == 0:
            print(json.dumps({'phase': 'collect', 'edition': name, 'pages': index + 1}), flush=True)
    return doc, pages, all_lines, graphic_boxes, global_edges


