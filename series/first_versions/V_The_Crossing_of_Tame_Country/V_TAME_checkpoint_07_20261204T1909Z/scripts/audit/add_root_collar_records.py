from pathlib import Path
import csv
b=Path('deliverables'); p=b/'records_parts/root_RESULTS_CITED.tsv'
with p.open() as f:r=list(csv.DictReader(f,delimiter='\t'));fields=list(r[0])
raw='''R:SA20:A.101¦Projection-preserving cylinder automorphisms and base-and-vertex-fixed cone automorphisms contract in finite definable families.¦classical constructions proved under the stated markings¦A.101¦sec:cone-germs¦Interpolate each increasing interval map with the identity; compress a base-fixed cone map into a shrinking subcone.¦eq:cone-alexander
R:SA20:A.102¦The space of strict parametrized collars of a compact definable collared pair is contractible.¦proved under the joint-family convention; consolidated in current Theorem1.1¦A.102¦sec:collar-spaces¦The coherent strip-insertion homotopy contracts every finite family and respects its face restrictions.¦thm:collar-choice-space
R:SA20:A.103¦For a finite torus model of dimension at least six, pseudoisotopy components form the additive group F2[Z^d] modulo its constant basis vector.¦classical theorem with stated PL, TOP and definable component comparisons¦A.103¦sec:collar-spaces¦The classical torus calculation removes the constant coefficient; relative isotopy and category comparisons preserve composition.¦eq:collar-torus-group
R:SA20:A.105¦Rigidified boundary blow-up and cone collapse are inverse, and erasing cone coordinates is a weak equivalence on marked mapping spaces.¦proved under strictness and complete coordinate markings¦A.105¦sec:cone-germs¦Cut at the marked outer face, attach its product cylinder, and contract the base-fixed cone discrepancy on each mapping space.¦subsec:cone-eleven-arrows
R:SA20:A.107¦A finite definable local collar atlas on a closed definable subset glues to an open collar; compactness gives a strict closed collar.¦classical finite gluing construction with definability checked¦A.107¦sec:collar-spaces¦Spindle straightening aligns overlap charts; finite closed shrinkings and distance functions separate the remaining pieces.¦subsec:collar-existence
R:SA20:A.108¦Every compact definable pointed space admits a strict conical neighborhood, including an isolated point.¦classical consequence of marked definable triangulation¦A.108¦sec:cone-germs¦The barycentric coordinate of the marked vertex defines a closed cone level and an exterior product band.¦subsec:cone-existence
R:SA20:A.109¦Attaching a marked product collar or a marked cone is an enriched equivalence with the corresponding fully rigidified category.¦proved in the finite-family category, including empty and finitely labeled boundary pieces¦A.109¦sec:cone-germs¦Exterior restriction and unique product or cone extension are inverse on objects and on total family mapping spaces.¦subsec:cone-eleven-arrows
R:SA20:A.110¦The displayed collar-absorption and cone-absorption transformations are not natural for unmarked pairs; an extended collar restores strict naturality.¦refuted unmarked assertion; corrected marked transformation proved¦A.110¦sec:cone-germs¦Every interval automorphism fixes the adjoined interval, but their common fixed set in the original interval has only two points.¦subsec:cone-eleven-arrows
R:SA20:A.112¦Exactly five of the eleven marked collar–cone comparison arrows are equivalences in the stipulated model; six fail on the torus.¦proved classification under the stated object and morphism conventions¦A.112¦sec:cone-germs¦Split off the lower-shell pseudoisotopy kernel, compress into the upper shell, and use the cone Alexander kernel and two-out-of-three.¦subsec:cone-eleven-arrows
R:SA20:A.113¦Closed definable manifold pseudoisotopy components agree with those of a finite PL model; real PL-to-TOP is a weak equivalence in dimensions at least five.¦classical comparison under compactness, exact markings and dimension hypotheses; no full definable higher comparison asserted¦A.113¦sec:collar-spaces¦Relative straightening and isotopy give the component bijection; the PL–TOP section-space comparison supplies the real weak equivalence.¦subsec:collar-category-comparison'''
new=[];mapping=[]
for line in raw.splitlines():
 id,statement,status,theorem,section,key_step,label=line.split('¦')
 row=dict(zip(fields,[id,statement,status,"Autour d'Esquisse d'un programme: research dossier",'Recovered RESEARCH_SA20, parts/collars.tex',theorem,section,key_step]))
 new.append(row);mapping.append((id,label))
assert not {x['id'] for x in new}&{x['id'] for x in r}
r+=new
for row in r:
 if row['id']=='R:SA21:prime-representation':row['section']='sec:workshops;sec:atelier-axioms'
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(r)
s=b/'scripts/author_root_records.py';t=s.read_text();needle="table('RESULTS_CITED',['id','statement','status','paper','identifier','theorem','section','key_step'],r'''\n"
assert needle in t
t=t.replace(needle,needle+'\n'.join('¦'.join(x[k] for k in fields) for x in new)+'\n',1)
old='Theorems1–2 and application3, pp.119–125: contraction by inserting a collar strip and relative parameter control; proofs read.'
replacement='Theorem2, pp.123–124, complete proof: two locally flat collars are ambiently isotopic relative to the original boundary; this pairwise theorem does not itself assert a coherent contraction of all parameter families. Theorem1 and application3 were also read.'
t=t.replace(old,replacement)
lines=t.splitlines()
for i,x in enumerate(lines):
 if x.startswith('R:SA21:prime-representation¦'):lines[i]=x.replace('¦sec:workshops¦','¦sec:workshops;sec:atelier-axioms¦')
s.write_text('\n'.join(lines)+'\n')
p=b/'records_parts/root_LITERATURE.tsv';t=p.read_text();assert old in t;p.write_text(t.replace(old,replacement))
p=b/'reading_rows/119.tsv'
with p.open() as f:rr=list(csv.DictReader(f,delimiter='\t'));ff=list(rr[0])
for row in rr:
 if row['page_file']=='119_scan150.tex':assert row['section_or_why']=='sec:collar-spaces';row['section_or_why']='sec:cone-germs'
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=ff,delimiter='\t');w.writeheader();w.writerows(rr)
p=b/'scripts/build_frontmatter.py';t=p.read_text();t=t.replace("mapping=r'''", "mapping=r'''"+'\n'.join(' '.join(x) for x in mapping)+'\n',1)
t=t.replace("selected.sort(key=lambda r:(order[r['section']],rs.index(r)))", "def first_section(row):return re.search(r'sec:[A-Za-z0-9._:-]+',row['section']).group(0)\nselected.sort(key=lambda r:(order[first_section(r)],rs.index(r)))")
t=t.replace("sec=r['section'];m=manifest[order[sec]]", "sec=first_section(r);m=manifest[order[sec]]")
t=t.replace("aliases={'E:","aliases={'R:SA20:A.102':'V:COLLARS:1.1','E:",1)
known=['R:SA20:A.101','R:SA20:A.103','R:SA20:A.107','R:SA20:A.108','R:SA20:A.113']
t=t.replace('background={','background={\n'+''.join(repr(x)+":'classical prerequisite, explained at its use',\n" for x in known),1)
p.write_text(t)
p=b/'sections/root_cone-germs.tex';t=p.read_text();needle='\\subsection{Reading the eleven arrows with their markings}';assert needle in t;t=t.replace(needle,needle+'\n\\label{subsec:cone-eleven-arrows}');p.write_text(t)
# Authored events record only source/proof readings already performed, with additions awaiting prose check.
p=b/'records_parts/root_collar_audit_CHECK_EVENTS.tsv'
with p.open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['statement_id','date','who','type','outcome'])
 for row in new:w.writerow([row['id'],'2026-12-04','GPT-6 Astra Pro; root independent reader of read_forms collar prose; effort setting unavailable','targeted proof check',row['key_step']+' Entire SA20 collars source read; prose placement and final hash checked separately in Part E ledger.'])
 w.writerow(['CL:Chernavskii1969:Th1','2026-12-04','GPT-6 Astra Pro; root; effort setting unavailable','targeted proof check','Read complete original four-page Russian MathNet PDF text, pp1247–1250, including theorem, compact-family definition, relative/support remarks, three-step proof sketch and covering-isotopy consequence. Actual reliance remains an imported announced theorem with dependencies identified.'])
 w.writerow(['CL:Brown1962:finite-gluing','2026-12-04','GPT-6 Astra Pro; root; effort setting unavailable','targeted proof check','Read definitions and full Lemmas0–4 and Theorem1, pp332–338. Finite overlap straightening, separated shrunk charts and distance-height extension use definable finite operations; no countable gluing or general metric-field transfer assumed.'])
print('Added',len(new),'collar result rows; corrected Armstrong attribution and119/150 destination.')
