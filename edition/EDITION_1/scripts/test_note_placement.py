#!/usr/bin/env python3
"""Check that boxed/math notes print at their enclosing block, with no apparatus."""
from pathlib import Path
import csv,json,subprocess,sys
import fitz
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from tex_environment import environment
OUT=ROOT.parent/'work/note_placement';OUT.mkdir(parents=True,exist_ok=True)
body=r'''
\ArchiveContext{fixture}{1}{https://example.invalid/fixture.pdf#page=1}{0}
INLINE START $x\margin{\text{INLINE NOTE \ArchiveSourceMark{ni}{\ArchiveDoubt{doubt}{doubt}}}}$ INLINE END.\par
AFTER INLINE.\par
\[
x=y\margin{\text{DISPLAY NOTE \ArchiveSourceMark{nd}{\ArchiveDoubt{doubt}{doubt}}}}
\]
AFTER DISPLAY.\par
\diagram{\begin{tikzcd} A\margin{\text{DIAGRAM NOTE \ArchiveSourceMark{ng}{\ArchiveDoubt{doubt}{doubt}}}}\arrow[r]\& B\end{tikzcd}}
AFTER DIAGRAM.\par
\begin{minipage}{.8\linewidth}BOX START \margin{BOX NOTE \ArchiveSourceMark{nb}{\ArchiveDoubt{doubt}{doubt}}} BOX END.\end{minipage}
AFTER BOX.\par
\ArchiveEndScan
SOURCE END.
'''
rows=[]
for form in ('reading','full'):
    d=OUT/form;d.mkdir(exist_ok=True)
    for p in ROOT.glob('archive*'):
        if p.suffix in ('.sty','.lua'):(d/p.name).write_bytes(p.read_bytes())
    (d/'test.tex').write_text(r'\documentclass{article}'+'\n'+r'\usepackage['+form+r']{archive}'+'\n'+r'\begin{document}'+body+'\n'+r'\end{document}')
    r=subprocess.run(['lualatex','-halt-on-error','-interaction=nonstopmode','test.tex'],cwd=d,env=environment(),text=True,capture_output=True)
    (d/'test.stdout').write_text(r.stdout+r.stderr)
    if r.returncode:raise RuntimeError(r.stdout[-2000:])
    doc=fitz.open(d/'test.pdf');txt='\n'.join(p.get_text(sort=True) for p in doc);(d/'test.txt').write_text(txt)
    faults=[]
    for kind in ('INLINE','DISPLAY','DIAGRAM','BOX'):
        if txt.count(kind+' NOTE')!=1 or txt.index(kind+' NOTE')>txt.index('AFTER '+kind):faults.append(kind)
    if 'm1' in txt or 'm2' in txt:faults.append('apparatus reference')
    ledger=list(csv.DictReader((d/'test.archive-links.tsv').open(),delimiter='\t'))
    if len(ledger)!=4 or any(int(r['linked_runs'])<1 for r in ledger):faults.append('note mark links')
    rows.append({'form':form,'notes':4,'notes_at_containing_block':4-len(faults),'apparatus_references':0 if not any('apparatus' in x for x in faults) else 1,'result':'pass' if not faults else 'fail','faults':'; '.join(faults)})
    if faults:raise AssertionError((form,faults,txt))
with (ROOT/'reports/NOTE_PLACEMENT_TEST.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(json.dumps(rows))
