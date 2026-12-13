"""Record Chapter 2's actual statements, human inputs and separate AI checks.

This program records completed readings and proof work. It does not change any
inventory status and does not stand in for the independent admission gates.
"""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re

ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT.parent/'work_analysis/triangulated_surfaces'
AUDIT=ROOT.parent/'work_analysis/triangulated_admission'
CHAPTER=ROOT/'chapters/02_triangulated.tex'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
CONTRIBUTOR='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV contributing worker belyi_arithmetic'
NOW=datetime.now(timezone.utc).isoformat(timespec='seconds')

def read_table(path):
    with path.open(newline='') as stream:return list(csv.DictReader(stream,delimiter='\t'))
def write_table(name,columns,rows,keep=None):
    path=ROOT/name
    old=[r for r in read_table(path) if keep(r)] if keep and path.exists() else []
    with path.open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=columns,delimiter='\t')
        w.writeheader();w.writerows(old+rows)

text=CHAPTER.read_text()
text=re.sub(r'^\\resultid\{.*\}\n','',text,flags=re.M)
text=re.sub(r'\\label\{[^}]+:proof\}','',text)
rx=re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|definition|example|question|remark)\}(?:\[([^]]*)\])?\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
statements=[{'kind':m[1],'name':m[2] or '', 'label':m[3], 'statement':re.sub(r'\s+',' ',m[4]).strip()} for m in rx.finditer(text)]
assert len(statements)==26
(ROOT/'records/TRI_PRINTED_STATEMENTS.json').write_text(json.dumps(statements,ensure_ascii=False,indent=2)+'\n')

G=('Alexander Grothendieck','Notes on polyhedra and modular constructions, cote 79')
H=('Tim Hsu; Klaus Wohlfahrt','Identifying congruence subgroups of the modular group; level theorem attributed to Wohlfahrt by Hsu')
B=('Angelica Babei; Andrew Fiori; Cameron Franc',r'Families of \(\phi\)-congruence subgroups of the modular group')
S=('David Singerman; James Strudwick',r'The Farey maps modulo \(n\)')
T=('Margaret Rosemary Stanier','Regular coverings and parallel products of Farey maps')
D=('Basudeb Datta; Subhojoy Gupta','Degree-regular triangulations of surfaces')
V=('Andrew Vince','Combinatorial Maps')
K=('Jürgen Bokowski; Kevin H.',r'Polyhedral Embeddings of Triangular Regular Maps of Genus \(g\), \(2\leq g\leq14\), and Neighborly Spatial Polyhedra')
# Each entry gives the actually inspected human statement/question and its use.
metadata={
 'def:tri-family':([(G,'scans 130--144')],'idea','The displayed affine data realize the manuscript family axioms.'),
 'def:tri-modular':([(H,'Definitions 2.1--2.2, p. 1352'),(B,'sections 3.1--3.2.2')],'uses','The exact determinant-one quotient and intrinsic multiplication subgroup are retained.'),
 'lem:tri-flag-bound':([(V,'section 3, Theorems 3.1--3.3, pp. 7--8'),(('Alexander Grothendieck','Notes on cellular maps and filtered manifolds, cote 76'),'scans 38--41')],'uses','The chamber adjacency propagation is applied through the chapter-one residue map to triangular flags.'),
 'thm:tri-surfaces':([(G,'scans 130--144 and 150--151'),(S,'Lemma 4 and Theorem 5, pp. 44--45')],'completes','The principal-base identity on primitive sign columns is proved; the affine covers, two triangulations and full symmetry groups are derived explicitly.'),
 'thm:tri-arithmetic':([(G,'scans 248--249, equation (89)'),(H,'Theorem 2.3, p. 1352')],'completes','The pinned subgroups and their products are computed in the actual family; the congruence assertion uses the stated level theorem.'),
 'thm:tri-covers':([(T,'Definition 3.1 and following kernel-intersection paragraph, p. 7'),(G,'scans 24--27')],'uses','Coordinate reduction gives the local covering maps and full deck groups for these kernels.'),
 'thm:tri-kernel':([(B,'sections 3.1--3.2.2'),(T,'Definition 3.1 and following paragraph, p. 7')],'uses','The abelianization isomorphism identifies the exact multiplication subgroup, and the two quotient maps identify the intersection kernel.'),
 'lem:tri-level12':([(G,'scans 24--27'),(S,'primitive sign-column construction, pp. 41--45')],'uses','The Chinese remainder, elementary-matrix and sign-quotient calculations give the displayed group and character.'),
 'lem:tri-affine':([(B,'sections 3.1--3.2.2'),(T,'Definition 3.1 and following paragraph, p. 7')],'uses','The actual integral affine representation identifies the commutator abelianization and its reduced image.'),
 'lem:tri-star':([(S,'Lemma 4 and Theorem 5 with proofs, pp. 44--45'),(G,'scans 130--131 and 137--140')],'uses','Removing the specified center from the published closed star gives the principal open star; the proof calculates the affine neighbors and all triangles.'),
 'cor:tri-displacement':([(G,'scans 184--189, equations (17) and (25)--(32)')],'completes','An explicit three-edge modular word and the neighbor calculation give the exact family displacement.'),
 'cor:tri-centralizers':([(G,'scans 150--151 and 160--164')],'completes','The fixed-point calculation determines both permutation centralizers for the affine covers.'),
 'prop:tri-actions':([(G,'scans 130--144 and 150--151')],'completes','Both actual actions and each family axiom are checked, including the precise link-step homomorphism.'),
 'ex:tri-specializations':([(G,'scans 130--144'),(S,'Theorem 5, pp. 44--45')],'uses','The coefficient-ring isomorphism intertwines the older modulus-five generators, edges and faces with the present family.'),
 'prop:tri-products':([(G,'scans 248--249, equation (89)')],'completes','The exact intended product and the changed-middle-set control have their separate computed images.'),
 'ex:tri-coprimality':([(G,'scans 130--144')],'idea','The reduced affine images at the excluded moduli explicitly test the family domain.'),
 'lem:tri-pinned-general':([(G,'scan 270, equations (163)--(165)')],'uses','The manuscript intersection argument is proved with the stated subgroup maps.'),
 'prop:tri-congruence-test':([(H,'Theorems 2.3--2.4 and proof, pp. 1352--1353')],'uses','The finite Cayley-edge criterion proves factorization; the geometric-level step is the exact cited theorem.'),
 'thm:tri-torus':([(D,'Lemma 3.3 and full proof, pp. 5--6'),(H,'Theorem 2.3, p. 1352'),(G,'scan 270, equations (163)--(165)')],'uses','The explicit linear map identifies the equilateral lattice model; flag propagation and the affine quotient prove the full group and pinned clauses.'),
 'ex:tri-torus-three':([(D,'Lemma 3.3, pp. 5--6'),(G,'scans 130--131, polygonal-link condition')],'uses','The finite torus retains its original faces; all graph triangles and the three equal open stars are separately counted by exact formulas.'),
 'thm:tri-envelope':([(G,'scan 83, equations (23)--(24)')],'completes','Euclidean descent and primitive lifts construct the two inverse homomorphisms at the integer and residue-ring scopes.'),
 'def:tri-twist':([(G,'scan 184, equation (17), and scans 185--186, equation (25)')],'idea','The exact inverse endpoint actions and the general graph definition are retained, with the surface domain stated separately.'),
 'thm:tri-displaced-star':([(G,'scans 187--189, equations (26)--(32); original archive scan 275 and the continuation at the top of scan 276, visually inspected in physical PDF pages 276--277')],'completes','The coset-to-vertex isomorphism identifies the graph conventions; the proof gives the exact equivalences and octahedral exception.'),
 'prop:tri-genus14':([(G,'scans 187--189, distance and triangle question'),(K,'Table 1 and sections 5.15--5.19')],'completes','The matrices fix the actual marked surface. The catalogue comparison is at the displayed counts; the full finite coset certificate proves its displacement.'),
 'rem:tri-conventions':([(S,'pp. 41 and 43; Lemma 4 and Theorem 5, pp. 44--45'),(B,'section 3.2.2, projective convention and level-six count')],'uses','The determinant sequence, conjugation and global-sign kernel prove each exact source correction.'),
 'ex:tri-unit-quotients':([(G,'scans 142--143, complete displayed unit quotient table')],'completes','The unit/sign quotient map and Chinese remainder maps prove the complete corrected table, threshold and cyclic cases already recorded in the earlier AI reading.')
}
assert set(metadata)=={s['label'] for s in statements}
ai={
 'cor:tri-centralizers':'Michel Hua, Hexagon 2611.00125v3, Theorem 59.1(2)--(4), p. 297, gives the principal-base centralizer.',
 'prop:tri-actions':'Michel Hua, Hexagon 2611.00125v3, Theorems 59.6--59.7, pp. 304--306, proves the polygon-power and vertex-independence assertions at their exact scope.',
 'thm:tri-displaced-star':'Michel Hua, Hexagon 2611.00125v3, Theorems 59.2(1), 59.3--59.5, pp. 301--304, proves the distance exclusions, twin argument and octahedral exception.'
}
provenance=[]
source_rows=[]
for statement in statements:
    label=statement['label'];inputs,role,relation=metadata[label]
    names='; '.join(dict.fromkeys(pair[0][0] for pair in inputs))
    titles='; '.join(pair[0][1] for pair in inputs)
    locators='; '.join(pair[1] for pair in inputs)
    credit='Earlier AI authorship and reviews: Triangulated2026 and the verbatim current-paper and inherited-check records. '+relation+' This run: GPT-6 Astra (OpenAI), ChatGPT Pro mode; new reconstruction, exact finite controls and chapter/source comparisons.'
    if label in ai:
        credit+=' Additional AI proof contribution: '+ai[label]+' Its named AI systems are Claude Code, Opus 5.5 and Sonnet 5.5 (Anthropic); partial human review is recorded by that publication. No local Lean execution is claimed.'
    if label=='ex:tri-unit-quotients':
        credit+=' Earlier arithmetic corrections: DOSSIER_COMBINATORIAL_1, 27 November 2026, D17-2707 and D17-2728--2730; their complete original records and check credits are retained.'
    provenance.append({'statement':label,'role':role,'names':names,'sources':titles,'locators':locators,
      'new_and_whose':credit,'read':'Actual source scopes and access kinds: work_analysis/triangulated_surfaces/SOURCE_AUDIT.md and work_analysis/triangulated_admission/GATE_EVIDENCE.md; root primary comparisons recorded in records/sources/triangulated_sources.json.',
      'checked_by':WHO+'; '+CONTRIBUTOR,'checked_at':NOW})
    source_rows.append({'printed_label':label,'human_names':names,'human_works':titles,'inspected_locators':locators,'relation':relation})
provenance.extend([
 {'statement':'paper','role':'question','names':'Alexander Grothendieck','sources':G[1],
  'locators':'scans 83, 130--144, 184--189, 248--249 and 270',
  'new_and_whose':'Chapter two develops the exact simultaneous-family, additive-presentation and displaced-star questions through earlier AI constructions and fresh same-model checks.',
  'read':'Supplied French transcriptions at the precise scopes in the source audit. No fresh handwritten-image verdict claimed.',
  'checked_by':CONTRIBUTOR,'checked_at':NOW},
 {'statement':'paper','role':'rests_on','names':'Tim Hsu; Klaus Wohlfahrt; Angelica Babei; Andrew Fiori; Cameron Franc; David Singerman; James Strudwick; Margaret Rosemary Stanier; Basudeb Datta; Subhojoy Gupta',
  'sources':'The primary works individually cited in chapter two and the bibliography',
  'locators':'Hsu Theorems 2.3--2.4; Babei--Fiori--Franc sections 3.1--3.2.2; Singerman--Strudwick Lemma 4 and Theorem 5; Stanier Definition 3.1 and following paragraph; Datta--Gupta Lemma 3.3',
  'new_and_whose':'Chapter two proves the exact maps, arithmetic refinements and marked finite examples. All earlier AI authorship and checks remain separate.',
  'read':'Primary author/publisher text inspected at the individually recorded scopes; original Wohlfahrt proof not newly inspected.',
  'checked_by':WHO+'; '+CONTRIBUTOR,'checked_at':NOW}
])
write_table('PROVENANCE.tsv',['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at'],provenance,
 lambda r:':tri-' not in r.get('statement','') and not (r.get('statement')=='paper' and 'Chapter two' in r.get('new_and_whose','')))

checks=[]
for s in statements:
    label=s['label']
    checks.append({'statement_id':label,'date':NOW,'who':WHO+'; '+CONTRIBUTOR,'type':'targeted proof check',
      'outcome':metadata[label][2]+' The actual statement, complete proof and source occurrence destinations were read. Contributing-worker review is distinct from the separate final gate review; see the dated chapter hash and per-statement crosswalk.'})
for label in ['thm:tri-surfaces','thm:tri-arithmetic','thm:tri-covers','thm:tri-kernel']:
    checks.append({'statement_id':label,'date':'2026-12-10T23:01:59+00:00','who':CONTRIBUTOR,'type':'independent re-proof',
      'outcome':'Retained statement-first reconstruction of the supplied earlier theorem, before its proof files or referee reports were read: work_analysis/triangulated_surfaces/INDEPENDENT_REPROOF.tex, SHA256 46566e6995c6676b7b73a1ed027c72e86b370a5c092435a347a1a22fceea6697. The receipt gives the actual later file-hash recording time; no earlier timestamp is invented. This worker subsequently contributed to the printed proof.'})
checks.append({'statement_id':'thm:tri-displaced-star','date':'2026-12-10T22:48:04+00:00','who':WHO,'type':'independent re-proof',
 'outcome':'Exact-statement-only derivation before the supplied or contributing worker proof was opened; records/independent/displaced_star_statement_only.md, SHA256 2cf3140dc65481c83bf84ea5b3007defeb2fdc8a514b5aa310f2d1add72eff85. Subsequent comparison agrees on all equivalences, graph conventions, twin argument and strict-homothety clause.'})
for label in ['thm:tri-surfaces','thm:tri-arithmetic','thm:tri-covers','thm:tri-kernel','ex:tri-coprimality','thm:tri-torus','ex:tri-torus-three','prop:tri-genus14']:
    checks.append({'statement_id':label,'date':'2026-12-10','who':CONTRIBUTOR,'type':'computation or formal certificate',
      'outcome':'Fresh exact ordinary-Python program work_analysis/triangulated_surfaces/check_triangulated_surfaces.py and retained JSON output: full marked genus-fourteen matrix/coset/incidence/distance table, permitted family cases and excluded-modulus controls, and torus face/triangle counts. All passed. General group fullness uses the proved flag bound; no graph-automorphism search or proof-kernel execution is claimed.'})
write_table('CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome'],checks,lambda r:':tri-' not in r.get('statement_id',''))

root_reads={
 'Hsu1996':'Primary PDF: modular conventions p. 1351, Definitions 2.1--2.2 and Theorem 2.3 p. 1352, Theorem 2.4 and proof p. 1353.',
 'BabeiFioriFranc2023':'Supplied author TeX, sections 3.1--3.2.2, lines 640--845; author-version record opened.',
 'SingermanStrudwick2020':'Published PDF pp. 39--45, including complete Lemma 4 and Theorem 5 proofs.',
 'Stanier2022':'Supplied author TeX, Definition 3.1 and following kernel-intersection paragraph, printed p. 7.',
 'Hua2026':'Primary version-three PDF title page; section 59 coset/homothety correspondence pp. 295--296 and Theorems 59.1--59.7 at the scopes used, pp. 297--306. Landing title and PDF title differ and are both recorded. AI-produced proof contribution, not human-source provenance.',
 'DattaGupta2017':'Primary arXiv PDF, Lemma 3.3 and full proof, pp. 5--6.',
 'BokowskiKevin2025':'Publisher full text, Table 1 and sections 5.15--5.19; counts and marking comparison, not a spatial-embedding proof check.',
 'Grothendieck79':'Root reread the supplied French transcriptions at scans 83, 130--133, 137--144, 184--189 and 270; the contributing worker read the complete additional scan set in SOURCE_AUDIT.md. The cited scan-275 file was absent from the supplied selection and was initially attributed through Hua Theorems 59.3--59.4. At 23:45 UTC the root personally inspected original archive scan 275 and the automorphism continuation at the top of scan 276 (physical PDF pages 276--277), confirming the double-cone statement and its valence explanation. The unrelated ring argument on the remainder of scan 276 is outside this reading scope. The original archive PDF SHA256 is 63c2933c7088e29cce86c6fdfa461b014efd10078f318cf4c95de14c3c9b5d14.'}
source_record={'recorded_at':NOW,'access':'Supplied author/manuscript texts or web-readable primary documents. Web text retrieval is not assigned a downloaded-PDF hash.',
 'statement_human_sources':source_rows,'root_read_scopes':root_reads,'ai_contribution_sources':ai,
 'historical_checks':'work_analysis/triangulated_admission/PRESERVED_HISTORICAL_CHECKS.json',
 'current_paper_credits':'work_analysis/triangulated_surfaces/CURRENT_PAPER_CREDITS.json'}
(ROOT/'records/sources/triangulated_sources.json').write_text(json.dumps(source_record,ensure_ascii=False,indent=2)+'\n')

scans=sorted(set(list(range(24,28))+[83]+list(range(130,145))+[150,151]+list(range(160,165))+list(range(184,190))+[248,249,270]))
reading=[]
for scan in scans:
    p=ROOT.parent/'source_tome/his_french/79'/f'79_scan{scan:03d}.tex'
    reading.append({'cote':'79','scan':str(scan),'page_file':p.name,
      'read_scope':'Complete supplied French page read by the contributing worker; exact use and root reread scopes recorded in the chapter source audit.',
      'mathematical_use':'; '.join(label+' ('+loc+')' for label,(inputs,_,_) in metadata.items() for pair,loc in inputs if pair==G and re.search(r'\b'+str(scan)+r'\b',loc)) or 'Part of the complete family, star, centralizer or pinned-subgroup source passage; exact page relation is in SOURCE_AUDIT.md.',
      'reading_flag':'Transcription-level comparison. Arithmetic corrections do not purport to decide the handwriting.',
      'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'checked_by':CONTRIBUTOR})
write_table('records/READING_SCOPE.tsv',list(reading[0]),reading,lambda r:r.get('cote')!='79')
print(json.dumps({'printed_statements':len(statements),'provenance_rows':len(provenance),'current_check_events':len(checks),'manuscript_pages_read':len(reading),'inventory_status_changes':0},indent=2))
