"""Write complete BP rows for adoption in place of the earlier proposed BP rows.

Check numbers against a built auxiliary file if supplied as the first argument.
"""
from pathlib import Path
import re, csv, sys
base=Path(__file__).resolve().parent
tex=(base/'combined.tex').read_text()
src=(base.parent.parent/'TOME_references.bib').read_text()
other=(base.parent/'C2_F14_NEXT'/'additions.bib').read_text()
cites=set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^{}]+)\}',tex))
keys=set(re.findall(r'@\w+\{([^,]+),',src+'\n'+other))
assert not cites-keys,cites-keys
(base/'additions.bib').write_text('% All six cited keys are in TOME_references.bib or C2_F14_NEXT/additions.bib.\n% The Dwyer and Palmieri journal DOI is 10.4310/HHA.2008.v10.n1.a18.\n')
statements=re.findall(r'\\begin\{(lemma|proposition|corollary)\}\[([^\]]*)\]\s*\\label\{([^}]*)\}',tex)
assert len(statements)==4
titles={}
for i,(kind,title,label) in enumerate(statements,25):
    number='29.'+str(i)
    if len(sys.argv)>1:
        aux=Path(sys.argv[1]).read_text()
        number=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{([^}]+)\}',aux)[1]
    titles[label]=f'{kind.title()} {number} ({title}) [{label}]'
L,P,R,D=titles.keys()
sources={
'Ravstem38':('Quillen;Adams;Morava;Landweber;Ravenel','Douglas C. Ravenel, Complex Cobordism and Stable Homotopy Groups of Spheres, digital third edition dated 31 July 2026','Theorems 4.1.18–4.1.19 p. 113 and 4.3.2(i) pp. 120–121'),
'BMf14matrix':('Basterra;Mandell','Maria Basterra and Michael A. Mandell, The multiplication on BP, J. Topol. 6 (2013), 285–310, arXiv:1101.0023v1','Theorem 1.1 and Corollary 1.2, preprint pp. 1–2'),
'Pupof':('Pützstück','Phil Pützstück, Tensor-Nilpotence and the Size of the Bousfield Lattice (2026), arXiv:2608.06104v1','Recollection 2.1(1), p. 3'),
'LurieHA2017':('Lurie','Jacob Lurie, Higher Algebra, 18 September 2017','Notation 7.1.2.5 and Proposition 7.1.2.6, p. 1208'),
'Bass44':('Bass','Hyman Bass, Finitistic dimension and a homological generalization of semi-primary rings, Trans. Amer. Math. Soc. 95 (1960), 466–488','§1, notation and Lemmas 1.1–1.2, pp. 468–469'),
'DPf14matrix':('Dwyer;Palmieri','W. G. Dwyer and J. H. Palmieri, The Bousfield lattice for truncated polynomial algebras, Homology Homotopy Appl. 10(1) (2008), 413–436, DOI 10.4310/HHA.2008.v10.n1.a18','Lemma 4.1 p. 420 and Lemma 4.9 pp. 424–425, author pp. 7, 11–12')
}
assert set(sources)==cites
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, bpcheck'
timestamp='2026-12-11T15:40:55Z'
prov=[]
methods=[]
extras={
L:r'Successive products and the exclusion proposal are due to ideal49 in SERIES_BOOK_VI. The relative bar proof was given by orbits_reader and the direct ordinary smash proof by bpcheck.',
P:r'The earlier ideal49 proposal in SERIES_BOOK_VI concerns one new variable and the first subtop exponent. The finite blocks, fixed block, coherent basis changes and proof were developed by orbits_reader and rederived by bpcheck.',
R:r'Interleaving the finite prefixes and the rank-one criterion for arbitrary extra monomials were given by orbits_reader. The independent check by bpcheck retains the original blocks.',
D:r'The last-use schedule, delayed labels and kernel comparison were given by orbits_reader. The same construction was independently recovered by bpcheck before the proof was opened.'
}
def add(label,key,role,description,where=None):
    names,title,loc=sources[key]
    loc=where or loc
    note=description+' '+extras[label]+' Project attribution for both runs, GPT-6 Astra (OpenAI), ChatGPT Pro mode. Current run SERIES_BOOK_VI_C2, TOME_VI_B. No claim of priority.'
    receipt='SOURCE_SUPPLEMENT.tsv' if key in {'Pupof','DPf14matrix','Bass44','LurieHA2017'} else '../C2_F14_NEXT/SOURCE_RECEIPTS.tsv'
    read='Inspected 11 December 2026. See records/C2_BP_BLIND/'+receipt+' and COMPARISON.md.'
    prov.append([titles[label],role,names,title,loc,note,read,who,timestamp])
    if role=='idea':
        methods.append([label,key,loc,description,'Proof and method checked. See records/C2_BP_BLIND/COMPARISON.md.'])
add(L,'Ravstem38','uses',r'The Quillen–Adams presentation and Morava–Landweber invariance kill the right-unit image after left reduction to \(\mathbb F_p\).')
add(L,'BMf14matrix','uses',r'The \(E_4\)-ring structure gives the module setting. Corollary 1.2 concerns the derived category.')
add(L,'Pupof','uses',r'Left \(BP\)-modules have the coherent \(E_3\)-monoidal structure.')
add(L,'LurieHA2017','uses',r'Apply the right module statement to the opposite algebra, using separate preservation of colimits.')
add(L,'Bass44','idea',r'Survival in the direct limit is tested by finite products. The spectral argument tracks \(1\wedge x\) through the ordinary smash using the shifted action.')
add(L,'Pupof','idea',r'In the second proof the relative bar presentation detects ordinary nonvanishing from relative nonvanishing.','Proof of Proposition 2.4, p. 4')
add(P,'Pupof','idea',r'Disjoint supports in truncated quotients preserve a chosen nonzero coefficient. Failure of the path test yields infinitely many available multiplications.','Notation 2.2 and Construction 2.3 p. 3, Proposition 2.4 and proof pp. 3–4')
add(P,'LurieHA2017','uses',r'Tensoring the powers triangles with the quotient factors and taking colimits uses the coherent tensor of modules.')
add(P,'Bass44','idea',r'Ordinal descent in a socle filtration is a precedent for indexing the filtration by first subtop coefficient words. Semisimplicity of its layers is unnecessary.',r'Proof of Theorem P, implication \((7)\Rightarrow(1)\), p. 470')
add(P,'DPf14matrix','idea',r'Filter by powers. In the algebraic proof the displayed tensor factor must be \(\Lambda(S\cup\{i\})\), as in its next sentence. Factoring the scalar power supplies the spectral triangle directly.','Lemma 4.1, author p. 7, journal p. 420')
add(P,'DPf14matrix','idea',r'The bounded-above Postnikov construction for dual modules applies here to each summand after regrading the top monomials.','Lemma 4.9, author pp. 11–12, journal pp. 424–425')
add(R,'Pupof','idea',r'Diagonal cofinality separates a common multiplier telescope. The additional reordering argument interleaves its two exhaustions by finite sets.','Construction 2.3 and proof of Proposition 2.4, pp. 3–4')
add(R,'LurieHA2017','uses',r'Separate colimit preservation identifies the relative smash of the two telescopes with their diagonal colimit.')
add(D,'Pupof','idea',r'The precedent is the quotient diagram alone. Changing its truncation schedule requires a separate finite-label comparison proved here.','Construction 2.3, p. 3')
for file,rows in [('PROVENANCE.tsv',prov),('METHOD_CREDITS.tsv',methods)]:
    header=(base.parent.parent/file).read_text().splitlines()[0].split('\t')
    assert all(len(row)==len(header) for row in rows)
    with (base/file).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
print(len(prov),len(methods),sorted(cites),list(titles.values()))
