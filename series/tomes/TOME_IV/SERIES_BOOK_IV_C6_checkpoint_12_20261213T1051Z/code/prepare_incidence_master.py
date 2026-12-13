"""Assemble Chapter 5 and preserve the previously approved page evidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import shutil
import sys
import fitz

R = Path(__file__).resolve().parents[1]
W = R.parent / 'work_analysis/incidence_order'
C = R / 'chapters/05_incidence_order.tex'
expected = sys.argv[1]
sha = lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(C) == expected, 'Require the explicitly frozen chapter bytes.'
receipt = R / 'records/INCIDENCE_MASTER_ASSEMBLY.json'
assert not receipt.exists()
old_visual = json.loads((R / 'records/build/VISUAL_REVIEW.json').read_text())
history = W / 'pre_chapter5_build'
assert not history.exists()
history.mkdir()
image_records = {}
for stem in ['TOME', 'TOME_WITH_HIS_TEXT']:
    assert sha(R / (stem+'.pdf')) == old_visual['pdfs'][stem]['sha256']
    for extension in ['pdf','log','aux','bbl']:
        p = R / (stem+'.'+extension)
        if p.exists():
            shutil.copyfile(p,history/p.name)
    doc = fitz.open(R / (stem+'.pdf'))
    assert old_visual['pdfs'][stem]['inspected_pdf_pages'] == list(range(1,len(doc)+1))
    pages = []
    for number,page in enumerate(doc,1):
        pix = page.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False)
        pages.append({'physical_page':number,'pixel_sha256':hashlib.sha256(pix.samples).hexdigest(),
                      'width':pix.width,'height':pix.height,'channels':pix.n})
    image_records[stem] = {'pdf_sha256':sha(R/(stem+'.pdf')),'pages':pages}
for p in (R/'records/build').glob('*.json'):
    shutil.copyfile(p,history/p.name)
(history/'APPROVED_PAGE_PIXELS.json').write_text(json.dumps({
    'at':datetime.now(timezone.utc).isoformat(),'render_scale':1.3,
    'previous_visual_review_sha256':sha(history/'VISUAL_REVIEW.json'),
    'scope':'Pixel hashes bind the already inspected page images of the approved four-chapter PDFs; identical future renderings may cite that exact visual evidence.',
    'pdfs':image_records},indent=2)+'\n')

master=R/'TOME.tex'
old=master.read_text()
assert r'\input{chapters/05_incidence_order}' not in old
paragraph=r'''
Chapter~\ref{ch:incidence-order} gives the maps that recover incidence objects from flags, typed faces, and convex classes. Vince's connected-residue criterion and Schulte's coset construction determine the flag fibres. Davis's parabolic support theorem supplies the Coxeter identifications, and Bj\"orner's regular-cell realization gives the barycentric comparison. Rockafellar's relative-interior partition and the minimal-face formula presented by Weis identify the convex classes. Rourke and Sanderson's PL link theorem yields the spherical interval formula; Cannon's double-suspension theorem supplies the finite topological counterexamples with their explicit interval maps. Michel Hua's vertex-order, overlap and exceptional-order proofs retain their exact credits beside Grothendieck's questions.
'''
new=old.replace(r'\section*{Authorship and checking}',paragraph+'\n'+r'\section*{Authorship and checking}',1)
findings=r'''
\item Theorems~\ref{io:thm-residues} and~\ref{io:thm-cosets}, with proofs on pages~\pageref{io:thm-residues:proof} and~\pageref{io:thm-cosets:proof}, identify the fibre of each partial-flag orbit map with the connected components of its completion graph and give the inverse regular coset construction, including every section.
\item Theorem~\ref{io:thm-contour-torsors}, proved on page~\pageref{io:thm-contour-torsors:proof}, reconstructs the cyclic contour from its vertex torsor and orientation doublet, retaining the two edge objects of a digon. Theorem~\ref{io:thm-meet-criterion}, with proof on page~\pageref{io:thm-meet-criterion:proof}, gives all three incidence clauses for bounded meets, and Example~\ref{io:ex-torus} checks the omitted edge-existence clause in the square-torus quotient.
\item Theorem~\ref{io:thm-topological-control}, proved on page~\pageref{io:thm-topological-control:proof}, uses Cannon's theorem to construct finite posets with spherical lower complexes and nonspherical intervals. Its difference-and-union maps identify the defective interval with the Poincar\'e homology sphere. Proposition~\ref{io:prop-link-dimensions} and Example~\ref{io:ex-link-index} give the PL upper-link formula and its triangular-circle index check.
'''
needle=r'\end{itemize}'+'\n'+r'\tableofcontents'
assert needle in new
new=new.replace(needle,findings+needle,1)
new=new.replace(r'\input{chapters/04_basis_triangles}',r'\input{chapters/04_basis_triangles}'+'\n'+r'\input{chapters/05_incidence_order}',1)

bib=R/'TOME_references.bib'
bib_old=bib.read_text()
addition=(W/'CHAPTER_REFERENCES.bib').read_text()
keys=re.findall(r'@\w+\{([^,]+),',addition)
assert len(keys)==len(set(keys))
existing=set(re.findall(r'@\w+\{([^,]+),',bib_old))
assert not existing.intersection(keys),existing.intersection(keys)
assert {'Rockafellar1970','Weis2025','RourkeSanderson1972','Cannon1978'} <= set(keys)
master.write_text(new)
bib.write_text(bib_old.rstrip()+'\n\n'+addition)
support=R/'code/record_support.py'
prefix=support.read_text().split('\nmetadata={}',1)[0]
exec(compile(prefix,str(support),'exec'), {'__file__':str(support)})
record={'at':datetime.now(timezone.utc).isoformat(),
        'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
        'chapter_sha256':expected,'master_before_sha256':hashlib.sha256(old.encode()).hexdigest(),
        'master_after_sha256':sha(master),'bibliography_before_sha256':hashlib.sha256(bib_old.encode()).hexdigest(),
        'bibliography_after_sha256':sha(bib),'new_bibliography_keys':keys,
        'approved_previous_page_hashes':str((history/'APPROVED_PAGE_PIXELS.json').relative_to(R.parent)),
        'status':'Fifth chapter assembled into the master; final proof, context, row and PDF admission remain separate.',
        'inventory_mutated':False}
receipt.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
