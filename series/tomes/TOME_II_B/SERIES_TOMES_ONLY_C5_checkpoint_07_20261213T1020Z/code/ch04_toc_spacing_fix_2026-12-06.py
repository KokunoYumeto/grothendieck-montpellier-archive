"""Preserve the accepted body inspection and correct crowded contents entries."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

root=Path(__file__).resolve().parents[1]
now=datetime.now(timezone.utc).isoformat()
source=root/'PREAMBLE.tex'
backup=root/'records/history/ch04_before_toc_spacing_20261206'
backup.mkdir(exist_ok=False)
paths=['PREAMBLE.tex','TOME.pdf','TOME.aux','TOME.log','TOME.toc','TOME.bbl',
       'TOME_WITH_HIS_TEXT.pdf','TOME_WITH_HIS_TEXT.aux','TOME_WITH_HIS_TEXT.log',
       'TOME_WITH_HIS_TEXT.toc','TOME_WITH_HIS_TEXT.bbl','records/BUILD_REPORT.json']
preserved={}
for rel in paths:
    p=root/rel
    target=backup/rel
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(p,target)
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    assert hashlib.sha256(target.read_bytes()).hexdigest()==h
    preserved[rel]={'sha256':h,'bytes':p.stat().st_size,'copy':str(target.relative_to(root))}
render=json.loads((root/'records/layout/ch04_axes_final_20261206/RENDER_RECEIPT.json').read_text())
for name in ['TOME','TOME_WITH_HIS_TEXT']:
    assert preserved[name+'.pdf']['sha256']==render['editions'][name]['pdf_sha256']
review={
    'actual_review_completed_utc':now,
    'reviewer':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_II_B; reasoning effort not separately exposed; no human check',
    'render_receipt':'records/layout/ch04_axes_final_20261206/RENDER_RECEIPT.json',
    'actual_images_inspected':{name:[x['path'] for x in render['editions'][name]['contacts']] for name in render['editions']},
    'actual_rendered_pages_inspected':{name:render['editions'][name]['selected_pages'] for name in render['editions']},
    'scope':'All 12 main and all 13 reader contact sheets were actually displayed and read. All 37 newly added axis pages in each edition and the selected whole-book spreads pass for readable text, complete mathematics, margins, headers and absence of overlap. Reader physical page 11 was not selected by this renderer and is not included in this claim.',
    'finding':'Several long table-of-contents entries, including subsection 4.5.2, crowd their page numbers. This visible issue is not a logged overflow above 2pt. It must be corrected and the rebuilt contents inspected before final visual acceptance.',
    'status':'Body and spread inspection PASS; complete visual acceptance withheld pending the contents correction.',
    'preserved':preserved,
}
(root/'records/CH04_AXES_VISUAL_REVIEW_BEFORE_TOC_FIX_2026-12-06.json').write_text(json.dumps(review,indent=2)+'\n')
text=source.read_text()
anchor=r'\usepackage{fancyhdr}'
assert text.count(anchor)==1 and r'\@tocrmarg' not in text
addition='\n'.join([
    r'\makeatletter',
    r'\renewcommand{\@pnumwidth}{3em}',
    r'\renewcommand{\@tocrmarg}{4.5em}',
    r'\makeatother',
])
source.write_text(text.replace(anchor,anchor+'\n'+addition))
result={'at_utc':now,'preserved':preserved,
        'old_preamble_sha256':preserved['PREAMBLE.tex']['sha256'],
        'new_preamble_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
        'change':'Reserve a three-em page-number box and a four-and-a-half-em right margin for table-of-contents entries. No mathematical body text changed.',
        'required_validation':'Dual LuaLaTeX rebuild; all contents pages actually viewed; rendered body pages compared with the preserved PDFs; current logs checked.'}
(root/'records/CH04_TOC_SPACING_FIX_2026-12-06.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'at_utc':now,'new_preamble_sha256':result['new_preamble_sha256'],'preserved_files':len(paths)},indent=2))
