"""The local PDF reading/rendering method used in the root source audit.

This utility was saved after the initial one-off Python invocations. It records
the same PyMuPDF extraction and rendering operations, not a new opening event.
Use only already available local PDFs; supplied EGA/SGA/FGA uses its LaTeX.
Outputs and external-source page images must remain outside the deliverable.
"""
from pathlib import Path
import argparse
import fitz
import unicodedata

parser=argparse.ArgumentParser()
parser.add_argument('pdf',type=Path)
parser.add_argument('--pages',required=True,help='One-based physical page numbers, comma separated')
parser.add_argument('--render-directory',type=Path)
args=parser.parse_args()
root=Path(__file__).resolve().parents[1]
if args.render_directory:
    out=args.render_directory.resolve()
    assert out != root and root not in out.parents
    out.mkdir(parents=True,exist_ok=True)
document=fitz.open(args.pdf)
for page in map(int,args.pages.split(',')):
    assert 1 <= page <= len(document)
    print('Physical PDF page',page)
    print(unicodedata.normalize('NFKC',document[page-1].get_text()))
    if args.render_directory:
        document[page-1].get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False).save(out/(args.pdf.stem+f'_p{page}.png'))
