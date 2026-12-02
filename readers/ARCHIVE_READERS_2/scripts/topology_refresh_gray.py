#!/usr/bin/env python3
"""Refresh exact-byte DeviceGray evidence for the final AR142 English reader."""
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import fitz
from pypdf import PdfReader
from pypdf.generic import ContentStream

from topology_visual_gate import ready

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'reports/topology_GRAY_DISPOSITION.json'
EDITION = 'AR142_EN_reading'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    _, gate = ready()
    assert gate[EDITION]['ready'], gate[EDITION]['reason']
    data = json.loads(REPORT.read_text())
    pdf = ROOT / (EDITION + '.pdf')
    current_hash = sha(pdf)
    old = next(d for d in data['editions'] if d['edition'] == EDITION)
    assert current_hash != old['pdf_sha256'], 'This PDF already has evidence'
    for d in data['editions']:
        if d['edition'] != EDITION:
            assert sha(ROOT / (d['edition'] + '.pdf')) == d['pdf_sha256']
    data.setdefault('historical_editions', []).append(old)
    scans = list(csv.DictReader((ROOT / (EDITION + '.ar-scans.tsv')).open(), delimiter='\t'))
    locations = [(52, 25, 2), (108, 102, 1)]
    reader = PdfReader(pdf)
    document = fitz.open(pdf)
    evidence = ROOT / 'reports/topology_GRAY_EVIDENCE' / current_hash[:12]
    evidence.mkdir(parents=True, exist_ok=True)
    replacement = {'edition': EDITION, 'pdf_sha256': current_hash,
                   'receipt': gate[EDITION]['receipt'], 'pages': []}
    color_ops = {b'g', b'G', b'rg', b'RG', b'k', b'K', b'cs', b'CS',
                 b'sc', b'SC', b'scn', b'SCN'}
    for scan, line, expected in locations:
        row = next(r for r in scans if r['cote'] == '142' and int(r['scan']) == scan)
        page_number = int(row['physical_pages'].split(',')[0])
        page = reader.pages[page_number - 1]
        stream = ContentStream(page.get_contents(), reader)
        operations = [{'operator': op.decode(), 'arguments': [str(a) for a in args]}
                      for args, op in stream.operations if op in color_ops]
        assert {o['operator'] for o in operations} <= {'g', 'G'}
        assert any(o['arguments'] == ['0.5'] for o in operations)
        raw = page.get_contents().get_data()
        raw_path = evidence / f'{EDITION}_p{page_number:04}_raw_stream.txt'
        raw_path.write_bytes(raw)
        flags = []
        for block in document[page_number - 1].get_text('dict')['blocks']:
            for text_line in block.get('lines', []):
                for span in text_line['spans']:
                    color = span['color']
                    rgb = [(color >> 16) & 255, (color >> 8) & 255, color & 255]
                    if max(rgb) != min(rgb):
                        assert max(rgb) - min(rgb) == 1, (span, rgb)
                        flags.append({'text': span['text'], 'rgb8': rgb, 'bbox': span['bbox']})
        assert len(flags) == expected, (scan, flags)
        traces = []
        for trace in document[page_number - 1].get_texttrace():
            color = trace['color']
            if len(color) == 3 and max(color) != min(color):
                assert max(color) - min(color) < 1 / 255
                traces.append({'text': ''.join(chr(c[0]) for c in trace['chars']),
                               'color': color, 'max_channel_difference': max(color) - min(color),
                               'bbox': trace['bbox']})
        assert len(traces) == expected, (scan, traces)
        replacement['pages'].append({'physical_page': page_number,
            'source_page': f'142_scan{scan:03}', 'source_line': line,
            'raw_stream': str(raw_path.relative_to(ROOT)), 'raw_stream_sha256': sha(raw_path),
            'parsed_color_operators': operations,
            'operator_types': sorted({o['operator'] for o in operations}),
            'flagged_spans': flags, 'mupdf_unquantized_traces': traces})
    data['editions'] = [replacement if d['edition'] == EDITION else d for d in data['editions']]
    data['refreshed_utc'] = datetime.now(timezone.utc).isoformat()
    data['final_hashes_verified'] = True
    REPORT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    lines = ['# AR142 gray-span audit disposition', '', data['decision'], '',
             data['recommended_audit_comparison'], '',
             'The English proof was refreshed after its final source056 linebreak rebuild. '
             'Previous English PDF and stream hashes remain in the JSON historical section; '
             'the French proof remains current.', '',
             '| Edition | Current PDF SHA-256 | Physical pages |', '|---|---|---|']
    for d in data['editions']:
        lines.append(f"| {d['edition']} | `{d['pdf_sha256']}` | " +
                     ', '.join(str(p['physical_page']) for p in d['pages']) + ' |')
    lines += ['', '## Exact source locations', '',
              '- `142_scan052:25`: gray tilde-Sigma and epsilon.',
              '- `142_scan108:102`: gray minus-i.', '',
              'Every color operation in the affected raw page streams is DeviceGray `g` or `G`, '
              'including `0.5 g` and `0.5 G`. No RGB, CMYK or color-space-selection operator occurs. '
              'MuPDF converts these spans to approximately `(0.4999618530, 0.5000381470, 0.4999313354)`, '
              'which quantizes to RGB8 `(127,128,127)`. The unquantized maximum channel difference '
              'is 0.000106812, below 1/255. The JSON stores the complete parsed color-operation lists, '
              'span text and boxes, unquantized traces, exact raw-stream hashes and the qualifying final receipt.', '',
              'No source, English, style or builder change was made for this numerical audit issue.', '']
    REPORT.with_suffix('.md').write_text('\n'.join(lines))
    print(EDITION, current_hash, 'DeviceGray evidence refreshed')


if __name__ == '__main__':
    main()
