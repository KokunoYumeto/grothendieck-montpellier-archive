"""Correct two visible textual defects; preserve every prior source and review fact."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

R = Path(__file__).resolve().parents[1]
H = R / 'records/history/ch04_before_final_spacing_reference_20261206'
H.mkdir(parents=True, exist_ok=False)
sha = lambda b: hashlib.sha256(b).hexdigest()
changes = []
specs = {
    'chapters/04_contraction_normalization.tex': [
        (r'Its value on a \(C\)-primitive class gives the first identity in'+'\n'+r'\eqref{eq:ch04-contraction-primitive-coefficients}.',
         r'Its value on a \(C\)-primitive class gives the displayed formula for'+'\n'+r'\(CL^r\alpha\).'),
        (r'Taking \(t=r\) proves the remaining identities in',
         r'Taking \(t=r\) proves both identities in'),
    ],
    'chapters/04_classical_order.tex': [(r'\classicalorderresultlink'+'\n',r'\classicalorderresultlink\enspace'+'\n')],
    'chapters/04_axes_geometry.tex': [(r'\centresgramresultlink{}',r'\centresgramresultlink{}\enspace')],
    'chapters/04_axes_monodromy.tex': [(r'\centresmonodromyresultlink{}',r'\centresmonodromyresultlink{}\enspace'),(r'\frobeniustorusresultlink{}',r'\frobeniustorusresultlink{}\enspace')],
    'chapters/04_axes_transfer.tex': [(r'\pairtensorsresultlink{}',r'\pairtensorsresultlink{}\enspace')],
}
for rel, replacements in specs.items():
    p = R / rel
    before = p.read_bytes()
    text = before.decode()
    counts = []
    for old, new in replacements:
        count = text.count(old)
        expected = 2 if 'monodromyresultlink' in old or 'frobeniustorusresultlink' in old else 1
        assert count == expected, (rel, old, count)
        text = text.replace(old, new)
        counts.append(count)
    q = H / rel
    q.parent.mkdir(parents=True, exist_ok=True)
    q.write_bytes(before)
    p.write_text(text)
    changes.append(dict(path=rel, before_sha256=sha(before), after_sha256=sha(p.read_bytes()), replacement_counts=counts))
render = json.loads((R/'records/layout/ch04_post20_focused_20261206/RENDER_RECEIPT.json').read_text())
review = {
    'at_utc': datetime.now(timezone.utc).isoformat(),
    'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate reasoning-effort setting not exposed; TOME_II_B root',
    'actual_viewing': {
        'TOME': 'All six focused contact sheets, 33 selected pages, actually viewed before this continuation segment; retained conversation record.',
        'TOME_WITH_HIS_TEXT': 'All six focused contact sheets, 33 selected pages, individually actually viewed in this segment, after 07:29 UTC.',
    },
    'render_receipt': render,
    'findings': ['No visible clipping, missing glyph, display collision or new margin defect in either focused sample.', 'Misnumbered verbal reference in the contraction proof: CL^r identity is an unnumbered display before the numbered equation. Corrected to descriptive reference.', 'Seven new result-library link calls ran into the following word. Added explicit spacing at the calls.'],
    'limits': 'The larger 130/133-page render set is rendered only; no claim that those contact sheets were all viewed. Final corrected PDFs require their own build and changed-page visual check.',
    'source_changes': changes,
}
(R/'records/CH04_FINAL_SPACING_REFERENCE_AND_FOCUSED_REVIEW_20261206.json').write_text(json.dumps(review,indent=2)+'\n')
print(json.dumps({'at_utc': review['at_utc'], 'changed_files': len(changes), 'reviewed_pages_per_edition':33},indent=2))
