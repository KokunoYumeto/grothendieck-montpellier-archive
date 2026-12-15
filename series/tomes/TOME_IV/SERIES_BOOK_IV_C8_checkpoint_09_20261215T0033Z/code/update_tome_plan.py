"""Refresh the current chapter map from the actual include order and inventory."""
from pathlib import Path
import collections,csv,re,json
ROOT=Path(__file__).resolve().parents[1]
main=(ROOT/'TOME.tex').read_text()
def expand(text,stack=()):
 def sub(m):
  name=m[1];p=ROOT/(name if name.endswith('.tex') else name+'.tex')
  if name=='front/tome_plan' or not p.exists():return ''
  if p in stack:raise RuntimeError('cyclic input '+str(p))
  return expand(p.read_text(),stack+(p,))
 return re.sub(r'\\input\{([^}]+)\}',sub,text)
body=expand(main.split('\\mainmatter',1)[1].split('\\appendix',1)[0])
chapters=list(re.finditer(r'\\chapter(?:\[[^\]]*\])?\{([^}]+)\}',body))
subjects={
'ch:finite-evaluation':'Finite-grid identities and interpolation provide exact tests for the polynomial calculations used later.',
'ch:flags':'Finite flags reconstruct normalized cellular filtrations and their morphisms, subject to the stated sphere and manifold-link conditions.',
'ch:triangulated':'Colored triangles, modular kernels and cusp data describe simultaneous triangulations and their arithmetic realizations.',
'ch:regular':'Regular incidence figures over rings are described through conics, affine quadrics and explicit coordinate conditions.',
'ch:quadratic-algebras':'Quadratic algebras and their relative products are compared through their actual module and coefficient maps.',
'ch:extension-comparisons':'Parity conditions, extensions and comparison maps control the descent of the quadratic constructions.',
'ch:scalar-coefficients':'Scalar conventions, tensor kernels and boundary maps are followed through changes of base.',
'ch:binary-forms':'Binary quadratic forms are related to value lines, norm torsors and their local coefficient charts.',
'ch:quadratic-covers':'Reflections and discriminant loci are related to quadratic covers and their base-change maps.',
'ch:quadratic-spectra':'Quaternion constructions and quadratic schemes are studied through norm, trace and coefficient coordinates.',
'ch:basis-triangles':'Triangle operations, pinned maps and stabilizers reconstruct bases and their affine or projective configurations.',
'ch:polygonal-gluing-good-vertices':'Common-arc gluing and good vertices are proved with explicit region formulas, including the permitted collinear boundary subdivisions.',
'ch:three-nets-bitorsors':'Coherent bitorsors, cyclic closure and loop coordinates determine the exact group-net image and its nonassociative obstructions.',
'ch:three-central-splittings':'Three oriented splittings classify central extensions by quadratic maps and identify the diagonal obstruction to a symmetric polar refinement.',
'ch:cubic-partial-sections-root-planes':'The 27-line incidence graph is reconstructed from partial sections, with sixers, the Weyl action, grids, root planes and the inverse partition correspondence.',
'ch:cubic-triads-double-sixes':'Independent triads, double-sixes and their complementary graphs determine coorientations, inner actions, swap subgroups and exact normalizers.',
'ch:relative-cubic-grids':'Relative grid positions are classified by explicit coordinates, canonical envelopes, nested marked structures and their inverse correspondences.',
'ch:trialitarian-symmetry-counts':'Canonical triangle symmetries yield exact generated groups, faithful sections and marked-grid counts; inner factors give common bitorsors, and the fifteen-point incidence duality has explicit choice and morphism scopes.',
'ch:trialitarian-double-covers':'Graphs with unique triangle completions are reconstructed from three fibres and coherent double covers, with exact quotient conditions and a corrected characterization of their canonical triangle symmetries.',
'ch:cubic-square-envelopes':'Squares and their marked forms determine canonical nine-point envelopes, with explicit extension maps and precisely scoped complement duality.',
'ch:hexagon-torsors-polygons':'Hexagon torsors and polygon structures are compared through explicit inverse maps, with their stated morphisms and orientation conventions.',
'ch:pentagon-icosahedron-naturality':'The naturality obstruction on twelve unoriented polygons is proved, and directed cyclic orders of a specified parity give a corrected polyhedral functor.',
'ch:topological-regions':'Cutting and gluing, regular open regions and graph separation are compared with the precise topological assertions in the manuscript.',
'ch:pinned-quadratic-models':'Pinned models, orthogonal frames and continuant coordinates are related by their explicit local and projective maps.',
'ch:quadratic-characteristic-classes':'Characteristic classes, Clifford conics and Kummer products are computed for the specified quadratic families.',
'ch:finite-chern-ranks':'A unique finite coordinate for each mod-two Chern polynomial yields operation laws and explicit bundles at the sharp common and individual ranks.',
'ch:universal-quadratic-bundles':'Universal nondegenerate quadratic families are described by their cohomology rings, coefficient inverses, flag maps and geometric pullbacks.',
'ch:generic-arithmetic-restriction':'Ordered residues recover the generic characteristic-class image, with explicit rational, integral and projective coefficient maps.',
'ch:miyazaki-quotients':"Alternating Euler quotients are constructed and compared with Miyazaki's exact versioned coordinate and classification statements.",
'ch:incidence-order':'Incidence and order data are reconstructed through residue maps, arrangements and the resulting Euler and homotopy calculations.',
'ch:convolution':'Convolution chains and relative positions are analyzed through their concentration, boundary and interval conditions.',
'ch:profinite':'Elementary operations on product-one systems are compared with the associated algebraic and profinite constructions.',
'ch:cs-working':'Normalized caps, sewing charts and collar response maps are constructed on their stated analytic domains.',
'ch:arithmetic':"Dessins and cyclotomic constructions are connected to the arithmetic bounds of Alp\\\"oge and an anonymous collaborator through the reductions of Elkies and Surroca.",
'ch:section-functors':"Grothendieck's section functors are studied through constructible descent, Hom base change and generic Tor maps.",
'ch:connections-cartier':"Projective and tensor connections are related to Cartier's differential forms by explicit comparison maps.",
'ch:scalar-transport':'Scalar transport is recovered from the specified crystalline structures and their descent data.',
'ch:cubic-lines-roots':'Cubic-surface lines and sixes are related to the corresponding root-lattice coordinates.',
'ch:polyhedral-reflections':'Polyhedral coordinates and reflection coefficients are reconstructed with their parameter and characteristic restrictions.',
'ch:marked-frames-invariants':'Marked frames, dual vertices and invariant subspaces are compared by their actual coordinate maps.',
'ch:kummer-products':"Seven independent cup products are identified in Grothendieck's specified Kummer family.",
'chap:cubic-graph-paths':"Hexagons and paths in the cubic graph are related to Dolgachev's Steiner stabilizers.",
'ch:cote76-incidence-links':'Finite incidence structures are tested by their manifold links and compared with flag-variety models.',
'ch:cote77-quadratic-identities':'Discriminants, oriented frames and trace identities provide explicit coordinates for the quadratic constructions.',
'ch:isotropic-flags-stabilizers':'Isotropic flags and orthogonal stabilizers are described through their specified schemes and group actions.',
'c78:real-polygon-section':'Real regular polygons are analyzed through the order-two parameter and its exact geometric scope.',
'c22:stellar-quadratic-section':'Stellar powers and quadratic equations determine the stated regular-polygon coefficient relations.',
'c23:affine-conic-chapter':"Godsil's theorem yields the unique conic containing the specified finite affine orbits beyond four vertices."}
plan=['\\chapter*{Plan of the tome}','\\addcontentsline{toc}{chapter}{Plan of the tome}', 'This working plan lists the chapters currently printed and the remaining subject groups. Printed chapters remain open to further mathematical additions. Their page references refer to this edition. The remaining groups are provisional because not every inventory row yet has a mathematical placement.']
md=['## Current chapter plan, 14 December 2026','','| Chapter | Subject | Manuscript cotes | State |','|---|---|---|---|'];record=[]
for j,m in enumerate(chapters):
 seg=body[m.end():chapters[j+1].start() if j+1<len(chapters) else len(body)];lab=re.search(r'\\label\{([^}]+)\}',seg).group(1);title=m[1]
 cotes=sorted(set(re.findall(r'GrothCote([0-9]+(?:-[0-9]+)?)',seg)),key=lambda x:tuple(map(int,x.split('-'))))
 if lab=='ch:flags':cotes=['76']
 if lab=='ch:polygonal-gluing-good-vertices':cotes=['71']
 coverage=('cotes~'+', '.join(cotes)) if len(cotes)>1 else ('cote~'+cotes[0] if cotes else '')
 if not coverage:coverage='common methods, with no separate manuscript passage assigned' if lab=='ch:finite-evaluation' else 'further developments, with no additional manuscript passage assigned'
 sentence=subjects.get(lab,'This chapter develops '+title[:1].lower()+title[1:]+'.')
 plan+=['\\paragraph{Chapter~\\ref{'+lab+'}. '+title+'}',sentence+' Manuscript coverage: '+coverage+'. Printed, p.~\\pageref{'+lab+'}; further additions are in progress.']
 def plain(x):return x.replace('~',' ').replace('Alp\\\"oge','Alpöge').replace('Alp\\"oge','Alpöge')
 md.append(f'| {j+1}. {plain(title)} | {plain(sentence)} | {plain(coverage)} | Printed; further additions in progress. Anchor `{lab}`. |')
 record.append({'chapter':j+1,'title':title,'label':lab,'cotes':cotes})
inventory=list(csv.DictReader((ROOT/'INVENTORY.tsv').open(),delimiter='\t'));unprinted=[r for r in inventory if r['printed_label']=='not printed']
groups=[('Graphs, incidence, and cartographic sets','69, 70, 76',r'graph|cartograph|incidence|flag|combinatorial'),('Maps on surfaces and conformal geometry','67, 68, 71, 79',r'conformal|surface|sewing|triangulat|teichm|map|modular'),('Regular figures, realizations, and polyhedral actions','72, 74, 75, 82, 83, 84, 85',r'regular|polyhed|realiz|icosahed|cube|tetrahed|basis|triangle'),('Cyclotomy, polygons, and arithmetic constructions','78, 87, 88, 119',r'cyclotom|polygon|arithmetic|kummer|dessin|convolution|alpo|elkies|surroca'),('Quadratic forms, extensions, and orthogonal groups','77, 84',r'quadratic|orthogonal|discriminant|quaternion|involution|norm|scalar|tensor'),('Further constructions and source problems','the cotes identified in the corresponding source records',r'.*')]
counts=collections.Counter()
for row in unprinted:
 text=' '.join(row.get(k,'') for k in ('source_id','statement','place'))
 for j,(_,_,pat) in enumerate(groups):
  if re.search(pat,text,re.I):counts[j]+=1;break
plan+=['\\section*{Chapters to come}','The '+str(len(unprinted))+' inventory rows without a printed label are grouped below by the subject words presently recorded for them. These are counts of rows, not counts of distinct proved statements. The final group includes records whose statements have not yet been transcribed into the inventory; its subdivision awaits that reading. The proposed chapter numbers follow the current printed chapters and may change when those records are placed.']
for j,(title,cotes,_) in enumerate(groups):
 n=len(chapters)+j+1;cover=('cotes~' if re.match(r'\d',cotes) else '')+cotes
 plan+=['\\paragraph{Proposed Chapter '+str(n)+'. '+title+'}','This chapter will treat '+title[:1].lower()+title[1:]+'. Manuscript coverage: '+cover+'. To come: '+str(counts[j])+' presently unprinted inventory rows.']
 md.append(f'| Proposed {n}. {title} | Provisional lexical group of {counts[j]} unprinted rows. | {cover.replace("~"," ")} | To come; mathematical placement remains open. |')
(ROOT/'front/tome_plan.tex').write_text('\n\n'.join(plan)+'\n')
p=ROOT/'TOME_PLAN.md';old=p.read_text();marker='# Book IV: mathematical order and admission plan';history=old[old.index(marker):] if marker in old else ''
p.write_text('\n'.join(md)+'\n\n## Historical admission notes\n\nThe inherited notes below use the chapter numbers recorded at their original dates. The current order is the table above. No earlier admission or proof claim is made anew by this plan refresh.\n\n'+history)
(ROOT/'records/build/CHAPTER_PLAN.json').write_text(json.dumps({'chapter_count':len(chapters),'chapters':record,'unprinted_rows':len(unprinted),'unprinted_groups':{groups[j][0]:counts[j] for j in range(len(groups))}},indent=2)+'\n')
print(json.dumps({'chapter_count':len(chapters),'new_chapters':[r for r in record if r['label'] in ('ch:finite-chern-ranks','ch:universal-quadratic-bundles','ch:generic-arithmetic-restriction','ch:miyazaki-quotients')],'unprinted_rows':len(unprinted),'group_counts':dict(counts)},indent=2))
