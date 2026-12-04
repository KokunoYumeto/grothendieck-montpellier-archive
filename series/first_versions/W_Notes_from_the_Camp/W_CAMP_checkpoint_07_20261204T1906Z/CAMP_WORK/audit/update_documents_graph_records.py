"""Reader-authored semantic records after all seven raw leaves were reread; execute once."""
import csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def ap(n,rows):
    with (R/'records'/n).open('a') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
ap('SOURCES_READ_DOCUMENTS.tsv', [[
 'sec:graph-embeddings',
 'Cote132 scans030–032 followed by026–029, all seven leaves reread in full French beside English immediately before drafting. Two signed public Ladegaillerie1974 offprints; no His passage. Incidental unlabeled sketch on029 not assigned an invented surface interpretation.',
 'Ladegaillerie1974a full1401–1403 and1974b full129–132. Colin de Verdiere/de Mesmay arXiv1310.2745v1 full31pp previously read; Theorems1–2 and scope pp1–4, full stable-family proof Theorem6/Lemmas8–13 pp8–13, complete Theorem14 proof pp14–20, fixed-vertex proof pp24–26 reread during writing. Algorithms §§5 and exceptional surfaces§7 were read in the earlier full reading. Curve-shortening and standard surface topology remain explicit classical inputs, not a claim that every cited dependency was independently reread.'
]])
ap('LITERATURE_READ_DOCUMENTS.tsv',[
 ['Colin de Verdière, É., & de Mesmay, A. (2014). Testing graph isotopy on surfaces. Discrete & Computational Geometry51(1),171–206.',
  'Theorem14 pp14–20: bounded-use finite-cycle criterion, at most four traversals per edge. Stable-family Theorem6 pp8–13, Theorems1–2 p3 and §§5 pp21–22, Theorems28–29 pp25–26 fixed vertices. Locators are author preprint.',
  'sec:graph-embeddings','https://arxiv.org/pdf/1310.2745; complete31pages read, exact central proofs reread at writing. Published2014metadata verified from author institutional paper; displayed2021typesetting date not treated as a new theorem date.']
])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
checks=[
 ('W:GRAPH:combinatorial','raw reading and reconstruction','Finite-star graph suppresses valence2; isolated circles retain orientation pairs and isolated points remain. Compatible combinatorial maps extend edgewise, interval maps isotopic, circle degree±1 supplies isotopy class.'),
 ('W:GRAPH:ribbon','raw reading and explicit permutation computation','rho alpha gives boundary cycles. Bouquet rho(a A b B) gives(a b)(A)(B), b3 g0; rho(a b A B) gives(a B A b), b1 g1. chi=−1 in both. Exceptional isolated point/circle contributions retained.'),
 ('W:GRAPH:spine','qualified independent proof','For interior embedded connectedG in compact connected orientedX with NONEMPTY boundary, H1iso implies relative homologyzero; excised complementary(C,partialNC) has H2 obstruction if no external boundary and H1rank2h+p+q−2. Thus all complements annular collars. Cohomology pullback direction corrected and equivalence follows finite-free integer matrices.'),
 ('W:GRAPH:closed-scope','independent countercheck by root','Root reread raw132/026 FR/EN: bouquet meridian+longitude in closedT² gives H1/H¹iso over every nonzero coefficient ring but H2differs, so H1spine criterion needs boundary scope. Earlier Definition2.1 requires interior embedding; boundary annulus circle shows why. No error attributed to unavailable original scan terminology.'),
 ('W:GRAPH:oriented-classification','raw and gluing proof','Fixed labeled graph cyclic orders plus genus-labeled partition of boundary cycles classify oriented closed ambient embeddings meeting everycomponent. Matched neighborhood boundary maps extend on connected equal-genus complements; arbitrary data realized by gluing. External ambient boundaries need additional data.'),
 ('W:GRAPH:twisting','raw and independent cocycle calculation','Vertex flip f changesgamma byf(source)+f(target) and reversesrho. Theta example allthreebitschange foronevertex, unchangedfortwo. Corrected raw027 denominator ensures reversal invariance. Orientation obstruction is cycle sum ofgamma.'),
 ('W:GRAPH:orientation-cover','raw and explicit examples','Two local sheets and gamma determine free orientation-reversing involution; orientation-preserving equivariant maps required. Circle gamma0 gives coverfourboundarycycles/baseannulus2; gamma1 gives cover(a0 a1)(A0 A1)/baseMobius1. Isolated-component morphism signs retained.'),
 ('W:GRAPH:unoriented-gluing','raw and classification mechanism','Neighborhood plus complement partition/orientability/genus requires boundary-gluing classes modulo piecehomeomorphisms. Orientablepiece has compatible boundary signs, nonorientableone-sided-loop drag reversesindividualboundary. Twoannuli give torusorKlein dependingonegluing, showing extra data necessary.'),
 ('W:GRAPH:minimum','raw and Euler proof','Connectedgmin=1−(chi+maxboundarycycles)/2. Generalconnectedambient g=sum neighborhoodgenera+sumcomplementgenera+b1(bipartiteincidence). Equalityforcesminimumcomponentribbons, planarcomplementsandtree. Tubeformula g=sumg_i+m−c+1 proveseachcycleaddsonehandle.'),
 ('W:GRAPH:isotopy','full primary proof reading','Theorem14: orientedcongruence plusfinitefreehomotopytests impliespointwiseambientisotopy. Preprocessdiskedges/hangingtrees; crossedribbonboundaries stable; geodesiccorridors and orderedgrids align; fundamentalcycle fixesmapautomorphism; cutgraphremovededge windingdetectedbyintersectionhomology. Boundfourperedge checked.'),
 ('W:GRAPH:algorithms','primary proof reading and exact scope','Theorems1–2 O(k1+k2) forarrangementswithfixedcellularH; O(n^(3/2)logn) polygonalpuncturedplane. Fixedvertices28–29 use rootedforestsandfundamentalpaths. Decisionboundsnotintermediate-drawingbounds; orientabilityretained. Torusslope1,0vs1,1 showsambienthomeomorphismnotisotopy.')
]
ap('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o] for i,t,o in checks])
p=R/'records'/'READING_132.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    row[4]='sec:graph-embeddings'
    if row[1]=='132_scan026.tex':
        row[3]='Oriented ribbon graphs classify interior tubular embeddings. The H1/H¹ spine test is used with nonempty boundary; the closed torus gives a counterexample if empty boundary is allowed. Homotopy and pi1 criteria remain distinguished.'
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
p=R/'records'/'FLAGS_132.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    if row[6]=='high': row[6]='sure'
rows.append(['132','132_scan026.tex','18','X not sphere, connected, H1(i) isomorphism as an equivalent tubular-spine criterion',
             'Make nonempty boundary explicit, or specify an equivalent boundary convention',
             'Interior bouquet of meridian and longitude in closedT² hasH1iso butH2differs. This is a scope qualification, not an asserted OCR correction; original surface-with-boundary convention unavailable.','possible'])
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
p=R/'records'/'FIELD_READ_DOCUMENTS.tsv'
with p.open() as f: rows=list(csv.reader(f,delimiter='\t'))
for row in rows[1:]:
    if row[0]=='Ladegaillerie1974b':
        row[5]='Complete seven supplied pages across bothnotes reread atwriting. H1criterion is explicitly restricted to interior embedding and nonemptyboundary; closedtorusscope diagnostic independently checked byroot. Cocycle denominator and cohomology direction corrected.'
with p.open('w') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
with (R/'READING'/'132.md').open('a') as f:
    f.write('\n\n### Writing-stage verification: section 97\n\nAll seven raw leaves were reread French beside English. The destination is now sec:graph-embeddings. The homology criterion in026 requires a boundary qualification: an interior cut-graph bouquet in closedT² inducesH1/H¹isomorphisms but cannot be a homotopy equivalence. Root independently reread the paired raw leaf and confirmed this scope diagnostic. The chapter uses nonemptyboundary and proves the annular-complement criterion by relative homology; it does not assert an error in the original author’s uninspected boundary terminology. The earlier definition of embedding puts the graph in the interior, which is also retained. Oriented classification, twisted-band/cover descriptions, extra morphism signs, and boundary-gluing information are all developed. The complete incidencegraph genus formula proves both component-genus additivity and the tree-of-tubes characterization. Colin de Verdiere/de Mesmay was alreadyreadinfull and its stable-family and finite-cycle proofs were reread atwriting; the four-use bound, twoinputmodels and fixedvertexvariants are stated with their precise scope.\n')
with (R/'OPEN_DECISIONS.md').open('a') as f:
    f.write('\n\n### Graph-spine boundary convention, 4 December 2026\n\nThe supplied transcription132/026 Theorem7.1 gives a first-homology spine criterion for a surface with boundary. If empty boundary is included, a cellular bouquet inT² contradicts it. Section97 states the valid nonempty-boundary form and explains the closedtorus diagnostic, independently checked byroot frombothrawlanguages. The definition of embedding in132/030 already requires the graph to lie in the interior; this is cited and retained. The source qualification is recorded without assigning an error to an unavailable original page’s boundary terminology. All subsequent use follows the same explicit scope.\n')
print('Saved graph source, literature, check, flag and reading records.')
