import hashlib, json
from pathlib import Path
paths=["/workspace/scratch/5bf771930fc0/source/latex_sources/SGA1_EN/01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex","/workspace/scratch/5bf771930fc0/source/latex_sources/SGA2_EN/02_SGA2_EN_COMPLETE_READER.tex","/workspace/scratch/5bf771930fc0/source/latex_sources/SGA6_EN/07_SGA6_EN_reading.tex","/workspace/scratch/5bf771930fc0/source/latex_sources/EGA_EN/tex/ega3/ega3-2.tex","/workspace/scratch/5bf771930fc0/source/latex_sources/EGA_EN/tex/ega3/ega3-4.tex","/workspace/scratch/5bf771930fc0/source/latex_sources/SGA7_FR/current/expose_IX_body.tex","/workspace/scratch/5bf771930fc0/source/latex_sources/SGA7_FR/current/expose_XVII_body.tex","/workspace/scratch/5bf771930fc0/TOME_II_B/records/CH04_S1_SECOND_STANDALONE_TARGET_2026-12-06.md","/workspace/scratch/5bf771930fc0/TOME_II_B/records/derivations/ch04_surface_primaryonly_initial_independent.md"]
for item in paths:
    p=Path(item)
    raw=p.read_bytes()
    print(json.dumps({'path':item,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}))
