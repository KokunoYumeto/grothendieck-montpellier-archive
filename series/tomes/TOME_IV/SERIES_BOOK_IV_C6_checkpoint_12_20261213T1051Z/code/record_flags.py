"""Write the first chapter's explicit source and check records.

This program does not decide the global inventory. Admission and the source
crosswalk are reviewed separately. Reruns preserve records from other chapters.
"""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CHAPTER=ROOT/'chapters'/'01_flags.tex'
NOW=datetime.now(timezone.utc).isoformat(timespec='seconds')
WRITER='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root writer'
CHECKER='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV independent worker prompt_scope_audit'


def write_table(name, columns, rows, preserve=False):
    path=ROOT/name
    old=[]
    if preserve and path.exists():
        with path.open(newline='') as f:
            old=list(csv.DictReader(f,delimiter='\t'))
        if name=='PROVENANCE.tsv':
            old=[r for r in old if '[flags-' not in r.get('statement','') and ':flags-' not in r.get('statement','') and not (r.get('statement')=='paper' and 'first chapter' in r.get('new_and_whose',''))]
        elif name=='CHECK_EVENTS.tsv':
            old=[r for r in old if ':flags-' not in r.get('statement_id','')]
        elif name=='HIS_PASSAGES.tsv':
            old=[r for r in old if not r.get('id','').startswith('flags-')]
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=columns,delimiter='\t')
        w.writeheader();w.writerows(old+rows)


def chapter_statements():
    text=CHAPTER.read_text()
    text=re.sub(r'^\\resultid\{.*\}\n','',text,flags=re.M)
    text=re.sub(r'\\label\{[^}]+:proof\}','',text)
    rx=re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|definition|example|question|remark)\}(?:\[([^]]*)\])?\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
    return [{'kind':m[1],'name':m[2] or '', 'label':m[3], 'statement':re.sub(r'\s+',' ',m[4]).strip()} for m in rx.finditer(text)]


# Each entry specifies human question or input and the actual inspected locator.
metadata={
 'def:flags-filtration':('Alexander Grothendieck','Notes on cellular maps and filtered manifolds, cote 76','scans 36--38','idea','Definition written with explicit finiteness and normalized-ball clauses; source wording compared by TOME_IV.'),
 'lem:flags-chambers':('Andrew Vince; Vladimir A. Voevodsky; Allen Hatcher','Combinatorial Maps; Flags and Grothendieck cartographic group; Algebraic Topology','Vince section 2, pp. 3--4 and Theorems 3.1--3.3, pp. 7--8; Voevodsky section 2.0; Hatcher Appendix p. 535','uses','Coordinate and face-identity proof reworked from the earlier GPT-6 Astra cartographic papers; the orbit construction is Voevodsky\'s.'),
 'lem:flags-sheet':('Alexander Grothendieck; Allen Hatcher','Cote 76; Algebraic Topology','Grothendieck scans 36--38; Hatcher Theorem 1.38, p. 67, for its covering application','idea','Finite-sheet extension proof originates in GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026; this run rechecks the compact connected cluster argument.'),
 'lem:flags-parameter':('Alexander Grothendieck','Cote 76, isotopies of admissible maps','scans 37--40','completes','Parameter extension from the 2--3 December 2026 GPT-6 Astra (OpenAI), ChatGPT Pro mode, cartographic work; independent derivation in this run.'),
 'lem:flags-coordinates':('Vladimir A. Voevodsky; James W. Alexander; Allen Hatcher','Flags and Grothendieck cartographic group; On the deformation of an n-cell; Algebraic Topology','Voevodsky sections 2.0, 3.5--3.6; Alexander pp. 406--407; Hatcher Appendix p. 535','uses','Normalized-ball compatibility is the earlier GPT-6 Astra proof, rewritten with the finite-sheet gluing step; no novelty claimed for radial extension.'),
 'lem:flags-residues':('Allen Hatcher','Algebraic Topology','Theorem 3.26, p. 236, together with the local-homology description in section 3.3','uses','Residue proof by mod-two top cycles supplied independently by GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_IV; finite flag-chain conclusion compared with the earlier proof.'),
 'prop:flags-cascade':('Alexander Grothendieck; Vladimir A. Voevodsky','Cote 76; Flags and Grothendieck cartographic group','Grothendieck scans 38--41; Voevodsky sections 2.0, 3.5--3.6','completes','Recovery of the complete incidence cascade from the full flags, including repeated incidence occurrences, reworked from the earlier GPT-6 Astra papers.'),
 'lem:flags-manifold':('Robert D. Edwards; Grigori Perelman; John W. Morgan; Gang Tian; Andrew Putman; Michael Hartley Freedman; Laurence C. Siebenmann; Allen Hatcher','The topology of manifolds and cell-like maps; Ricci Flow and the Poincare Conjecture; The classification of surfaces; The topology of four-dimensional manifolds; Algebraic Topology','Edwards section 8, pp. 118--119; Morgan--Tian Corollary 0.2(a), p. 6 and footnote p. 5; Putman Theorem 5.1, pp. 15--16; Freedman Corollary 1.3 prime (Siebenmann), pp. 367--368; Hatcher Corollary 4.33, pp. 367--368','uses','Classical topological link input; dimension-four deduction from the named human theorems. No new manifold characterization claimed.'),
 'thm:flags-recognition':('Alexander Grothendieck; Vladimir A. Voevodsky; David E. Cardoze; Gary L. Miller; Todd Phillips; Robert D. Edwards; Grigori Perelman','Cote 76; Flags and Grothendieck cartographic group; Representing topological structures using cell-chains; The topology of manifolds and cell-like maps; Ricci Flow and the Poincare Conjecture','Grothendieck scan 43; Voevodsky section 2.0; Cardoze--Miller--Phillips Definition 3, author p. 6, Theorem 3, p. 9; Edwards section 8; Morgan--Tian Corollary 0.2(a)','completes','Exact recognition theorem by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026; new presentation and independent re-proof for TOME_IV, without a new priority claim.'),
 'prop:flags-orthogonality':('David E. Cardoze; Gary L. Miller; Todd Phillips','Representing topological structures using cell-chains','Definition 3, author version p. 6, and Theorem 3, p. 9','uses','The human orthogonality axiom is unchanged; explicit equivalence with adjacent quotient tests retained from the cartographic paper.'),
 'ex:flags-two-darts':('Sylvie Alayrangues; Xavier Daragon; Jacques-Olivier Lachaud; Pascal Lienhardt','Equivalence between closed connected n-G-maps without multi-incidence and n-surfaces','section 2.4, p. 9; Figure 14, p. 16, journal version 2008','uses','The two-dart example is human; the additional regular dihedral action is the earlier GPT-6 Astra statement D17-654. This run proves both exact failures and independently checks the stronger independent-product freeness calculation.'),
 'lem:flags-isotopy':('James W. Alexander; Alexander Grothendieck; Mario Bonk; Daniel Meyer',r'On the deformation of an \(n\)-cell; Cote 76; Expanding Thurston Maps','Alexander pp. 406--407; Grothendieck scans 37--40; Bonk--Meyer Lemma 5.11(ii)--(iii), pp. 142--144','uses','Alexander\'s relative-boundary deformation is applied to normalized incidence balls; the global gluing is from the earlier GPT-6 Astra map proof.'),
 'thm:flags-cascades':('Alexander Grothendieck; James W. Alexander; Mario Bonk; Daniel Meyer',r'Cote 76; On the deformation of an \(n\)-cell; Expanding Thurston Maps','Grothendieck scans 39--42; Alexander pp. 406--407; Bonk--Meyer Lemma 5.11(ii)--(iii), pp. 142--144','completes','Incidence-cascade classification by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2--3 December 2026, hexagon:2612.00478v1 Theorem E; independent same-model re-proof here.'),
 'lem:flags-sides':('Alexander Grothendieck; David E. Cardoze; Gary L. Miller; Todd Phillips','Cote 76; Representing topological structures using cell-chains','Grothendieck scans 38--39; Cardoze--Miller--Phillips Definition 3, author p. 6','idea','The two-side criterion and propagation of orbit bijections belong to the earlier GPT-6 Astra map proof; this run checks the exact coordinate maps.'),
 'thm:flags-equivalence':('Alexander Grothendieck; James W. Alexander; Vladimir A. Voevodsky','Cote 76; On the deformation of an n-cell; Flags and Grothendieck cartographic group','Grothendieck scan 39 Theorem 1 and scan 43; Alexander pp. 406--407; Voevodsky section 2','completes','Corrected equivalence by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2--3 December 2026, hexagon:2612.00478v1 Theorem C; exact morphism class and quasi-inverse retained.'),
 'prop:flags-fold':('Alexander Grothendieck','Cote 76, admissible morphisms and full flags','scans 37--39','completes','Six-edge circle counterexample by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2--3 December 2026; recomputed from edge walks in this run.'),
 'prop:flags-polygon':('Alexander Grothendieck; Allen Hatcher','Cote 76; Algebraic Topology','Grothendieck scan 39; Hatcher section 2.2, degree of maps of spheres','completes','Polygon-boundary obstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2--3 December 2026; all flag operators and the degree calculation rechecked.'),
 'prop:flags-darts':('Gareth A. Jones; David Singerman; James W. Alexander','Theory of maps on orientable surfaces; On the deformation of an n-cell','Jones--Singerman section 2 p. 279, Corollary 3.2 pp. 282--283, Proposition 5.5 p. 293; Alexander pp. 406--407','completes','Literal-functor correction in hexagon:2612.00478v1 Proposition 8.3, GPT-6 Astra (OpenAI), ChatGPT Pro mode; primary full text now inspected by TOME_IV, exact kernel and explicit twist retained.'),
 'lem:flags-suspension':('Vladimir A. Voevodsky; Allen Hatcher','Flags and Grothendieck cartographic group; Algebraic Topology','Voevodsky section 2.0; Hatcher section 3.3 and Theorem 3.26, p. 236','uses','Ordinary suspension lemma retained from the earlier GPT-6 Astra proof at its full topological triangulation scope; independent statement-only derivation frozen in this run.'),
 'thm:flags-algorithm':('Abigail Thompson; Hyam Rubinstein; Sergei P. Novikov; I. A. Volodin; V. E. Kuznetsov; A. T. Fomenko; Grigori Perelman','Thin position and the recognition problem for \\(S^3\\); The problem of discriminating algorithmically the standard three-dimensional sphere; Ricci Flow and the Poincare Conjecture','Thompson Theorem 1 p. 613; Novikov theorem in section 10 pp. 169--171, Lemmas 1--2; Morgan--Tian Corollary 0.2(a)','uses','Transport to the normalized-ball flag problem by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026; independent reduction and promise checks in TOME_IV.'),
 'q:flags-five':('Alexander Grothendieck; Michael Joswig; Davide Lofano; Frank H. Lutz; Mimi Tsuruga','Cote 76; Frontiers of sphere recognition in practice','Grothendieck scan 43; Joswig--Lofano--Lutz--Tsuruga Introduction, pp. 503--504','idea','The exact dimension-five question is retained from the earlier GPT-6 Astra recognition work. The chapter proves the tests its approach reaches and asserts no unproved equivalence with four-sphere recognition.'),
}

statements=chapter_statements()
assert {r['label'] for r in statements}==set(metadata)
provenance=[]
checks=[]
for i,row in enumerate(statements,1):
    label=row['label']
    names,sources,locators,role,credit=[v.replace('\\\\(', '\\(').replace('\\\\)', '\\)') for v in metadata[label]]
    provenance.append({'statement':f"{row['kind'].title()} 1.{i} ({row['name']}) [{label}]",'role':role,'names':names,'sources':sources,'locators':locators,'new_and_whose':credit,'read':'Root inspected the named supplied or primary author/publisher text at the locator on 10 December 2026; exact route in records/sources/flags_sources.json.','checked_by':CHECKER,'checked_at':'2026-12-10T23:00:44+00:00'})
    if row['kind'] not in ('definition','question'):
        checks.append({'statement_id':label,'date':NOW,'who':WRITER,'type':'targeted proof check','outcome':'Printed proof checked against its stated domain, coordinate maps, cited input, and supplied proof. Separate-worker proof and source comparison completed at 2026-12-10T23:00:44+00:00; see records/FLAGS_AUDIT_RECEIPT.json.'})

for label,record in [('thm:flags-recognition','flags_reproof.md'),('thm:flags-cascades','flags_reproof.md'),('thm:flags-equivalence','flags_reproof.md'),('thm:flags-algorithm','flags_decision_reproof.md')]:
    checks.append({'statement_id':label,'date':NOW,'who':CHECKER,'type':'independent re-proof','outcome':'Derived from the statement-only packet before seeing its supplied proof; same model, separate worker; frozen at records/independent/'+record+'. Human link/sphere theorems are cited inputs, not newly proved by this event.'})
for label in ['lem:flags-chambers','prop:flags-orthogonality','ex:flags-two-darts','prop:flags-fold','prop:flags-polygon','thm:flags-recognition','thm:flags-equivalence']:
    checks.append({'statement_id':label,'date':NOW,'who':WRITER,'type':'computation or formal certificate','outcome':'Fresh code/check_flags.py passed. Exhaustive finite orbit comparison on 1603 labelled systems of sizes 2, 4, 6; tetrahedron, actual-face two-dart control, circle walks, and polygon maps. Finite tests only; no formal proof or general topological certificate claimed.'})

checks.append({'statement_id':'lem:flags-suspension','date':'2026-12-10T22:53:16+00:00','who':WRITER,'type':'independent re-proof','outcome':'Statement-only derivation frozen before opening the supplied suspension proof: records/independent/suspension_statement_only.md, SHA256 60b9e914e1aaf799fb1fbe5c2fbd5b1bf174902a7aca35cf4046eb5b0fdfc8a6. Separate-worker comparison subsequently agreed at the full topological triangulation scope.'})
for label in ['lem:flags-residues','lem:flags-suspension','ex:flags-two-darts','thm:flags-recognition']:
    checks.append({'statement_id':label,'date':'2026-12-10T23:00:44+00:00','who':CHECKER,'type':'computation or formal certificate','outcome':'Independent code/check_flags_independent.py: tetrahedral-sphere and torus suspensions, actual orbit residues, apex homology, and regular dihedral independent-product controls; detailed output in records/flags_independent_computation.json. Finite controls supplement the proofs.'})
checks.append({'statement_id':'ex:flags-two-darts','date':'2026-12-10T23:00:44+00:00','who':CHECKER,'type':"refuted, with the refined statement's id",'outcome':'E:AG_CORRECTIONS:SA04-K76-03 (inventory IV-I-00082): individual generator freeness does not suffice in dimension two. The explicit two-dart system has spherical chamber space and a singleton lower quotient. Corrected recognition statement: thm:flags-recognition with conditions (S), (R), and (M). Source and exact comparison preserved in the candidate table.'})

provenance.extend([
 {'statement':'paper','role':'question','names':'Alexander Grothendieck','sources':'Notes on cellular maps and filtered manifolds, cote 76','locators':'scans 36--43, essential-image question on scan 43','new_and_whose':'The first chapter addresses this question at its finite normalized-ball scope. Whole-tome provenance grows only as chapters are admitted.','read':'Supplied French and English pages read at scans 36--43.','checked_by':CHECKER,'checked_at':'2026-12-10T23:00:44+00:00'},
 {'statement':'paper','role':'rests_on','names':'Vladimir A. Voevodsky; David E. Cardoze; Gary L. Miller; Todd Phillips; Robert D. Edwards; Grigori Perelman; Abigail Thompson; Sergei P. Novikov; James W. Alexander','sources':'Works individually cited in the first chapter and its bibliography','locators':'Voevodsky section 2.0; Cardoze--Miller--Phillips Definition 3; Edwards section 8; Morgan--Tian Corollary 0.2(a); Thompson Theorem 1; Novikov section 10; Alexander pp. 406--407','new_and_whose':'The first chapter consolidates earlier GPT-6 Astra results and adds explicit independent proof records and corrected source-edition locators.','read':'Primary texts opened at the stated locators, 10 December 2026.','checked_by':CHECKER,'checked_at':'2026-12-10T23:00:44+00:00'}
])
write_table('PROVENANCE.tsv',['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at'],provenance,True)
write_table('CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome'],checks,True)
write_table('HIS_PASSAGES.tsv',['id','cote','page_file','first_line','last_line','why','commentary'],[
 {'id':'flags-question','cote':'76','page_file':'76_scan043.tex','first_line':2,'last_line':4,'why':'The essential-image question and its explicit connection with sphere recognition.','commentary':r'Theorem~\ref{thm:flags-recognition} gives the recognition criterion for the finite normalized-ball category. The algorithmic statement in Theorem~\ref{thm:flags-algorithm} uses the specified sphere tests; its unresolved dimension is stated in Question~\ref{q:flags-five}.'},
 {'id':'flags-morphisms','cote':'76','page_file':'76_scan039.tex','first_line':2,'last_line':4,'why':'The stated full faithfulness and generator-wise freeness are the claims compared with explicit reconstruction and morphism maps.','commentary':r'The circle fold and polygon-boundary calculation in Propositions~\ref{prop:flags-fold} and~\ref{prop:flags-polygon} locate the morphism requirements. Theorem~\ref{thm:flags-equivalence} proves the corrected statement with those requirements and the isotopy quotient specified.'},
],True)
(ROOT/'records'/'FLAGS_PRINTED_STATEMENTS.json').write_text(json.dumps(statements,ensure_ascii=False,indent=2)+'\n')
attachments=[]
for path in sorted((ROOT.parent/'upload').iterdir()):
    if path.is_file():
        attachments.append({'name':path.name,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'read_from':'provided local attachment copy'})
(ROOT/'records'/'ATTACHMENT_RECEIPT.json').write_text(json.dumps(attachments,indent=2)+'\n')
print(json.dumps({'chapter_statements':len(statements),'provenance_rows':len(provenance),'new_check_events':len(checks),'attachments':len(attachments)},indent=2))
