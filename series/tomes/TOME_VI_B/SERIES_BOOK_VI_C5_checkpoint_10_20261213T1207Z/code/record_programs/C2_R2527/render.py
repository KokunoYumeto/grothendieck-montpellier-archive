"""Temporary comparison only. Run from this directory with the original 157-1.pdf in temp."""
import fitz,hashlib
from pathlib import Path
p=Path('temp/157-1.pdf')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='e9d514e74f5235ce37829fbed0b35ae33d774d2bfbfe6a2c5f5b4ec2f71c372a'
d=fitz.open(p)
ns=[*range(47,54),*range(60,66),*range(70,80),90,95,96,101,102,*range(108,118),124,126]
for n in ns:
 page=d[n-1]
 page.get_pixmap(matrix=fitz.Matrix(1.55,1.55) if n in (124,126) else fitz.Matrix(1.25,1.25) if n==95 else fitz.Matrix(1.08,1.08),clip=None if n in (124,126) else fitz.Rect(48,50,547,750)).save(f'temp/{n}.jpg')
