from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/strict_answer'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
f=R/'05_hopf_projection.tex';body=f.read_text().replace('Give a convex polygon','Give a strictly convex polygon').replace('An inverse up to homotopy sends','An inverse up to homotopy over the original base sends')
dest=B/'chapters/strict_hopf_projection.tex'
assert not dest.exists()
assert sha(H/'independent_product_review/01_independent.tex')=='0ae869449109b395daee4b95c56f1c9fb8d477d41782d8382654af6e581c9d25'
inv,prov,tiers,events=[rows(B/name) for name in ['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv']]
assert len(inv)==4863 and len(tiers)==165
ms=list(re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S));assert len(ms)==5
spec=[
 ('FQH',r'The central projection realizes the Hopf map. Inserting a central arrow into a bounding chain fixes the integral orientation.'),
 ('FQHC',r'Every component over the five-element base carries a sphere projecting by a Hopf generator. It is a homotopy retract if the degree-two class dies on that component.'),
 ('C',r'Counting unary derivations bounds each free hom set by \(5\cdot10^{|A|+|B|}\); every vertical endomorphism has zero central coordinate.'),
 ('FSCH',r'For both sphere monoids the free-adjoint comparison kills every homotopy group from degree three on. Its target has zero third homotopy group.'),
 ('FSCH',r'Each ordinary free total splits up to homotopy as a three-sphere times a loop space. Only the sphere factor is needed to describe the projection to the base.')]
human={
 'F':('Fiedorowicz','Fiedorowicz2002','Lemma pp. 33–34, rectangular band with identity.'),
 'S':('Sweeney','Sweeney2025vOne','Definition 2.3 p. 4, Example 8.2 pp. 13–14.'),
 'H':('Hatcher','Hatcher2002','Theorem 3.2 p. 195; Theorems 4.5 p. 346, 4.32 p. 366; Examples 4.45 pp. 377–378 and 4.51 p. 380; Theorem 4.57 pp. 393–394 and 402.'),
 'Q':('Quillen','Quillen1973','Theorem B and corollary pp. 96–97 for the central comparison.'),
 'C':('Clarke;Scherer;Zeilberger','ClarkeSchererZeilberger2026','Version 3, §§1.2, 1.5, 1.7 pp. 9–10, 14 and 18; Theorem 1.17 pp. 20–21.')}
r='records/strict_answer/HOPF_COMPARISON.md'
status=[];notes=[];leads=[];labels={}
def event(label,kind,msg,who=WHO,time=NOW):
 events.append(dict(statement_id=label,date=time,who=who,type=kind,outcome=msg,original_statement_id=label))
for n,m in enumerate(ms,29):
 env,title,label,stmt=m.groups();labels[n]=label
 h,scope=spec[n-29];names,sources,loci=['; '.join(v) for v in zip(*(human[k] for k in h))]
 check=WHO+' '+NOW+' targeted proof check. '+scope+' Earlier alternative arguments, timings and limits: '+r+'.'
 inv.append(dict(row_id='B-PRINTED-CH4-'+str(n),source='printed statement',source_id=label,kind=env,statement=stmt.strip(),place='Chapter 4, A Hopf map in every total over the rectangular band',printed_label=label,status='proved',checks=check,credited_to='ours; inputs: '+names+'; comparison with attached literature, public and prepared papers, web, Hexagon: '+r+'; no matching proof located.',reason=scope,processing_state='mathematics admitted; production tracked separately',source_title=title,printed_components=label))
 credit=scope+' '+BASE+'blind_hopf, geometric construction and exposition; '+WHO+', verification and integration. '
 if n in [29,30,32]:credit+=BASE+'free_fibre_cocycle and '+BASE+'editorial_galois, central method and kernel test; '+BASE+'hopf_witness_independent, independent route with free total and universal group.'
 if n==33:credit+=BASE+'free_products_check, separate proof before comparison.'
 st=env.capitalize()+' 4.'+str(n)+' ['+label+']'
 prov.append(dict(statement=st,role='uses',names=names,sources=sources,locators=loci,new_and_whose=credit,read='Statement-level sources and reading limits: '+r+'.',checked_by=WHO,checked_at=NOW))
 tiers.append(dict(printed_label=label,tier='d',scope=title,human_inputs_access='a: see '+r,basis=scope,search_record=r))
 event(label,'targeted proof check',scope+' See '+r+'.')
 status.append(label+'|o|'+scope)
 notes.append('- '+st+' — proved. '+scope+' '+loci)
 leads.append(scope.rstrip('.')+r' (proved, \ref{'+label+r'}, p.~\pageref{'+label+'}).')
for n,reason in [(29,'Alternate sign, direct universal group proof and Hopf lift. No independent claim about the specific insertion chain.'),(30,'From the supplied numerical data, two-connectivity input and the free property. Independent proof through Hurewicz, not a second discovery of the table or polygon.')]:
 event(labels[n],'independent re-proof',reason+' See records/independent_witness_review/extension.md.',BASE+'hopf_witness_independent','2026-12-10T09:24:04Z')
event(labels[33],'independent re-proof','The two product identifications and their maps over the base. The connectivity input and comparison over the base are required for the full statement. See records/independent_product_review/01_independent.tex.',BASE+'free_products_check','2026-12-10T09:50:21.596956892Z')
s=B/'code/build_statement_status.py';v=s.read_text();marker='\n"""\n\ndef read(path):';assert marker in v
v=v.replace('The rectangular-band equivalence remains undecided.', 'The rectangular-band comparison fails in degree three by Corollary 4.32.').replace('the total is not contractible by Theorem 4.26.', 'the total is not contractible by Theorem 4.26 and the kernel in degree three is infinite cyclic by Corollary 4.32.').replace('Theorem 4.26 excludes weak contractibility over the rectangular band.', 'Theorem 4.26 excludes weak contractibility over the rectangular band. Corollary 4.33 gives its product description.')
updates={s:v.replace(marker,'\n'+'\n'.join(status)+marker,1),dest:body}
def edit(p,a,b):
 t=updates.get(p) or p.read_text()
 assert t.count(a)==1,a
 updates[p]=t.replace(a,b,1)
t=B/'TOME.tex'
edit(t,r'\input{chapters/strict_bifibration_answer}',r'''\input{chapters/strict_bifibration_answer}
\input{chapters/strict_hopf_projection}''')
edit(t,r'\noindent\textit{Strict bifibrations.}',r'\noindent\textit{Strict bifibrations.}'+'\n'+'\n\n'.join(leads)+'\n')
edit(t,'nonzero third homology. On the sphere monoids','a three-sphere as a homotopy retract. On the sphere monoids')
edit(t,'cokernel in degree three zero.',r'''cokernel in degree three zero. Over both sphere monoids the kernel
in degree three is infinite cyclic by
Corollary~\ref{cor:strict-free-comparison}.''')
e=B/'chapters/strict_paths.tex'
edit(e,'''finite monoids the uniqueness of those factorizations closes a cycle
which cannot bound. The path system, whose total is contractible,
therefore admits no such representative.''',r'''finite monoids the uniqueness of those factorizations produces a
three-sphere whose projection generates the third homotopy group.
The path system has contractible total and therefore admits no such
representative.''')
edit(e,'''The resulting three-cycle has period one whenever the class in
degree two vanishes.''',r'''The cycle has period one when the degree-two class vanishes;
realizing the changes of diagonal gives a lift of the Hopf map.''')
edit(B/'chapters/free_adjoint_homotopy_fibre.tex','The homotopy fibre of the ordinary free-adjoint comparison','The homotopy fibre of the free-adjoint comparison')
edit(B/'chapters/free_bifibration_two_connectivity.tex',r'Theorem~\ref{thm:rectangular-no-bifibration} therefore applies.',r'''Theorem~\ref{thm:rectangular-no-bifibration} therefore applies.
Corollary~\ref{cor:strict-free-comparison} computes the whole kernel
in degree three.''')
edit(B/'chapters/free_bifibration.tex','the homology condition.',r'''the homology condition. The obstruction in
Theorem~\ref{thm:rectangular-no-bifibration} below does.''')
for p,a in updates.items():p.write_text(a)
for n,a in zip(['INVENTORY.tsv','PROVENANCE.tsv','SOURCE_TIERS.tsv','CHECK_EVENTS.tsv'],[inv,prov,tiers,events]):save(B/n,a)
with (B/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Projection of the forced sphere — '+NOW+'\n\n'+'\n\n'.join(notes)+'\n')
js(R/'HOPF_RECEIPT.json',dict(at=NOW,who=WHO,numbered=len(tiers),labels=labels,original_changes={},whole_chapter=False,whole_tome=False,sha256=sha(dest)))
print(NOW,len(inv),len(tiers))

