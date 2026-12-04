#!/usr/bin/env python3
"""Assemble an editorial outline from already reader-authored thematic records."""
import csv,re,json
from pathlib import Path
P=Path(__file__).resolve().parents[1]
PLAN='''
Functional analysis: rearrangement, operator size and determinants
rearrangements|Distribution functions and decreasing rearrangements
symmetric-functionals|Symmetric functionals and convexity
functional-ideals|Function spaces, operator ideals and the meaning of symmetry
hilbert-tensors|Hilbert tensor products and singular-value decompositions
schatten-classes|Schatten classes, compressions and summability
exterior-powers|Exterior powers and multiplicative size
 determinants|Entire determinants, trace identities and spectral logarithms
multiplier-algebras|Double centralizers and multiplier algebras
banach-algebras|Spectral radius and inversion
haar-measure|Constructing Haar measure
 duality|Topological duality and group algebras
integrated-representations|Integrating a representation
vector-measures|Vector measures and integration
Analysis and topology among the working documents
uniform-spaces|Uniform structures and symmetric entourages
general-topology|Quotients, products and gluing
function-algebras|Recovering a space from its functions
convexity|Separating convex sets
smooth-approximation|Smoothing with support and error control
complex-analysis|Primitives, Cauchy's theorem and power series
winding-homotopy|Winding numbers and the parameter-grid argument
residues|Laurent expansions and the residue calculation
analytic-series|Banach-valued analytic series
analysis|Analytic operators, homotopies and positivity
Local algebra and valuations
graded-algebra|Graded linear algebra and algebra constructions
linear-algebra|Linear systems, determinants and elementary transformations
exterior-algebra|Exterior duality and contraction signs
graded-completion|Completion degree by degree
completion|Filtered modules, Artin–Rees and exact completion
filtered-enveloping|The PBW filtration and noetherianity
local-algebra|Differentials, regularity and a depth erratum
orders-local-algebra|Orders, differents and local module calculations
primary-decomposition|Primary decomposition and associated primes
module-divisors|Module divisors and length
cartier-divisors|Cartier divisors and invertible ideals
local-models|Local models and polynomial equations
valuations|Valuation rings, places and pseudolimits
valuation-extensions|Approximation and extension of valuations
local-fields|Local fields and the ultrametric inequality
valuation-topologies|Completeness, maximality and valuation topology
valuation-modules|Purity and modules over a valuation ring
dvr-duality|Algebraic and continuous duality over a discrete valuation ring
nonarchimedean-approximation|Nonarchimedean approximation by polynomials
nonarchimedean-integration|Integrating over a local field
ramification|Ramification groups and conductors
quadratic-algebras|Quadratic algebras and their involutions
field-theory-excerpts|Separability and field-theoretic constructions
Sheaves, bundles and local geometric constructions
sheaves|Sheaf operations and their stalks
topological-sheaves|Softness, fineness and extension by zero
etale-topology|Étale neighborhoods and locally constant objects
topos-points|Points as fiber functors
cohomological-comparison|Comparison in degree zero
homological-algebra|Exact sequences, tensors and derived obstructions
injective-modules|Divisibility and injectivity over a PID
derived-limits|Inverse limits and their derived obstruction
topological-modules|Modules with topology
manifolds|Transversality, tangent spaces and orbits
vector-bundles|Operations on vector bundles
associated-bundles|Principal bundles and associated bundles
jets|Jets, principal parts and composition
local-jets|Coefficient-prefix ideals and a last nonzero jet
differentiation|Differentiation in geometric constructions
orientation-theory|Orientation data and local systems
orientation|Boundary and tensor-product signs
linear-systems|Linear systems, pencils and base loci
birational-models|Common local rings and separatedness
compactification-excerpts|Compactification fragments and their hypotheses
surface-excerpts|Surface calculations and their geometric scope
abelian-varieties|Divisors, translation and the dual abelian variety
Groups, quotients and invariant theory
groups|Group constructions and extensions
representations|Representations and tensor reciprocity
formal-groups|Formal group laws
topological-groups|Topological groups and their representations
root-systems|Root systems, lattices and exceptional tables
hyperplane-arrangements|Walls, chambers and local finiteness
coxeter-groups|Coxeter elements and source–sink moves
git|Numerical stability and geometric invariant theory
quotients|Categorical and geometric quotients
quotient-obstructions|When a quotient is not a scheme
invariant-theory|Cocharacters, instability and reductivity
topos-specialization|Specialization and the meaning of a fundamental group
cohomological-rigidity|Depth and Henselian comparison with precise coefficients
flat-bundles|Flat surface bundles and the Euler class
Quadratic and cohomological invariants
quadratic-geometry|Quadratic geometry over ordered and arbitrary fields
quadratic-forms|Stiefel–Whitney classes and their normalization
graded-brauer|Graded central simple algebras and parity
quadratic-arithmetic|Witt groups and arithmetic local–global invariants
galois-invariants|Quadratic torsors and Galois cohomology
milnor-witt|Pfister forms, Milnor symbols and the fundamental ideal
witt-cancellation|Cancellation and odd-degree descent
trace-forms|Trace forms and resolvents
normal-bases|Self-dual normal bases
exceptional-invariants|Octonions, Albert algebras and exceptional groups
negligible-cohomology|Negligible classes and representation lifting
Combinatorics, topology and other side roads
rearrangement|Convolution packing and finite rearrangement
positional-games|Winning, safety and positional strategies
go-counting|Counting territory and the limits of a proposed strategy
graph-embeddings|Graphs embedded in surfaces
elementary-counting|Binary counts and documentary diagrams
rigidity|Rigidity and geometric announcement leads
vision|Optical constructions and the geometry of vision
higher-symmetry|Crossed modules and two-stage symmetry
james-construction|The James construction and noncommutative products
Elliptic curves, congruences and modularity
elliptic-formulary|The pole filtration and the Weierstrass formulary
elliptic-moduli|Coordinate changes, twists and automorphisms
modular-forms|Integral modular forms and small characteristics
modular-congruences|Partition congruences and coefficient recursions
padic-hecke|Residual Hecke matrices and p-adic modular forms
coefficient-computation|Exact arithmetic and coefficient complexity
elliptic-modularity-current|Geometric prime switching and the 2026 modularity proofs
The programme: cohomology, deformation and representability
research-programme|From tensor products to a geometric programme
derived-functors-bridge|Derived functors as a working language
k-theory-bridge|Exterior operations, K-theory and G-theory
descent-bridge|Descent data and effective gluing
excellence-bridge|Excellent rings and formal fibers
analytic-moduli-bridge|Proper analytic families, duality and moduli
fppf-cohomology|Flat cohomology and characteristic-p coefficients
fppf-duality|Finite flat duality over local and global fields
crystals-bridge|Connections, divided powers and crystals
finite-flat-bridge|Finite flat groups and deformation
neron-models|Néron models and extension of morphisms
approximation-bridge|Greenberg and Artin approximation
conductors-lefschetz|Conductors and trace formulas
arithmetic-duality|Duality on arithmetic schemes
topos-homotopy|Homotopy types associated with topoi
algebraic-spaces|Quotients, descent and fields of moduli
higher-ampleness|Ampleness beyond divisors
homogeneous-vanishing|Vanishing on homogeneous spaces
intersection-bridge|Chow groups and refined pullback
equivalence-cycles|Comparing equivalence relations on cycles
albanese-kernels|Products of zero-cycles and the Albanese kernel
relative-rosenlicht|Rosenlicht constructions in families
higher-adeles|Adeles along flags
arithmetic-motives|Motives over arithmetic bases
foundations-programme|The separate local foundations behind the programme
seminar-leads|Six seminar leads and the hypotheses they require
representability-bridge|Hilbert, Picard and representability criteria
etale-finiteness|Étale finiteness and wild counterexamples
riemann-roch|Riemann–Roch in explicit calculations
riemann-hilbert|Connections, local systems and regular holonomic modules
degeneration-bridge|Degeneration, monodromy and limiting structure
cohomology-history|Formal functions, GAGA and the cohomological synthesis
Tensor categories, motives and current arithmetic
tannakian-reconstruction|Reconstruction from a fiber functor
fibre-gerbes|Fiber functors, torsors and gerbes
tannakian-polarizations|Weil forms and compatible polarizations
tate-triples|Weights, parity and Tate objects
abelian-motives-current|CM Hodge classes and their arithmetic consequences
profinite-representations|Which representations a profinite completion remembers
anabelian-bridge|The punctured line and a faithful Galois action
zeta-current|Zeta functions, weights and the certified Dirichlet GRH proof
Documents and the making of the reference work
bibliography-history|Bibliographies as leads and witnesses
documents|Documentary limits and mathematical provenance
'''
# These are editorial reassignments of already authored semantic rows.
MID={55:'fppf-cohomology',56:'fppf-duality',57:'conductors-lefschetz',58:'riemann-roch',59:'abelian-motives-current',60:'conductors-lefschetz',61:'arithmetic-duality',62:'crystals-bridge',63:'analytic-moduli-bridge',64:'riemann-roch',65:'neron-models',66:'approximation-bridge',67:'fibre-gerbes',68:'topos-homotopy',69:'topos-specialization',70:'representability-bridge',71:'algebraic-spaces',72:'higher-ampleness',73:'homogeneous-vanishing',74:'cohomological-rigidity',75:'tannakian-reconstruction',76:'foundations-programme',77:'intersection-bridge',78:'equivalence-cycles',79:'albanese-kernels',80:'relative-rosenlicht',81:'higher-adeles',82:'arithmetic-motives',83:'foundations-programme',84:'seminar-leads',85:'cohomology-history',86:'research-programme'}
def read(name):
 return list(csv.DictReader((P/name).open(),delimiter='\t'))
def write(name,rows,cols=None):
 with (P/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols or list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
ideas=[];owners={}
for f,owner in [('IDEAS_READ_EARLY.tsv','early'),('DOCUMENTS_THEMES.tsv','documents'),('IDEAS_ROOT.tsv','root'),('IDEAS_MIDDLE.tsv','middle')]:
 for r in read('records/'+f):
  if f=='IDEAS_MIDDLE.tsv':
   n=int(r['id'].split('M')[-1]);r['section']='sec:'+MID[n] if n in MID else r['section']
   if n==37:r['section']='sec:graded-brauer'
   if 55<=n<=86 and n not in (69,74):owner_row='root'
   else:owner_row='middle'
  else:owner_row=owner
  if r['section'] in ['sec:elliptic-formulary','sec:elliptic-moduli','sec:modular-forms']:owner_row='root'
  owners[r['id']]=owner_row;ideas.append(r)
write('IDEAS.tsv',ideas)
sections=[];group=''
for line in PLAN.strip().splitlines():
 line=line.strip()
 if '|' not in line:group=line;continue
 key,title=line.split('|');sections.append({'section':'sec:'+key.strip(),'title':title,'group':group})
known={s['section'] for s in sections}
assert not {r['section'] for r in ideas}-known,{r['section'] for r in ideas}-known
write('records/SECTION_PLAN.tsv',sections)
write('records/WRITING_OWNERS.tsv',[{'id':r['id'],'section':r['section'],'writer':owners[r['id']]} for r in ideas])
for base,prefix in [('LITERATURE','LITERATURE_'),('FIELD','FIELD_'),('RESULTS_CITED','RESULTS_')]:
 rows=[]
 for f in sorted((P/'records').glob(prefix+'*.tsv')):rows+=read('records/'+f.name)
 # Normalize a historical candidate label to the actual section label.
 for r in rows:
  for k,v in r.items():r[k]=v.replace('sec:roots','sec:root-systems')
 write(base+'.tsv',rows)
anchors=read('../HEXAGON_SERIES_W_CAMP/index/ANCHORS_W.tsv')
def anchor_section(r):
 if r['paper']=='TRACE_DET' or '01497' in r['paper']:return 'sec:determinants'
 if r['our_id'].endswith('K-counterexample'):return 'sec:rearrangement'
 if r['our_id'].endswith(':tau'):return 'sec:equivalence-cycles'
 if '01476' in r['paper'] or '00026' in r['paper']:return 'sec:cohomological-rigidity'
 if r['scan']=='12':return 'sec:local-algebra'
 if r['scan'] in ('34','36'):return 'sec:invariant-theory'
 return 'sec:quotients'
lit=read('LITERATURE.tsv');field=read('FIELD.tsv');results=read('RESULTS_CITED.tsv');pages=read('READING.tsv')
lines=['# Notes from the Camp: mathematical outline','',
'Editorial plan, 4 December 2026. Part A was completed before this outline: all 1,037 supplied French pages and the 1,029 English counterparts were read, with a reader-authored page record and a substantive cote note. The thematic inventory currently contains 266 entries. This plan follows the mathematics within the three map divisions: functional analysis; documents and reused writings; the application dossier and attached texts. Connections across divisions are made where they avoid repeating a theorem.','',
'## Writing and audit protocol','',
'The first substantive section is `sec:rearrangements`. It is written in full and independently audited before any later mathematical prose. Front matter will say what the book is, give a “New findings” index with page references, and state what the reader gains. Each section below must define its objects, reconstruct the manuscript calculation in new language, work its stated example, explain the source proofs it uses, distinguish claims from checked results, and report a current arXiv/web search. The final documentary and methods sections explain provenance without publishing private content.','',
'`records/WRITING_OWNERS.tsv` identifies the writer of every thematic entry. Shared labels denote a single assembled section, with separately authored contributions where necessary. The root writer takes the programme strands and the elliptic/formulary material after directly rereading their source pages. The middle writer retains the anchored specialization and rigidity results.','',
'Every entry of the five coverage records is assigned below or in the page-assignment appendix. Literature and field records are extended only after the actual source research, then their assignment is added to this outline before the corresponding prose is drafted. Anchor locations are listed even when several rows point to the same result; they are not treated as distinct theorems. Absent legacy proof files are investigated at public primary sources and never silently replaced by an invented source status.','']
last=''
for i,s in enumerate(sections,1):
 if s['group']!=last:lines+=['## '+s['group'],''];last=s['group']
 rows=[r for r in ideas if r['section']==s['section']]
 lines+=['### '+str(i)+'. '+s['title']+' — `'+s['section']+'`','']
 for r in rows:
  lines+=['- **'+r['id']+'** ('+r['cotes_scans']+'; writer: '+owners[r['id']]+'). '+r['what_the_reader_learns']+' Worked computation: '+r['example_and_what_it_computes']]
 ar=[r for r in anchors if anchor_section(r)==s['section']]
 if ar:
  lines+=['','Anchored results: '+ '; '.join('`'+r['our_id']+'` at '+r['cote']+'/'+r['scan'] for r in ar)+'.']
 lr=[r for r in lit if s['section'] in r['section']]
 if lr:lines+=['','Literature already read: '+'; '.join(r['work']+' — '+r['statement_used'] for r in lr)]
 fr=[r for r in field if s['section'] in r['section_or_why']]
 if fr:lines+=['','Field decisions already recorded: '+'; '.join(r['source']+' — '+r['decision'] for r in fr)]
 lines+=['']
lines+=['## Page-record assignment appendix','',
'The page-level map remains the reader-authored `READING.tsv`. The following normalization maps its earlier working labels to the definitive section labels above; it changes no semantic reading. A page may feed several sections. Documentary exclusions remain explicit reasons rather than fabricated mathematical treatments.','',
'| Working label or range | Definitive assignment |','|---|---|',
'| cote60 local algebra; cote57/60 divisors | `sec:orders-local-algebra`; `sec:module-divisors` |',
'| documents-reader local algebra and divisors | `sec:local-models`; `sec:cartier-divisors` |',
'| cote62 valuation pages | `sec:valuation-extensions` |',
'| cote63 elliptic models and integral modular forms | `sec:elliptic-formulary`; `sec:elliptic-moduli`; `sec:modular-forms` |',
'| cote133 graded algebra | `sec:graded-brauer` |',
'| `sec:graphs-surfaces` | `sec:graph-embeddings` |',
'| `sec:module-duality` | `sec:dvr-duality`; `sec:valuation-modules` where appropriate |',
'| `sec:cohomological-descent` | `sec:cohomological-comparison` |',
'| cote35 torsor lead | `sec:formal-groups` and `sec:quotients` |',
'| cote66 and the programme pages | The individually assigned thematic entries W-M055–W-M086 above, plus the programme entries W-R28–W-R42 |','',
'## Audit assignments','',
'The documents reader audits the first section and subsequently the root writer’s raw-page contributions. The root writer audits middle and documents sections; the middle writer audits early sections after the pilot and selected root contributions. Additional cross-review is assigned by statement expertise, always to a nonauthor. Audit rows must check actual prose and actual pages, not merely labels or record presence. After repairs, the complete assembled book is read once as a specialist and once for explanatory continuity, followed by every-page inspection of both rendered PDFs.','']
(P/'OUTLINE.md').write_text('\n'.join(lines))
print('Outline:',len(ideas),'themes;',len(sections),'sections;',len(anchors),'anchor locations')
