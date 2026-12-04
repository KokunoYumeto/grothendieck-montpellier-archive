"""Merge authored follow-up records without regenerating or erasing earlier rows."""
from pathlib import Path
import csv

D = Path(__file__).resolve().parents[1]
R = D / 'records_parts'

def read(name):
    with (R/name).open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t')
        return list(rd.fieldnames),list(rd)

def write(name,fields,rows):
    with (R/name).open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
        wr.writeheader();wr.writerows(rows)

def merge(name,key,items):
    fields,rows=read(name)
    positions={row[key]:i for i,row in enumerate(rows)}
    for row in items:
        assert set(row)==set(fields),(name,set(row)^set(fields))
        if row[key] in positions: rows[positions[row[key]]]=row
        else: positions[row[key]]=len(rows);rows.append(row)
    write(name,fields,rows)
    return rows

H='hexagon:2611.00125v3; posted 2026-11-24; no refereeing; no local Lean rerun'
H80='source/field/hexagon/2611.00125v3/part18.tex'
H21='source/field/hexagon/2611.00125v3/part21.tex'
V='external_sources/IV_B/VOL_IV_B_COMBINATORIAL_papers/papers/relative_position/'
VI='in preparation; recovered final manuscript 2026-12-03; no verified public identifier'
items=[]
def add(id,statement,status,paper,identifier,theorem,section,key_step,label,units,check):
    items.append((dict(id=id,statement=statement,status=status,paper=paper,identifier=identifier,
                       theorem=theorem,section=section,key_step=key_step),label,units,check))

add('F:2611.00125v3:80-real-six-lines',
    'Six real projective lines have exactly three triple and six double points, no two-point cover and no simple five-line subarrangement; they refute the unboxed small-configuration classification but contain the excluded II′3,2 in its repaired form.',
    'proved counterexample to the unqualified assertion; repaired exclusion preserved',H80,H,'Part18, cote80 supplement, lines708–766; primary80/025','sec:pseudolines',
    'Use normal rows (0,1,0),(1,1,-1),(1,0,0),(2,-1,0),(3,-1,-3),(5,-1,1); the only zero triple determinants are134,125,236; check all covering pairs and all five-line deletions.',
    'subsec:v2pseudolines-six',['V2-A05'],'Actual proof and complete determinant/incidence check read; exact arithmetic in logs/v2_hua_finite.json. No claim to refute the repaired hypothesis.')
add('F:2611.00125v3:80-nine-curve-count',
    'For the extracted nine-curve rotation data, V=36,E=72,F=37 and the face inventory is10 triangles,21 quadrilaterals,6 pentagons; the older7/24/6 inventory has impossible odd side sum147.',
    'conditional finite rotation-data calculation; original drawing not independently authenticated',H80,H,'Part18 supplement, lines769–775; primary80/010','sec:pseudolines',
    'Count cycles of the supplied flag permutation; the amended side sum is30+84+30=144=2E and Euler gives1.',
    'subsec:v2pseudolines-nine',['V2-A02'],'Printed permutation argument read. Distinguish the certified finite rotation list from its unverified extraction from the archival image; no Lean rerun.')
add('F:2611.00125v3:80-bigon-free-dichotomy',
    'A cellular projective pseudoline arrangement with at least three vertices on every line is II4 or contains II5, II′3,2 or III6.',
    'proved with cellular projective realizability hypothesis',H80,H,'Part18 supplement, lines777–783','sec:pseudolines',
    'Euler–Melchior supplies a double point and a four-line frame; an added line through zero, one or two old vertices gives II5, II′3,2 or a diagonal; two diagonals give III6 and the remaining single-diagonal case has a bigon.',
    'par:v2pseudolines-dichotomy',['V2-A05'],'Read the Euler/frame case proof and reconstructed its alternatives; does not apply to a bare abstract line-cycle system.')
add('F:2611.00125v3:80-numbering',
    'A bigon-free projective arrangement can be numbered starting with II4 or III6 so that every subsequent prefix remains bigon-free, beginning at size4 or6 respectively.',
    'proved; no claim that the size5 prefix of an initial III6 is bigon-free',H80,H,'Part18 supplement, line783; primary80/029','sec:pseudolines',
    'Any additional line meets III6 at three or more vertices; in the four-line case postpone its possible single diagonal until another line supplies a third vertex.',
    'par:v2pseudolines-numbering',['V2-A05'],'Primary French/English and current supplement compared; prefix-start qualification explicitly repaired.')
add('V2-80-II32-LATTICE',
    'The genuine five-line two-pencil arrangement with pencil sizes3 and2 can have two closed chambers meeting at exactly its two pencil centers, so their intersection is not a single closed cell.',
    'proved elementary counterexample to the positive lattice assertion',H80,H,'Part18 supplement, lines785–791; primary80/030–031','sec:pseudolines',
    'Use forms y−z,y,y+z,x,x−z, with the joining line absent. Every line has at least three vertices. Compute both closed sign cones and their two projective extreme rays.',
    'subsec:v2pseudolines-lattice',['V2-A06'],'Independent full incidence and cone certificate logs/80_counterexamples.json; pencil sizes and source binogon convention retained. Classical/source overlap; no novelty claim.')
add('F:2611.00125v3:80-replacement-lattice',
    'For actual projective pseudoline cellulations, the source reports that all closed-cell intersections are empty or single closed cells exactly when no two points cover the lines.',
    'source-reported completed criterion; full covector proof not printed in the article',H80,H,'Part18 supplement, line791; reported lattice_iff and lattice_iff_not_twoPencil','sec:pseudolines',
    'The report passes through a finite rank-three sign model and a representation transfer; the explicit two-pencil necessity example is independently checked.',
    'par:v2pseudolines-replacement',['V2-A06'],'Read the complete report and its scope. Neither unprinted covector proof nor linked Lean verification was rerun; Folkman–Lawrence transfer remains a named external dependency.')
add('F:2611.00125v3:80-skeleton-full-faithfulness',
    'The source reports completed sign reconstruction and full faithfulness of the decomposed skeleton for nonbigonal cellular projective pseudoline maps, with finite cyclic data interpreted in the cellular category.',
    'source-reported completed sign proof with topological-representation dependency',H80,H,'Part18 supplement, lines793–800; earlier partial proof and later completed report','sec:pseudolines',
    'Rank-two cuts determine local reorientations; fourth-line parity and exceptional-triangle cases including III6 make them compatible globally. Transfer to actual arrangements uses Folkman–Lawrence.',
    'thm:v2pseudolines-assertion',['V2-A09'],'Read both partial and completed scope reports; internal reorientation_of_sameSeparation records global compatibility, not uniqueness of literal homeomorphisms. No Lean rerun or full original representation-proof reading.')
add('V2-80-FANO-ABSTRACT',
    'The seven-line Fano incidence system satisfies the literal abstract one-dimensional exclusions and is not III6 or IV7; it cannot be a cellular projective pseudoline arrangement.',
    'proved finite counterexample to the unrestricted abstract formulation; classical scope explanation', 'deliverables/READING/80.md','independently checked finite incidence example; no novelty claim','Primary80/021,025,029,041; seven Fano lines and seven triple points','sec:pseudolines',
    'Check21 line pairs,21 two-point covers and21 five-line subsets; realizability would give V=7,E=21,F=15, contradicting3F≤2E.',
    'subsec:v2pseudolines-small',['V2-A05'],'Actual abstract definition has no extra cyclic-order compatibility excluding the example. Complete finite certificate logs/80_counterexamples.json; classical nonorientable-matroid explanation preserved.')

add('F:2611.00125v3:81-binary-cut-order',
    'A finite family of distinct binary decompositions with nonempty hemispheres and a disjoint cross-pair for each distinct pair induces the strict hemisphere order and its order-reversing involution.',
    'proved under the explicit nonemptiness and distinct-cut assumptions',H21,H,'Part21 lines1399–1405; primary81/035,038–039','sec:cuttings',
    'The disjoint cross-pair is unique; x<y means H_x∩H_{σy}=∅ for distinct cuts; inclusion proves transitivity and complement reverses order.',
    'subsec:v2cuttings-order',['V2-K05','V2-K06'],'Full printed proof and primary closed-hemisphere degeneracies checked. Closedness is not needed for this set-theoretic implication.')
add('F:2611.00125v3:81-antitone-independent',
    'The comparability/complementation condition alone does not force the involution to reverse the strict order.',
    'proved finite counterexample',H21,H,'Part21 lines1407–1409','sec:cuttings',
    'On four symbols put only x<y and σx<σy, with σ swapping each complementary pair; direct comparison verifies the axiom but not antitonicity.',
    'subsec:v2cuttings-order',['V2-K06'],'Four-element order checked explicitly; the separate antitone hypothesis remains visible.')
add('F:2611.00125v3:81-tripod-principal-chains',
    'Principal upper and lower sets need not be chains under the proposed involutive order axioms.',
    'proved tripod counterexample',H21,H,'Part21 lines1417–1425; primary81/040','sec:cuttings',
    'The six-element order has c_i<c_j′ exactly for i≠j; the upper set of c_i contains two incomparable elements.',
    'subsec:v2cuttings-order',['V2-K06'],'All finite comparisons and the equivalent hemisphere model are worked in the section.')
add('F:2611.00125v3:81-interval-chain',
    'Every bounded interval[x,z] is a chain under the manuscript comparability condition.',
    'proved; does not require antitonicity of the involution',H21,H,'Part21 lines1460–1466; primary81/040','sec:cuttings',
    'Apply the comparability condition to two points between common endpoints; each complementary alternative contradicts one of the endpoint inequalities.',
    'prop:v2cuttings-interval',['V2-K06'],'Actual proof read and every excluded alternative checked; distinguished from the false unbounded principal-chain assertion.')
add('F:2611.00125v3:81-core-noninjectivity',
    'Even with separated endpoints and empty residue, two laminar cyclic segment families may have the same residual cores.',
    'proved six-point counterexample',H21,H,'Part21 lines1483–1493; primary81/048','sec:noncrossing',
    'In cyclic order a1,b,a2,a2′,b′,a1′ use families {A1,A2,A1∪B} and {A1,A2,A2∪B}; all three residual cores agree.',
    'subsec:v2noncrossing-cores',['V2-N02'],'Both families and every core subtraction checked; the section also supplies a separate four-point variant. No novelty claim.')

add('F:2611.00125v3:154-cyclic-recognition',
    'The archival antipodal polygon map on ordinary positions is proposed to be injective; the later manuscript proves recognition for the explicitly calibrated literal signed-word convention.',
    'historical conjecture in Hua; later calibrated encoding proved with packet qualification',H21,H,'Part21 lines1516–1521; primary154/019; compare later word-injective/word-image','sec:deployment',
    'Separate positional half-turn from label negation HR at contacts; q_W plus χ_M determines the extension only after the actual endpoint convention is fixed.',
    'par:v2deployment-cyclic-recognition',['V2-D03','V2-D26'],'Historical conjecture paragraph revised after full later polygons proof reading; no blanket identification of incompatible conventions.')
add('F:2611.00125v3:154-dihedral-monodromy',
    'The source proposes full dihedral transport on2n local flags for the completed crossing construction, with the specified half-turn and reflection conventions.',
    'formal monodromy proposal; finite group arithmetic checked, global realizability not established',H21,H,'Part21 lines1523–1528; primary154 transport revisions','sec:deployment',
    'Compute the cyclic/reflection action and characters; odd n needs a lateral reflection, and cut-only loops yield an index-two restriction.',
    'subsec:v2deployment-dihedral',['V2-D07','V2-D10'],'Finite relations verified; local arithmetic is not a proof of every claimed global loop or endpoint gluing.')
add('F:2611.00125v3:154-generization-cube',
    'Independent local resolutions of ν distinct contacts form the face poset of a ν-cube, with3^ν faces,2^ν vertices andν2^(ν−1) edges.',
    'proved local topological construction and finite combinatorics',H21,H,'Part21 lines1530–1535; primary154 contact-cube pages','sec:deployment',
    'Use disjoint small vertex disks and one sign choice at each; zero keeps a contact and each nonzero sign resolves it. Specialization reverses face containment.',
    'subsec:v2deployment-cube',['V2-D19'],'Hypothesis of independent topological contact resolutions retained; three contacts give8,12,6,1 cube cells but only six planar sectors.')
add('F:2611.00125v3:154-sweep-words',
    'The thirteen displayed swaps give GAEDCFB with13 inversions; the later eight-swap prefix gives DAEBGFC, while a doubtful ninth swap recrosses CF and loses reducedness.',
    'proved finite permutation calculation; doubtful drawn continuation remains qualified',H21,H,'Part21 lines1558–1563; archive142/144/145 = scans143/145/146','sec:deployment',
    'Multiply adjacent transpositions and count inversion changes; the disputed continuation has nine moves but seven final inversions.',
    'subsec:v2deployment-sweeps',['V2-D17'],'Exact word checks in logs/v2_hua_finite.json; no claim to authenticate every crossed label in the original image.')
add('F:2611.00125v3:154-zonogon',
    'The sum of ν nonparallel nonzero planar segments has2ν extreme vertices and is centrally symmetric.',
    'proved elementary planar convexity fact',H21,H,'Part21 lines1565–1570; primary154 planar cube shadow','sec:deployment',
    'The ν dual lines divide the functional circle into2ν sectors; a unique sign choice maximizes each sector. For vectors(1,0),(0,1),(1,1), six vertices remain and two cube vertices map to0.',
    'par:v2deployment-zonogon',['V2-D19'],'Direct exposed-functional proof and all eight image points checked; sketch not used as a certificate of a global gluing.')

# The appended polygon propositions are separate results, not a renaming of D--F.
pol=V+'VOL_IV_B_COMBINATORIAL_papers_relpos_polygons.tex'
examples=V+'VOL_IV_B_COMBINATORIAL_papers_relpos_examples.tex'
for short,statement,theorem,label,unit,key in [
 ('disk-arcs','A tame proper-arc disk system with pairwise at most one transverse crossing and disjointness an equivalence is a projective cut-open system; for one class exactly two consecutive endpoint packets are additionally required.','Lemma lem-relpos-disk-arcs, lines61–143','prop:v2deployment-disk-arcs','V2-D26','A transversal orders each class, the middle-strip obstruction makes its packets consecutive, boundary collapse and opposite-packet identification give RP².'),
 ('word-injective','The literal deployed signed word determines the ordinary position in the fixed labelled non-pencil arrangement, modulo reorientation of the added line.','Proposition prop-relpos-word-injective, lines145–173','prop:v2deployment-word-injective','V2-D26','Endpoint alternation recovers all q(i,j); together with old χ this is the whole extension, and equivariant cell comparison fixes the old deletion.'),
 ('word-packets','The literal label-negation involution is HR=RH, with H the positional half-turn and R reversal inside every contact packet; it equals H precisely at stable positions.','Proposition prop-relpos-word-packets, lines190–254','subsec:v2deployment-word-packets','V2-D27','Straighten only the local pencil; determinant expansion proves the transversal-independent signed packet order −ηχ(i,j,k)q(i,k).'),
 ('word-image','A cyclic signed word is realized exactly when its combined χ satisfies unsigned basis exchange and three-term sign relations, has no zero q-row, and equals the calibrated Exp_M(q) up to cyclic shift.','Proposition prop-relpos-word-image, lines260–308','thm:v2deployment-word-image','V2-D28','Necessity uses Jordan alternation and local packets; sufficiency applies rank-three representation, aligns the old deletion equivariantly, and checks the literal packet expansion.'),
 ('word-obstruction','For six straight alternating old lines, an explicit antipodal word satisfies the2n weight rule, packet rule and exactly three all-line empty-triangle tests, but fails a five-label Grassmann–Plücker relation.','Proposition prop-relpos-word-obstruction, lines324–384','subsec:v2deployment-word-obstruction','V2-D29','Use W=(1,2,−3,−4,−6,−5,−1,−2,3,4,6,5); three candidates pass all four tests, but λ5,a1,b3,c6,e=d gives three negative products.'),
 ('weighted-recovery','The full calibrated polygon image determines ordinary specialization arrows, their weights m_v−1, cyclic flags, corridor weights n−m_v+1, and the surface map once endpoint transport is supplied.','Proposition prop-relpos-weighted-recovery, lines397–500','prop:v2deployment-weighted-recovery','V2-D30','Zero one cocircuit pair and test extension consistency; local resolution gives the empty fan; rank-two strip criterion gives corridors; signed rotation data reconstruct cells but do not replace the four-cycle link theorem.'),
 ('straight-parameter','For the displayed fixed six-line realization there are229 ordinary straight positions; blowing up six old-line points gives #7RP² with cellulations(73,147,69) and(234,468,229), the latter four-valent with faces indexed by positions.','Proposition prop-relpos-straight-parameter and certificate, lines503–698','prop:v2deployment-straight-parameter','V2-D31','Exact dual intersections are42 double,1 triple,6 quintuple; replace six ten-square disk stars by explicit Möbius bands and take the cellular dual. Single-contact pseudoline resolutions need not remain straight.')
]:
    add('E:VOL_IV_B_COMBINATORIAL:'+short,statement,'proved in supplied later manuscript; operative proof reconstructed',pol,VI,theorem,'sec:deployment',key,label,[unit],
        'All704 polygon lines personally read, with full examples and exact finite certificates in logs/v2_polygon_examples.json; classical representation theorem imported with bounded primary reading by root.')
add('E:VOL_IV_B_COMBINATORIAL:contact-support-order',
    'Contact-set inclusion alone does not determine specialization: explicit seven-line q,r,u have supports{12,45},{12,37,45},{12,36,45}, but only q→u preserves every surviving sign.',
    'proved explicit counterexample',examples,VI,'Example ex-relpos-support, lines96–124; row-model lemma enumeration lines1–24','sec:deployment',
    'All three pass full basis/three-term/no-zero-row tests; r flips nonzero36 while13 fixes global orientation, whereas u only zeros36.',
    'subsec:v2deployment-word-recovery',['V2-D30'],'Read all124 example lines and row-model proof. Exact independent finite checks:54/53/53 bases,280 sign relations each,5464/5262/5262 basis exchanges.')

result_rows=[x[0] for x in items]
merge('v2_RESULTS_CITED.tsv','id',result_rows)
merge('v2_RESULT_PLACEMENTS.tsv','id',[
    dict(id=row['id'],section=row['section'],label=label,status=row['status'],
         source_locator=row['theorem']) for row,label,units,check in items])

# Keep earlier checks (including independently reasoned original examples) intact.
fields,events=read('v2_CHECK_EVENTS.tsv')
for row,label,units,check in items:
    event=dict(statement_id=row['id'],date='2026-12-04',
               who='GPT-6 Astra Pro /root/read_v2; shared source readers explicitly identified',
               type='follow-up exact statement/proof/scope registration',
               outcome=check+' Placement: '+label+'.')
    if event not in events: events.append(event)
write('v2_CHECK_EVENTS.tsv',fields,events)

# Enrich existing units without touching independent IDEA/READING repairs.
fields,outline=read('v2_OUTLINE.tsv')
byunit={r['unit']:r for r in outline}
for row,label,units,check in items:
    for unit in units:
        if unit not in byunit: continue
        old=byunit[unit]['result_ids']
        ids=[] if old in ('none','') else old.split(';')
        if row['id'] not in ids: ids.append(row['id'])
        byunit[unit]['result_ids']=';'.join(ids)
write('v2_OUTLINE.tsv',fields,outline)

print('Merged',len(items),'authored result/placement rows; preserved earlier events and unrelated records.')
