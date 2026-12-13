#!/usr/bin/env python3
"""Paired cote11 clause census. Documentary only: no master admissions."""
from pathlib import Path
import csv, hashlib, json
from datetime import datetime, timezone

T=Path(__file__).resolve().parents[1]; B=T.parent; O=T/'records/research'
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
inv={r['row_id']:r for r in read(T/'INVENTORY.tsv')}
prior=read(T/'records/CH01_COTE11_SCOPE_CENSUS.tsv')
scope=[r for r in prior if r['scope_family']=='General tautological diagonals']
base={r['row_id'] for r in read(O/'CH03_INDEX_SCOPE_CENSUS.tsv')}
missing=[r for r in scope if r['row_id'] not in base]
assert len(scope)==20 and len(missing)==17

# Each item records a distinct live formula, scope issue, or explicit cancellation.
# Supplied paired transcriptions were read, not the original handwriting scan.
data=[
(51,'3–14','One-factor ring','The normalized top class generates a two-dimensional graded span with 1 and satisfies y²=0.',
 'Use positive geometric dimension and convert the manuscript top degree n to the book’s cohomological degree2dimX. The zero-dimensional point is a separate case.',
 'IDX-02711;IDX-02712;IDX-03058;IDX-03059','low-powers'),
(51,'16–27','Two-factor products','y1²=y2²=0; y1y2=y1δ=y2δ; δ²=χy1y2.',
 'Cohomological Euler characteristic and consistently normalized diagonal; an arbitrary rational Chow mark needs separate normalization identities.',
 'IDX-02712;IDX-03058','low-powers'),
(51,'18–21','Diagonal ambient-space slip','The two-factor diagonal is written δ∈H^n(X).',
 'The coherent ambient group is H^n(X×X) in the sheet’s top-degree convention. This is a source-typing correction, not a new inspection of its ink.',
 'IDX-00005;IDX-02711','source-correction'),
(51,'29–32','Two-factor third-index slip','The degree2n entry of the two-factor list is written y1y2y3.',
 'Only y1y2 belongs to the displayed two-factor setup. Retain the original reading in the historical layer.',
 'IDX-00006;IDX-02711','source-correction'),
(51,'29–32','Two-factor span versus basis','The source calls 1; y1,y2,δ; y1y2 a basis after correction of the third index.',
 'Universal linear independence is false: on P1, δ=y1+y2. Product identities alone do not describe the realization kernel.',
 'IDX-02218;IDX-02711;IDX-03059','span-vs-basis'),
(51,'34–46','Three-factor products','All displayed square, pair-diagonal, small-diagonal, point-transfer and Euler products are asserted.',
 'Keep every formula: any two distinct pair diagonals give δ123; δ123 yi=y1y2y3; δ123²=0; δijδ123=χy1y2y3. Source nonzero dimension is implicit, not a proof of arbitrary Chow validity.',
 'IDX-02712;IDX-03058','low-powers'),
(51,'48–53','Three-factor span versus basis','The displayed lists have sizes1,6,7,1 in normalized degrees0,1,2,3.',
 'They are spanning lists, not universal dimensions; additional linear relations depend on the cohomology algebra.',
 'IDX-02218;IDX-02711;IDX-03059','span-vs-basis'),
(53,'3–11','Generators on an arbitrary power','There are k marked top classes and one partial diagonal on each subset of size r+1, in degree rn; counts are binomial(k,r+1).',
 'The notation δr on this sheet means r+1 participating factors; δk on scan57 instead means the k-factor diagonal. Count subsets, not independent generators.',
 'IDX-02218;IDX-02713;IDX-03060','pointed-partitions'),
(53,'13–15','Unfilled relation heading','The live relations heading has no ensuing relations on this sheet.',
 'The matrix-kernel and all-power theorems are later mathematical completions, not text recovered from this blank heading.',
 'IDX-02218;IDX-02713;IDX-03060','matrix-presentation'),
(55,'2–12','Pointed partitions with an empty block','The partition explicitly includes the empty set and has one selected block J, possibly empty.',
 'The empty block carries no coordinate. Modern partitions of {0,…,k} encode the mark without counting the empty block as a free X-coordinate.',
 'IDX-02714;IDX-03061;IDX-03212','pointed-partitions'),
(55,'17–20','Equality loci and dimension','Z_(R,J) imposes equal coordinates in each block and x_i=a on J.',
 'For equidimensional X of dimension d and a rational point a, it is X^m with m=|R|−1−1_(J≠empty); for J empty its dimension is (|R|−1)d. This exact correction belongs to SA05-C4001.',
 'IDX-02714;IDX-03061;IDX-03212','empty-block-dimension'),
(55,'13–15','Intersecting marked sets','If J∩J′ is nonempty, the displayed product is zero.',
 'This is a class-product assertion using the positive-dimensional top-class square zero; it is not the literal assertion that same-point geometric loci have empty set intersection.',
 'IDX-02715;IDX-03062;IDX-03063','graph-rule'),
(55,'21–25','Set-theoretic joined intersection','The intersection of equality loci is described by the generated equivalence relation, with propagated marks.',
 'The margin explicitly says set-theoretic. Different chosen points a,a′ impose compatibility when their marked blocks join; fundamental-class multiplication additionally needs transversality or excess.',
 'IDX-02715;IDX-03062','joined-locus'),
(55,'26–32','Coincident generated marked components','When the two nonempty marked components become the same joined component, the displayed class product is zero.',
 'Retain the distinction between coincident constraints and class-product vanishing. In the graph formulation this is a marked cycle.',
 'IDX-02715;IDX-03062;IDX-03063','graph-rule'),
(55,'26–32','Factorization over distinct joined components','When the generated marked components are distinct or both empty, the product factors into marked point factors and unmarked joined-block products.',
 'This is the general componentwise rule, stronger than the later connected/coarse-join special case. Formal and geometric hypotheses must remain explicit.',
 'IDX-02715;IDX-03062;IDX-03063','graph-rule'),
(55,'33–36','Reduction to an unmarked connected join','After removing marked components the remaining connected case has underlying intersection equal to the full diagonal.',
 'The statement is set-theoretic; multiplicity is not supplied by that observation alone.',
 'IDX-02715;IDX-03062','joined-locus'),
(57,'2–6','Block-count convention in codimensions','The sheet uses dimZ_R=sn and codim=(k−s)n, with s′ similarly and join having one block.',
 'These formulas require s,s′ to count nonempty free blocks. Counting the explicitly adjoined empty block would be off by one; preserve the corrected convention.',
 'IDX-02714;IDX-03061;IDX-03212','empty-block-dimension'),
(57,'7–8','Connected-join inequality','s+s′≤k+1 is the boxed inequality in the positive-dimensional connected unmarked case.',
 'It is equivalently nonnegative excess k+1−s−s′. It does not by itself determine the product coefficient.',
 'IDX-02219;IDX-02715;IDX-03063','graph-rule'),
(57,'10–11','Transverse equality case','For s+s′=k+1 the source proposes the small diagonal and marks verify/OK.',
 'The tree or transverse case has multiplicity1. Its source annotation is distinct from the questioned Euler case.',
 'IDX-02219;IDX-02715;IDX-03062;IDX-03063','graph-rule'),
(57,'12–16','One-excess Euler case','For s+s′=k the source displays χ times the point class, with question mark and verify annotation.',
 'The excess-one Euler restoration needs a mathematical proof. This census does not settle whether the historical query applies to χ alone or the whole expression.',
 'IDX-02219;IDX-02715;IDX-03063;IDX-05404','graph-rule'),
(57,'12–16','Higher-excess vanishing','For s+s′<k the product is asserted zero for degree reasons.',
 'After restricting to the connected diagonal, positive dimension makes the relevant product of at least two Euler classes vanish in ordinary cohomology; arbitrary Chow marks are not inferred.',
 'IDX-02219;IDX-02715;IDX-03063','graph-rule'),
(57,'18–37','Linear/excess diagrams','The sheet draws subspace/intersection diagrams with dimensions p,q,r and remaining dimensions.',
 'These are explanatory proof sketches, not an additional fully stated theorem with complete bundle hypotheses. Their rigorous geometric use belongs to the excess-bundle proof.',
 'IDX-02219;IDX-02715;IDX-03063','proof-sketch'),
(57,'39','External products','The generated classes are asserted stable under external products.',
 'Disjoint index sets and the product point/diagonal structures must be stated. This is not the separate all-power Chow-injectivity product theorem for two varieties.',
 'IDX-02220;IDX-02716;IDX-03064','coordinate-operations'),
(57,'41–42','Coordinate pullbacks','The generated classes are asserted stable under pullbacks by simplicial coordinate projections.',
 'The chosen indexing variance and collisions must be defined. No cancelled extraordinary functor is restored.',
 'IDX-02220;IDX-02716;IDX-03064','coordinate-operations'),
(57,'44–50','Pushforward deleting a marked coordinate','Deleting i∈J is declared clear.',
 'Integration of the normalized point is1, so the remaining marked partition is obtained by deleting that coordinate.',
 'IDX-02220;IDX-02716;IDX-03064','coordinate-operations'),
(57,'52–53','Pushforward deleting an unmarked coordinate','The source reduces to a diagonal class and writes the output with δ_I again.',
 'The target diagonal is indexed by I−{i}; retain the transcription’s possible bar/index ambiguity. A singleton unmarked block instead integrates1 to0 in positive dimension. These typing and endpoint clauses must be explicit.',
 'IDX-02220;IDX-02716;IDX-03064','coordinate-operations'),
(57,'54','Cancelled extraordinary contravariant stability','A paragraph proposing extraordinary contravariant stability is struck out.',
 'Document the cancellation. No unrestricted extraordinary-pullback theorem is admitted by coordinate closure.',
 'IDX-02220;IDX-02716;IDX-03064','cancelled-claim'),
(57,'56','Composition stability','The source writes stable under composition.',
 'The result uses the correspondence composition fixed in Chapter1 together with pullback, product and pushforward closure for these actual generators.',
 'IDX-02220;IDX-02716;IDX-03064','coordinate-operations'),
(57,'58–60','Generation by points and diagonals','The boxed statement says generation under exterior products by η and the δ_I; an earlier symbol is deleted/uncertain.',
 'Permutations and placement of factors are part of the specified construction. Do not recover a separate generator from the deleted symbol.',
 'IDX-02220;IDX-02716;IDX-03060;IDX-03064','pointed-partitions'),
(57,'61–62','Unfinished final expression','The sheet ends with an isolated product of two diagonal symbols with an uncertain subscript.',
 'No complete additional identity or missing continuation can be reconstructed from this fragment.',
 'IDX-02716','documentary-fragment'),
]
clauses=[]
for n,(scan,lines,title,statement,limit,rids,family) in enumerate(data,1):
    rowids=rids.split(';')
    clauses.append(dict(clause_id=f'CH03-LEAF-{n:03d}',scan=f'11/{scan:03d}',
      french_file=f'source/his_french/11/11_scan{scan:03d}.tex',english_file=f'source/his_english/11/11_scan{scan:03d}.tex',
      paired_lines=lines,title=title,source_clause=statement,scope_and_correction=limit,
      inventory_rows=';'.join(rowids),eids=';'.join(inv[r]['source_id'] for r in rowids),family=family,
      relation_to_index='Exact source clauses and indexed reconstructions are linked; editorial extensions are stated explicitly in the scope column.',
      proposed_home='Chapter3; documentary cancellation/fragment retained as such',
      current_disposition='source clause read in both supplied languages; mathematical chapter admission remains separate'))
with (O/'CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(clauses[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(clauses)
extra=[]
for r in missing:
    targets=[x['clause_id'] for x in clauses if r['row_id'] in x['inventory_rows'].split(';')]
    assert targets,r['row_id']
    extra.append(dict(row_id=r['row_id'],source_id=r['eid'],exact_statement=r['source_statement'],
       exact_index_locator=r['exact_index_locator'],inherited_source_locator=r['historical_locator'],
       paired_clauses=';'.join(targets),proposed_home='Chapter3: point/diagonal products and coordinate operations',
       current_disposition='new census inclusion of an existing pending master obligation; no status promotion',
       identity_limit='The full exact index statement is available; historical source JSON path availability is not asserted by this join.'))
with (O/'CH03_OMITTED_MANUSCRIPT_INDEX_ROWS.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(extra[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(extra)
paths=[B/f'source/{lang}/11/11_scan{scan:03d}.tex' for scan in [51,53,55,57] for lang in ['his_french','his_english']]
paths += [B/'source/notes/K11-04__K11-04_notes.md', B/'source/notes/K11-04__K11-04_mathnotes.md']
receipt={'at_utc':datetime.now(timezone.utc).isoformat(),'paired_leaf_positions':4,'language_files_read':8,
 'clause_rows':len(clauses),'indexed_scope_rows':len(scope),'additional_index_rows_not_in_preliminary105':len(extra),
 'source_reading':'All eight supplied French/English files and both K11-04 note files read in full. No new inspection of manuscript facsimile or handwriting is claimed.',
 'even_scan_boundary':'Scans052/054/056 are reused English GIT typescript backs according to the supplied notes; they are not missing French tautological leaves. Their separate GIT obligations retain the appendix home. Archive margins50/52/54/56 are not extra scan positions.',
 'exposure':'This is exposed source census and comparison, not a statement-first independent mathematical derivation.',
 'source_sha256':{str(p.relative_to(B)):H(p) for p in paths},
 'output_sha256':{p.name:H(p) for p in [O/'CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv',O/'CH03_OMITTED_MANUSCRIPT_INDEX_ROWS.tsv']}}
(O/'CH03_MANUSCRIPT_CENSUS_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['at_utc','clause_rows','indexed_scope_rows','additional_index_rows_not_in_preliminary105']},indent=2))
