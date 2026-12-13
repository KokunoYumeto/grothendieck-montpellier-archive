"""Render selected physical PDF pages and a contact sheet for visual review."""
from pathlib import Path
import argparse, json, hashlib
import fitz
from PIL import Image, ImageOps, ImageDraw

def main():
    p = argparse.ArgumentParser()
    p.add_argument('pdf',type=Path)
    p.add_argument('--pages',required=True,
                   help='comma-separated one-based physical page numbers')
    p.add_argument('--output',type=Path,required=True)
    args = p.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    doc = fitz.open(args.pdf)
    pages = sorted(set(map(int,args.pages.split(','))))
    thumbs = []
    for number in pages:
        if not 1 <= number <= len(doc):
            raise ValueError(f'physical page {number} outside PDF')
        pix = doc[number-1].get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False)
        path = args.output/f'{args.pdf.stem}_p{number}.png'
        pix.save(path)
        im = Image.open(path).convert('RGB')
        im.thumbnail((330,490))
        card = Image.new('RGB',(354,525),'#e5e5e5')
        card.paste(im,((354-im.width)//2,22))
        ImageDraw.Draw(card).text((12,505),f'Physical page {number}',fill='black')
        thumbs.append(card)
    cols = min(3,len(thumbs))
    rows = (len(thumbs)+cols-1)//cols
    sheet = Image.new('RGB',(354*cols,525*rows),'white')
    for i,card in enumerate(thumbs):
        sheet.paste(card,((i%cols)*354,(i//cols)*525))
    sheet.save(args.output/f'{args.pdf.stem}_contact.png')
    receipt = {'pdf':args.pdf.name,
               'sha256':hashlib.sha256(args.pdf.read_bytes()).hexdigest(),
               'physical_pages':len(doc),'rendered_pages':pages,
               'rendering':'PyMuPDF 1.7 scale; RGB; no edits to page content',
               'inspection':'rendering only; human/model visual assessment recorded separately'}
    (args.output/f'{args.pdf.stem}_render.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))

if __name__ == '__main__':
    main()
