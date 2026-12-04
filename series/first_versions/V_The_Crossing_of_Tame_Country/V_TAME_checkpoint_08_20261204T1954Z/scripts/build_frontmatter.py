"""Build the opening finding index from authored records and explicit proof placements."""
from pathlib import Path
import csv,re,json
base=Path(__file__).resolve().parents[1]
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
# The added anchors locate already authored mathematical arguments.
extra={
 'root_regular-partitions.tex':{'The unmarked interval and the compact cusp':'subsec:regular-cusp','A stratum with three different transverse germs':'subsec:regular-links','Why a weak smooth filtration need not have a least coarsening':'subsec:regular-no-coarsening','A mixed-dimensional example in three-space':'subsec:regular-mixed'},
 'root_forms-refinement.tex':{'Six figures with no least carrier':'subsec:forms-no-carrier','Carriers and their composition':'subsec:forms-carriers'},
 'root_forms-gluing.tex':{'Relative compatibility is stronger than matching':'subsec:forms-matching-gap','Seven elementary objects and twenty-one figures':'subsec:forms-sigma-model','Infinite gluing needs an admitted union':'subsec:forms-infinite-gluing'},
 'root_forms-subdivision.tex':{'Extending a prescribed subdivision':'subsec:forms-extension-existence','Two objects with two different extensions':'subsec:forms-extension-nonunique'},
 'root_foliation-topoi.tex':{'Why the triangle marking removes the extra two-cells':'subsec:foliation-marking','Existence, morphisms and relative versions':'subsec:foliation-relative'},
 'root_coordinate-axioms.tex':{'Exact recognition from predicates':'subsec:coordinate-recognition'},
 'root_tame-structures.tex':{'Connectedness: the real field and other real closed fields':'subsec:tame-connectedness'},
 'root_forms-supports.tex':{'The seven-object test of the Boolean proposal':'subsec:forms-seven-polarity'},
}
for name,anchors in extra.items():
 p=base/'sections'/name;s=p.read_text()
 for title,label in anchors.items():
  needle='\\subsection{'+title+'}'
  assert needle in s,(name,title)
  if '\\label{'+label+'}' not in s:s=s.replace(needle,needle+'\n\\label{'+label+'}',1)
 p.write_text(s)
mapping=r'''R:SA20:A.101 eq:cone-alexander
R:SA20:A.102 thm:collar-choice-space
R:SA20:A.103 eq:collar-torus-group
R:SA20:A.105 subsec:cone-eleven-arrows
R:SA20:A.107 subsec:collar-existence
R:SA20:A.108 subsec:cone-existence
R:SA20:A.109 subsec:cone-eleven-arrows
R:SA20:A.110 subsec:cone-eleven-arrows
R:SA20:A.112 subsec:cone-eleven-arrows
R:SA20:A.113 subsec:collar-category-comparison
E:RESEARCH_SA20:A.701 prop:foliation-circle
E:RESEARCH_SA20:A.104 prop:cone-collapse-fiber
E:RESEARCH_SA20:A.106 thm:collar-choice-space
E:RESEARCH_SA20:A.111 eq:cone-derived-choice
E:RESEARCH_SA21:SA21-B-preliminary-admissibility prop:forms-tail-failure
E:RESEARCH_SA21:SA21-B-extension-unique subsec:forms-extension-nonunique
V:PARTITIONS:1.1 thm:least-local-test-partition
V:PARTITIONS:1.2 cor:least-embedded-smooth
V:PARTITIONS:5.1 cor:least-intrinsic-pl
V:PARTITIONS:5.2 subsec:regular-links
V:PARTITIONS:5.3 prop:triangulation-prescribed-failure
V:PARTITIONS:6.1 subsec:regular-cusp
V:PARTITIONS:6.2 subsec:regular-no-coarsening
V:PARTITIONS:6.3 subsec:regular-mixed
V:COLLARS:1.1 thm:collar-choice-space
V:COLLARS:1.2 prop:cone-collapse-fiber
V:COLLARS:5.1 thm:collar-face-component
V:COLLARS:5.2 ex:collar-hairpin
V:COLLARS:5.3 prop:tube-disk-segment
V:COLLARS:6.1 prop:tube-scalar-cylinder
V:COLLARS:6.2 ex:tube-cubic-lift
V:COLLARS:6.3 eq:tube-full-marked-map
V:COLLARS:7.1 lem:collapse-cell-like-fibers
V:COLLARS:7.2 thm:collapse-component-monoid
V:COLLARS:7.3 cor:collapse-finite-fibers
V:COLLARS:8.1 thm:pseudoisotopy-six
V:COLLARS:8.2 prop:pseudoisotopy-five
V:COLLARS:8.3 thm:stable-cycle-presentation
R:SA20:A.301 subsec:coordinate-recognition
R:SA20:A.302 thm:coordinate-exact-completion
R:SA20:A.305 thm:coordinate-zero-system
R:SA20:A.306 prop:coordinate-open-core
R:SA20:A.308 ex:coordinate-all-compact
R:SA20:A.309 subsec:tame-connectedness
R:SA20:A.702 subsec:foliation-marking
R:SA20:A.703 thm:foliation-recognition
R:SA20:A.704 subsec:foliation-relative
R:SA21:Atstar thm:forms-large-shadow
R:SA21:C-carriers subsec:forms-no-carrier
R:SA21:Sigma-gate eq:forms-sigma-gate
R:SA21:extension-exists subsec:forms-extension-existence
R:SA21:deployment-unique eq:forms-extension-deployment
R:CHARNEY:1.1 thm:charney-forgetting
R:CHARNEY:5.2 cor:charney-kan
R:CHARNEY:6.1 prop:charney-no-infimum
R:WRIGLEY:coordinates thm:topos-uniform-coordinates
R:RISO:shadows thm:riso-definability
R:LIN:AB thm:lowdim-infinite-rank
R:LIN:CD thm:lowdim-supports
R:SA21:prime-representation thm:forms-prime-representation
R:SA21:carrier-calculus eq:forms-carrier-composition
R:SA21:C6-C8 prop:forms-mixed-cycle
R:SA21:Cont-bridge subsec:forms-carriers
R:PRIMARY:local-shadow prop:forms-local-shadow
R:HUA:downset-inverse-image thm:forms-downset-maps
R:SA21:finite-gluing prop:forms-finite-gluing
R:SA21:matching-not-relative subsec:forms-matching-gap
R:SA21:filtered-union-failure subsec:forms-infinite-gluing
R:HUA:seven-object-polarity subsec:forms-seven-polarity
R:PRIMARY:shadow-admissibility-failure ex:forms-shadow-fork
R:PRIMARY:refinement-lattice-failure eq:forms-refinement-diamond
R:CHSJ:space-duality eq:morphisms-space-evaluation
R:CH:ortholattice-duality eq:morphisms-ortholattice-evaluation
R:CH:orthospace-duality eq:morphisms-ortholattice-evaluation
'''
mp=dict(line.split() for line in mapping.splitlines() if line.strip())
rootrows=read(base/'records_parts/root_RESULTS_CITED.tsv');assert set(mp)=={r['id'] for r in rootrows}
write(base/'records_parts/root_RESULT_PLACEMENTS.tsv',[{'id':r['id'],'section':r['section'],'label':mp[r['id']],'status':r['status'],'source_locator':r['identifier']+'; '+r['theorem']} for r in rootrows])
placements={}
for owner in ['root','v2','forms','v3']:
 for r in read(base/f'records_parts/{owner}_RESULT_PLACEMENTS.tsv'):
  assert r['id'] not in placements;r=dict(r);placements[r['id']]=r
rs=read(base/'RESULTS_CITED.tsv');assert set(placements)=={r['id'] for r in rs}
manifest=json.loads((base/'sections_support/section_manifest.json').read_text());order={r['section']:i for i,r in enumerate(manifest)}
# Earlier anchored statements consolidated in their current posted theorem are not repeated.
aliases={'R:SA20:A.102':'V:COLLARS:1.1','E:RESEARCH_SA20:A.104':'V:COLLARS:1.2','E:RESEARCH_SA20:A.106':'V:COLLARS:1.1'}
background={
'R:SA20:A.101':'classical prerequisite, explained at its use',
'R:SA20:A.103':'classical prerequisite, explained at its use',
'R:SA20:A.107':'classical prerequisite, explained at its use',
'R:SA20:A.108':'classical prerequisite, explained at its use',
'R:SA20:A.113':'classical prerequisite, explained at its use',

'E:RESEARCH_SA21:SA21-A01':'definition of the framework, not a new result',
'E:RESEARCH_SA21:SA21-A05':'definition of the framework, not a new result',
'FORMS:HJL:2.5':'classical prerequisite, explained at its use',
'FORMS:Bjorner:3.1':'classical prerequisite, explained at its use',
'FORMS:Winskel:2.8-2.10':'classical prerequisite, explained at its use',
'L:LURIE:A9.3':'classical exodromy prerequisite, explained at its use',
'L:LURIE:A7.1':'classical exit-category prerequisite, explained at its use',
'R:PRIMARY:local-shadow':'primary-manuscript theorem reconstructed, not advertised as a new finding',
}
# Literal mathematical characters in the authored one-line descriptions receive TeX notation.
math={'±':r'\pm','×':r'\times','Σ':r'\Sigma','β':r'\beta','θ':r'\theta','λ':r'\lambda','μ':r'\mu','π':r'\pi','φ':r'\varphi','χ':r'\chi','†':r'\dagger','′':r'\prime','→':r'\to','↓':r'\downarrow','−':'-','∞':r'\infty','∪':r'\cup','∫':r'\int','∼':r'\sim','≃':r'\simeq','≤':r'\le','≥':r'\ge','⊂':r'\subset','²':'{}^2','³':'{}^3','¹':'{}^1','⁰':'{}^0','⁴':'{}^4','⁻':'{}^-','ⁿ':'{}^n','₀':'{}_0','₁':'{}_1','₂':'{}_2','₃':'{}_3','₆':'{}_6','₇':'{}_7','₈':'{}_8'}
def tex(s):
 out=[]
 for c in s:
  if c in math:out.append('\\ensuremath{'+math[c]+'}')
  elif c in '&%$#_{}':out.append('\\'+c)
  elif c=='\\':out.append('\\textbackslash{}')
  elif c=='~':out.append('\\textasciitilde{}')
  elif c=='^':out.append('\\textasciicircum{}')
  else:out.append(c)
 return ''.join(out)
def status(s):
 low=s.lower()
 if low.startswith('refuted'):return 'Refuted; corrected scope or counterexample explained'
 if 'open' in low and not low.startswith('proved'):return 'Open in the stated scope'
 if low.startswith('claimed'):return 'Claimed in the cited source'
 if any(k in low for k in ['under','hypoth','conditional','requires','assuming']):return 'Proved under the stated hypotheses'
 return 'Proved; stated scope and checks recorded'
intro=r'''\frontmatter
\begin{titlepage}
\centering
\vspace*{1.4cm}
{\Large The algebraic geometry of Alexander Grothendieck\\and its development\par}
\vspace{2cm}
{\Huge\bfseries The Crossing\\of Tame Country\par}
\vspace{0.7cm}
{\LARGE Tame topology, stratified spaces\\and the geometry of forms\par}
\vspace{1.3cm}
{\Large Book V\par}
\vfill
{\large An AI-produced reference work\par}
\vspace{0.5cm}
{\large State of the subject: 4 December 2026\par}
\vspace{0.6cm}
{\normalsize Mathematical exposition and source audit by GPT-6 Astra\\OpenAI, ChatGPT Pro mode\par}
\end{titlepage}

\chapter*{The purpose of this book}
\addcontentsline{toc}{chapter}{The purpose of this book}
\label{sec:purpose}

This is a reference work on the state of tame topology, stratified
spaces and Grothendieck's geometry of forms on 4 December 2026.
It consolidates the Montpellier manuscripts, the recent work
arising from their AI-assisted edition, the current Hexagon
papers and the classical and recent literature needed to read
them. It is long because the constructions and arguments are
explained, including the examples that show where a proposed
axiom or comparison fails. It makes no claim to a new theorem
of its own.

The central question is how much geometry survives when a space
is replaced by finite or locally finite data. Functions retain
Boolean algebras of subsets; closed carriers retain incidence;
links and collars retain normal geometry; sheaves retain
monodromy and higher coherence; abstract figures retain the
relations needed to speak about refinement and support. The
book follows those replacements far enough to calculate what
each preserves and what it forgets.

The main edition restates the mathematics independently in modern
notation. Rights in Grothendieck's writings belong to his heirs,
so his sentences are not reproduced in the Hexagon version.
Each primary discussion gives its cote and scans and points to
\href{https://github.com/KokunoYumeto/grothendieck-montpellier-archive}{the transcription and English edition on GitHub},
where the original wording can be consulted and removed if the
rights holders request it. A companion reader inserts selected
French passages with their supplied English translation from
one separately generated module. The mathematical exposition is
the same in both editions.

The source basis includes every one of the 1,257 supplied French
pages and every supplied English counterpart. Documentary pages
were read for mathematical context and dates; private personal
content is excluded. Page records, proof checks and bibliographic
reading scopes accompany the book. They distinguish actual
reading from a source's own claim of review or formalization.
The following index gives the recent results and checked
resolutions reported here; the later chapters supply their
hypotheses, exact source locators, computations and arguments.

\section*{New findings}
\addcontentsline{toc}{section}{New findings}
\label{sec:new-findings}

Each entry is a concise guide to the argument at the indicated
page, not an additional claim of historical priority. Earlier
and posted formulations of the same result are consolidated.
Classical prerequisites and definitions are explained where
used rather than counted as new findings. ``Proved'' describes
the mathematical status established in the named source and
its recorded reading; it does not assert journal refereeing.
The full qualification of a conditional statement is part of
its proof discussion.

'''
selected=[r for r in rs if r['id'] not in aliases and r['id'] not in background]
def first_section(row):return re.search(r'sec:[A-Za-z0-9._:-]+',row['section']).group(0)
selected.sort(key=lambda r:(order[first_section(r)],rs.index(r)))
out=[intro];chapter=None;listing=[]
for r in selected:
 sec=first_section(r);m=manifest[order[sec]]
 if m['chapter']!=chapter:
  if chapter is not None:out.append('\\end{enumerate}\n')
  chapter=m['chapter'];out.append('\\subsection*{'+m['chapter_title']+'}\n\\begin{enumerate}[leftmargin=2em,itemsep=0.35em,parsep=0pt]\n')
 lab=placements[r['id']]['label'];p=base/m['file'];assert '\\label{'+lab+'}' in p.read_text(),(r['id'],lab)
 out.append('\\item '+tex(r['statement'].rstrip('.'))+'. \\emph{'+status(r['status'])+'}. Argument: p.~\\pageref{'+lab+'}.\n')
 listing.append({'id':r['id'],'label':lab,'section':sec,'status':r['status']})
if chapter is not None:out.append('\\end{enumerate}\n')
out.append(r'''
\section*{Reading routes and notation}
\addcontentsline{toc}{section}{Reading routes and notation}

The five chapters follow the edition's mathematical order. A
reader primarily interested in geometric topology can begin
with tame structures and partitions, then follow triangulation,
metric resolution and collars into the concordance calculations.
A reader interested in sheaves and moduli can move from closed
carriers to stratified topoi, recollement, coherent descent and
the Charney--Lee category. The final two chapters develop the
abstract geometry of figures: first the later support and
workshop theory, then the earlier attempts and their exact
carrier, compatibility and extension problems.

A finite poset or graph in this book is an actual calculable
model. Its vertices, relations and admitted subsets are stated
before it is used. A topological or categorical comparison is
always accompanied by the category, variance, marked data and
range in which it is asserted. Definitions local to one draft
are not silently substituted for the definitions of another.
In particular, incidence, refinement and subdivision denote
different relations; ordinary and definable connectedness are
distinguished; and a set of strata does not stand in for its
exit category.

The mathematical arguments are organized by these questions,
not by the papers that supplied their answers. A result is
stated in one place and subsequently cited there. References
identify exact theorem numbers or proof passages; the
accompanying records give the limits of each source reading.
An unresolved question is presented as such, with the extra
hypothesis that would settle the particular step when that
hypothesis is known.

\tableofcontents
''')
(base/'sections_support/frontmatter.tex').write_text(''.join(out))
(base/'audit/NEW_FINDINGS_INDEX.json').write_text(json.dumps({'entries':listing,'consolidated_aliases':aliases,'background_exclusions':background},ensure_ascii=False,indent=2)+'\n')
print({'findings':len(selected),'placements':len(placements),'root_placements':len(rootrows)})
