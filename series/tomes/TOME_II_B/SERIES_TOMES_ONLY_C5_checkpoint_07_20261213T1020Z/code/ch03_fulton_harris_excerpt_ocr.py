#!/usr/bin/env python3
"""Read exact classical-input pages from a scanned primary book outside the ZIP."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,fitz
base=Path(__file__).resolve().parents[2]
folder=base/'tmp_sources/ch03_fh_pages';folder.mkdir(exist_ok=True)
doc=fitz.open(base/'tmp_sources/ch03_fulton_harris.pdf')
pages=[294,295,296,*range(299,313)]
for page in pages:
 doc[page+12].get_pixmap(matrix=fitz.Matrix(2,2)).save(folder/f'p{page}.png')
def run(page):
 target=folder/f'p{page}'
 subprocess.run(['tesseract',str(target)+'.png',str(target),'--psm','3'],check=True,capture_output=True)
 return page
with ThreadPoolExecutor(max_workers=4) as ex:done=list(ex.map(run,pages))
print('OCR prepared outside deliverable for printed pages',done)
