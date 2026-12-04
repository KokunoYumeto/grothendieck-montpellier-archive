"""Register the completed independent gluing reading and explicit repairs."""
from pathlib import Path
import csv,hashlib,json
D=Path(__file__).resolve().parents[2]
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,rows,fields=None):
 fields=fields or list(rows[0]);
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
p=D/'reading_rows/71.tsv';rows=read(p)
for r in rows:
 if r['page_file'].endswith('71_scan019.tex'):r['section_or_why']='sec:gluing'
save(p,rows)
p=D/'scripts/write_71.py';s=p.read_text();old="corresponding exterior formulas.','sec:jordan')";new="corresponding exterior formulas.','sec:gluing')";assert old in s or new in s;s=s.replace(old,new);p.write_text(s)
p=D/'records_parts/v2_IDEAS.tsv';rows=read(p)
for r in rows:
 if r['id']=='V2-71-GLUE':r['example_and_what_it_computes']='Adjacent unit rectangles give the larger rectangular disk; a rectangle sharing an inner boundary interval gives a notched disk of area 6−1=5, with the exact inside/outside sets and boundary orientations.'
 if r['id']=='V2-81-GLUE':r['example_and_what_it_computes']='With c output components and local face change ΔF, G=g₁+g₂+c−2−ΔF/2; the mono/mono case has ΔF=0. Two single-edge spherical trees give c=2 and G=0, refuting an unconditional connected-output substitution.'
save(p,rows)
p=D/'records_parts/v2_LITERATURE.tsv';rows=read(p)
for r in rows:
 if r['work'].startswith('Rourke,'):
  extra=' Theorem3.38 and Corollary3.39,pp.47–49: topological ball sides for locally flat spheres; nested-shell proof read for the polygonal Jordan application.'
  if 'Corollary3.39' not in r['statement_used']:r['statement_used']+=extra
  if 'sec:jordan' not in r['section']:r['section']+='; sec:jordan'
  if 'pp.47–49' not in r['where_read']:r['where_read']+=' Root also read pp.47–49 in text and rendered original pages.'
save(p,rows)
mae=[dict(work='Maehara, R. (1984). The Jordan curve theorem via the Brouwer fixed point theorem. The American Mathematical Monthly, 91(10), 641–643.',statement_used='Jordan curve theorem,p.641; Lemmas1–2 and complete concluding proof,pp.641–643. Brouwer and interval-extension inputs remain classical background; no new Jordan theorem is claimed.',section='sec:jordan; sec:gluing',where_read='https://webhomes.maths.ed.ac.uk/~v1ranick/jordan/maehara.pdf ; local external_sources/classical_root/Maehara1984.pdf ; all three printed pages read, with all original page images inspected.')]
save(D/'records_parts/root_jordan_classical_LITERATURE.tsv',mae)
rows=[]
for cote,ns,lang in [('71',['003','014','017','019'],'French and matching English read completely'),('81',['054','055'],'French read completely; no English file supplied for either page')]:
 for n in ns:
  rows.append(dict(record='READING',row_key=f'{cote}/{cote}_scan{n}.tex',section='sec:gluing' if n in ['019','054','055'] else 'sec:jordan (dependency of sec:gluing)',verdict='pass',evidence=lang+'. Exact side/set formulas, cancelled or uncertain signs, and scope checked; page019 routing repaired.'))
rows.extend([
 dict(record='IDEAS',row_key='V2-71-GLUE',section='sec:gluing',verdict='pass after repair',evidence='All 671 source lines read. Adjacent/nested cases, openness at seam, correct subtraction of inner closed disk, rectangle coordinates and oriented boundary chains checked. Record now names the actual notched-disk example rather than an annulus.'),
 dict(record='IDEAS',row_key='V2-81-GLUE',section='sec:gluing',verdict='pass after repair',evidence='Dart transpositions and all three face-cycle changes checked directly; Euler formula includes component count. Record now distinguishes the general formula from its mono/mono specialization.'),
 dict(record='LITERATURE',row_key='Rourke and Sanderson (1972)',section='sec:gluing',verdict='pass',evidence='Original pp.16–20,Theorems2.14–2.15,Lemmas2.16–2.17 read; missing coning formula and examples recovered in original printed p.19 image. The injective finite-tree hypothesis holds for the stated seam diagram.'),
 dict(record='LITERATURE',row_key='Maehara (1984)',section='sec:gluing',verdict='pass',evidence='All three original pages read. This supplies the Jordan separation dependency; the short Jordan source insertion will also receive an independent rereading by the Jordan auditor.'),
 dict(record='RESULTS_CITED',row_key='scope check: no row assigned to sec:gluing',section='sec:gluing',verdict='pass',evidence='No result-register row claims a new gluing theorem; the exposition reconstructs elementary primary calculations and cites the classical PL theorem.'),
 dict(record='FIELD',row_key='scope check: no row assigned to sec:gluing',section='sec:gluing',verdict='pass',evidence='No current-source row is assigned to this section; its final deployment comparison is an internal cross-reference to the separately audited modern surface theorem.')])
save(D/'audit/PART_E_root_gluing_rows.tsv',rows)
(D/'audit/PART_E_root_gluing_hashes.json').write_text(json.dumps({'v2_gluing.tex':hashlib.sha256((D/'sections/v2_gluing.tex').read_bytes()).hexdigest()},indent=2)+'\n')
save(D/'records_parts/root_gluing_independent_CHECK_EVENTS.tsv',[
 dict(statement_id='V2-71-GLUE',date='2026-12-04',who='GPT-6 Astra Pro /root, independent of prose author; inherited research effort',type='targeted proof check',outcome='Exact external/nested region formulas, local seam openness, coordinates, areas and boundary orientations checked against primary71/019 and complete prose.'),
 dict(statement_id='V2-81-GLUE',date='2026-12-04',who='GPT-6 Astra Pro /root, independent of prose author; inherited research effort',type='independent re-proof',outcome='Computed φ′=φ(a b)(ā b̄), cycle changes−2,−2,0 and total-genus formula; two bridge edges verify the required output-component term.'),
 dict(statement_id='L:Maehara1984:Jordan',date='2026-12-04',who='GPT-6 Astra Pro /root; inherited research effort',type='used and rechecked in this run',outcome='Complete pp.641–643 proof and figures read; Tietze extension, fixed-point rectangle crossing, bounded-region existence and uniqueness verified at the operative argument.'),
 dict(statement_id='L:RourkeSanderson1972:2.14-2.17',date='2026-12-04',who='GPT-6 Astra Pro /root; inherited research effort',type='used and rechecked in this run',outcome='Original pp.16–20, including printed p.19 formula image, read. Target refinement, pullback subdivision and coning extension justify the injective seam tree.'),
 dict(statement_id='L:RourkeSanderson1972:3.38-3.39',date='2026-12-04',who='GPT-6 Astra Pro /root; inherited research effort',type='used and rechecked in this run',outcome='Original pp.47–49 text and images read. Nested-shell connected-sum argument and exhaustion supply topological disk closures for locally flat polygonal circles; underlying disc/collar theorems are imported classical inputs.')])
for name in ['Maehara1984.pdf']:
 p=D.parent/'external_sources/classical_root'/name
 save(D/'logs/ROOT_JORDAN_SOURCE_READING.tsv',[dict(source=name,address='https://webhomes.maths.ed.ac.uk/~v1ranick/jordan/maehara.pdf',sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=str(p.stat().st_size),pages_used='641–643, complete article and all three rendered pages',date='2026-12-04')])
print('Gluing independent audit saved:',len(rows),'scope/row checks; three record descriptions repaired.')
