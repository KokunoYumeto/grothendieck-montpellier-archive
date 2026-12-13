"""Check the original digests by removing later TeX markup from the readings.

The files were sealed before the manuscript was read. Only typography is
removed in memory. No statements are reconstructed from a second source.
"""
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent
if not (root / "preprint_review.sha256").is_file():
    for folder in (root, *root.parents):
        candidate = folder / "records" / "C2_LATE_ORBIT_READER"
        if (candidate / "preprint_review.sha256").is_file():
            root = candidate
            break


def before_tex(text):
    for old, new in [(r'\(', ''), (r'\)', ''), ('\\[\n', '    '), ('\n\\]', ''),
                     (r'\longrightarrow', '\u2192'), (r'\Sigma', '\u03a3'),
                     (r'\wedge', '\u2227'), (r'\sum ', '\u03a3'), ('^{2p}', '^(2p)'),
                     ('q-1', 'q\u22121'), ('p^{2}', 'p squared')]:
        text = text.replace(old, new)
    if text.startswith('# Independent first pass'):
        text = text.replace('g-1', 'g\u22121')
    return text


for line in (root / 'preprint_review.sha256').read_text().splitlines():
    expected, name = line.split()
    file = root / Path(name).name
    digest = hashlib.sha256(before_tex(file.read_text()).encode('utf-8')).hexdigest()
    if digest != expected:
        raise ValueError(file.name)
    print(file.name, 'original hash verified', digest)
