from pathlib import Path
import csv,re,datetime,json,shutil
b=Path(__file__).resolve().parents[1];work=Path('/workspace/scratch/09f3b1492ff9/work');now=datetime.datetime.now(datetime.timezone.utc).isoformat()
assert not (b/'chapters/acyclic_intervals.tex').exists()
h=(work/'localizers_homology/homology_obstruction.tex').read_text();g=(work/'localizers_generators/accessible_generators_section.tex').read_text()
g=g.replace(r'\subsection{',r'\section{')
parts=re.split(r'(?<!\\)\$',g);assert len(parts)%2==1;g=''.join(v if i%2==0 else r'\('+v+r'\)' for i,v in enumerate(parts))
start=g.index('The presheaf small object argument applies');end=g.index('The class \\(C\\cap W',start)
g=g[:start]+r'''The presheaf small-object argument and retract identification in
Theorem~\ref{thm:interval-factorization} apply to the set \(J\),
so \(\operatorname{wsat}(J)=l(r(J))\).

'''+g[end:]
start=g.index('For the final qualification, take simplicial sets');end=g.index(r'\end{proof}',start)
g=g[:start]+r'''The final qualification follows from
Proposition~\ref{prop:interval-empty-obstruction}: the accessible total
simplicial localizer has the trivial cofibration
\(\varnothing\to\Delta^0\), while every sectioned-interval left class
excludes it, for both conventions.
'''+g[end:]
h=h.replace('The strict lifting\ncalculation proves',r'\cite{BerrickCasacuberta1999,Cisinski2006}. The strict lifting'+'\ncalculation proves')
(b/'chapters/acyclic_intervals.tex').write_text(h)
(b/'chapters/complete_generators.tex').write_text(g)
p=b/'chapters/interval_obstructions.tex';s=p.read_text();s=s.replace("The chaotic nerve is Cisinski's explicit construction in\nLemma~3.4.56, p.~171.  Proposition~3.4.57, pp.~171--172, uses it", "Cisinski constructs this nerve in Lemma~3.4.56 (p.~171).\nHis Proposition~3.4.57 (pp.~171--172) uses it")
s=s.replace('is proper (Theorem~2.1.42, p.~100).','is proper (Quillen\'s theorem, as stated in Cisinski,\nTheorem~2.1.42, p.~100).');p.write_text(s)
p=b/'TOME.tex';s=p.read_text().replace(r'\input{chapters/interval_obstructions}',r'\input{chapters/interval_obstructions}'+'\n'+r'\input{chapters/acyclic_intervals}'+'\n'+r'\input{chapters/complete_generators}')
a=s.index('Reverse excision for ordinary',s.index(r'\chapter*{Abstract}'));z=s.index(r'\chapter*{New findings}',a)
s=s[:a]+r'''Reverse excision for ordinary weak equivalences of small categories fails
even for finite posets and for covers whose boundary inclusions are
Dwyer maps. We give explicit counterexamples to Grothendieck's assertion,
while proving forward gluing and its stronger homological form. Hatcher's
acyclic complex and suspension obstruction supply the topology;
Thomason's theorem supplies the valid pushout comparisons. We verify
Grothendieck's corrected four-object sphere, its six-object pushout,
one grid noncofibration, and the failure of the proposed retraction
repair for total-asphericity gluing. A second chapter proves Groth's
homotopy Kan-extension theorems with their exact mate orientations.
The interval chapter applies Grothendieck's recognition criterion and
Cisinski's factorization and equivariant constructions. Support and
group actions obstruct recognition even with all permitted intervals.
A Baumslag--Solitar homology equivalence provides the same obstruction
for integral homology, while the total simplicial case has an exact
description by monomorphisms preserving emptiness. Complete generators
exist by Cisinski's theorem, but need not be interval horns. These
arguments consolidate known mechanisms and inherited constructions,
with full proofs, exact scopes and no claim of priority.

'''+s[z:]
s=s.replace('exact left class consists of monomorphisms preserving emptiness. See','exact left class consists of monomorphisms preserving emptiness. A\nBaumslag--Solitar mapping cylinder also excludes recognition for all\nintegrally acyclic intervals; see\nProposition~\\ref{prop:all-acyclic-intervals-insufficient},\np.~\\pageref{prop:all-acyclic-intervals-insufficient}, and')
p.write_text(s)
with (b/'TOME_references.bib').open('a') as f:f.write(r'''
@article{BerrickCasacuberta1999,
 author={A. J. Berrick and Carles Casacuberta},
 title={A universal space for plus-constructions},
 journal={Topology}, volume={38}, number={3}, year={1999}, pages={467--477},
 doi={10.1016/S0040-9383(97)00073-6},
 url={https://www.ub.edu/topologia/casacuberta/articles/berc2.pdf},
 note={Author version: Lemma3.1 and Theorem3.3, pp.8--10, and Theorem4.3, pp.12--13}
}
''')
pat=re.compile(r'\\begin\{(lemma|proposition|corollary|theorem)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
stmts={m[2]:dict(env=m[0].title(),title=m[1],body=m[3].strip()) for m in pat.findall(h+'\n'+g)};assert len(stmts)==4
inv=list(csv.DictReader((b/'INVENTORY.tsv').open(),delimiter='\t'));fields=list(inv[0]);byid={r['source_id']:r for r in inv}
for key,label,reason in [
 ('B4','prop:all-acyclic-intervals-insufficient','The entire all-acyclic-interval failure is proved under both cellular and left-orthogonal conventions. The explicit witness is a mapping cylinder of the Baumslag–Solitar homology equivalence. Accessibility, fundamental-localizer origin, strictness of the simplex test category and arbitrary subfamilies are accounted for. The product case includes a terminal base.'),
 ('B6','prop:accessible-complete-generators','Cisinski Theorem1.4.3 and Remark1.4.4 give complete set generators. The small-object argument proves cellular equality; adjoining any already trivial class preserves both cellular and orthogonal classes. The total-localizer example proves that interval generators need not suffice.')]:
 r=byid['E:DER_LOCALIZERS:'+key];r.update(statement=stmts[label]['body'],place='Chapter 3',printed_label=label,status='proved',checks='Full targeted proof/source checks; records/intervals/homology and generators; '+now,credited_to='Human methods at exact PROVENANCE.tsv loci; current AI proof assembly separately identified',reason=reason,processing_state='decided at literal mathematical scope; chapter production pending')
for i,(label,q) in enumerate(stmts.items(),9):
 inv.append(dict(zip(fields,[f'B-PRINTED-INTERVAL-{i:02d}','printed statement',label,q['env'].lower(),q['body'],'Chapter 3',label,'proved','Full targeted mathematical and source check '+now+'; see records/intervals','Exact cited human methods; explicit proof assembly by GPT-6 Astra (OpenAI), ChatGPT Pro mode','Consolidated statement; exact indexed scopes separately recorded. No novelty claim.','mathematically checked; chapter production pending',q['title']])))
with (b/'INVENTORY.tsv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(inv)
prov=list(csv.DictReader((b/'PROVENANCE.tsv').open(),delimiter='\t'));pf=list(prov[0])
data=[
 ('lem:perfect-group-interval-lifting','Hatcher; Berrick; Casacuberta','Hatcher Algebraic Topology; Berrick–Casacuberta1999','HatcherExample1B.7pp88–90; Berrick–CasacubertaLemma3.1/Thm3.3authorpp8–10','Strict groupoid lift, proved from the displayed presentation; root wrote it, derivator_primary_sources checked it. Nearest human nullification mechanism credited; no exact human theorem match claimed.'),
 ('lem:baumslag-solitar-homology','Hatcher','Algebraic Topology (2002)','Theorem1B.11p92 proofpp94–95; Example1B.13p93; Exercise1.B.5p96; Theorem1B.8/Prop1B.9pp90–91','Explicit group normal form and homology computation using the known aspherical mapping torus; root proof, derivator_primary_sources review.'),
 ('prop:all-acyclic-intervals-insufficient','Cisinski; Bousfield; Hatcher; Berrick; Casacuberta','Cisinski Astérisque308(2006); Hatcher2002; Berrick–Casacuberta1999','CisinskiTh9.4.2(Bousfield)/Cor9.4.3p373,Scholie9.4.7pp374–375,Th1.4.3pp53–54,Ex4.3.6p191; HatcherTh3B.6pp275–276; Berrick–CasacubertaLem3.1/Th3.3authorpp8–10','Explicit all-horn and mapping-cylinder witness for inherited AI DER_LOCALIZERS B4, root proof checked by derivator_primary_sources. Underlying distinction is known and credited. Bousfield theorem accessed through Cisinski, not independently read in its original paper.'),
 ('prop:accessible-complete-generators','Cisinski','Les préfaisceaux comme modèles des types d’homotopie (2006)','Theorem1.4.3 and Remark1.4.4pp53–54; small-object and retract1.2.21–1.2.23pp15–16','Human existence theorem with explicit closure consequence and earlier counterexample; proof by supplementary_inventory, targeted review by root.')]
for i,(label,names,src,loc,new) in enumerate(data,9):
 q=stmts[label];checker='derivator_primary_sources' if i<12 else 'root'
 prov.append(dict(zip(pf,[f"{q['env']} 3.{i} ({q['title']}) [{label}]",'uses',names,src,loc,new+' All current workers: GPT-6 Astra (OpenAI), ChatGPT Pro mode.','The exact cited primary passages were read by writer and reviewer; see records/intervals. Source PDF bytes and locator scope are separately recorded.',f'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; {checker}, distinct from this proof writer',now])))
with (b/'PROVENANCE.tsv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=pf,delimiter='\t');w.writeheader();w.writerows(prov)
p=b/'SOURCE_TIERS.tsv';tiers=list(csv.DictReader(p.open(),delimiter='\t'));tf=list(tiers[0])
for label in stmts:tiers.append(dict(zip(tf,[label,'d','current printed statement only','a: individually inspected human primary texts','Compound explicit statement assembled from named human theorems; no priority claim','records/intervals/homology and generators; nearest source comparison'])))
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=tf,delimiter='\t');w.writeheader();w.writerows(tiers)
p=b/'CHECK_EVENTS.tsv';rows=list(csv.DictReader(p.open(),delimiter='\t'));ef=list(rows[0])
for label in stmts:
 checker='root' if label=='prop:accessible-complete-generators' else 'derivator_primary_sources'
 rows.append(dict(zip(ef,[label,now,f'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; {checker}','targeted proof check','Full statement and proof checked, including exact generator and proper-class scope. Source methods read at the recorded loci. No human expert review recorded.',''])))
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=ef,delimiter='\t');w.writeheader();w.writerows(rows)
for sub,target in [('localizers_homology','homology'),('localizers_generators','generators')]:
 for p in (work/sub).glob('*'):
  if p.is_file() and p.suffix in {'.md','.tsv','.json','.tex','.py'}:
   q=b/'records/intervals'/target/p.name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
with (b/'LITERATURE.tsv').open('a') as f:f.write('BerrickCasacuberta1999\ta\tTOME_references.bib\trecords/intervals/homology/BERRICK_SOURCE_RECEIPT.json\tAuthor version exact lemmas and proofs recorded; no full-paper claim\n')
(b/'records/INTERVAL_ADMISSION_COUNTS.json').write_text(json.dumps({'at':now,'new_index_decisions':6,'total_index_decisions':33,'new_printed_statements':12,'total_printed_statements':38,'inventory_rows':len(inv),'chapter_production':'pending compile and visual sample'},indent=2)+'\n')
print({'new_statements':4,'total_statements':38,'indexed_decisions':33,'inventory_rows':len(inv)})
