"""Record the root's actual inspection of the frozen Chapter 2 dual build."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

R = Path(__file__).resolve().parents[1]
now = datetime.now(timezone.utc).isoformat()
expected = {
    'TOME': 'e16b8bed9e52afd622f3bf2351440457f80938cfc1f5a024c307ec77590bfef6',
    'TOME_WITH_HIS_TEXT': '56821c72e353f8d59ada7a669347883b6435a3b9fdab68a2571864b1fea50ccd',
}
build = json.loads((R / 'records/BUILD_REPORT.json').read_text())
pdfs = {}
for name, digest in expected.items():
    actual = hashlib.sha256((R / (name + '.pdf')).read_bytes()).hexdigest()
    assert actual == digest, (name, actual)
    render = json.loads((R / f'records/layout/ch02_admission/{name}_render.json').read_text())
    assert render['sha256'] == digest
    b = build[name]
    assert not any(b[k] for k in ('horizontal_overflows_above_2pt',
        'vertical_overflows', 'missing_characters', 'unresolved_references'))
    pdfs[name] = render
    b['visual_review'] = 'Root actually viewed all four final contact-sheet parts; receipt records the precise rendered sample.'

record = {
    'at_utc': now,
    'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root',
    'actual_inspection': 'All eight contact-sheet parts were individually displayed and read after the final H1 same-page layout and E.3h full-range corollary were compiled. An earlier truncated tool result was not counted as inspection.',
    'sample': '29 pages in each edition, spread from title and front matter through both chapters, the changed H1 and E.3h pages, every earlier overflow location, the unresolved section, and the bibliography.',
    'observations': 'No clipped formula, missing glyph, overlapping text, unexpected blank continuation, or visible margin intrusion was observed. H1 statement remains together; the E.3h product corollary and the unresolved section are distinct; reader-edition quotations and commentary remain visibly separated.',
    'counts': {'rendered_pages_viewed': 58, 'contact_sheet_parts_viewed': 8,
        'main_overflows_above_2pt': 0, 'reader_overflows_above_2pt': 0,
        'reader_horizontal_overflows_below_2pt': [0.98972],
        'vertical_overflows': 0, 'missing_characters': 0, 'unresolved_references': 0},
    'limit': 'Sampled visual layout review by the same model, not a human inspection or an independent mathematical proof.',
    'pdfs': pdfs,
}
(R / 'records/layout/ch02_admission/VISUAL_REVIEW.json').write_text(json.dumps(record, indent=2) + '\n')
(R / 'records/BUILD_REPORT.json').write_text(json.dumps(build, indent=2) + '\n')
print(json.dumps({'at_utc': now, 'pdfs': expected, 'result': '58-page sample actually inspected; layout gate passed'}, indent=2))
