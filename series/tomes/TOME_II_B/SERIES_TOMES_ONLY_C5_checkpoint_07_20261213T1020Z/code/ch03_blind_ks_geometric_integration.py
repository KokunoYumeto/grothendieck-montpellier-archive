#!/usr/bin/env python3
"""Integrate the frozen independent geometric proof; static checks only.
Run from anywhere. No sources are downloaded and no TeX build is invoked.
"""
from pathlib import Path
import hashlib, re, json, csv, difflib
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[1]
REC=ROOT/'records'
SRC=REC/'derivations/ch03_blind_ks_cover_spread_addendum.tex'
OUT=ROOT/'chapters/03_kuga_satake_geometric.tex'
PARENT=ROOT/'chapters/03_conditional_kuga_satake.tex'
BIB=ROOT/'TOME_references.bib'
sha=lambda x: hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
original=SRC.read_text()
assert sha(SRC.read_bytes())=='8928f981ec040cd585d5fd42dc45389568a01f42a58e3c78a2dd49f5ddd7e9b8'
source=original.split('\\maketitle',1)[1].split('\\begin{thebibliography}',1)[0].strip()
macros={'Q':r'\mathbb{Q}','C':r'\mathbb{C}','R':r'\mathbb{R}','Hdg':r'\mathrm{Hdg}','Cl':r'\operatorname{C}'}
macros.update({x:r'\operatorname{'+y+'}' for x,y in [('CH','CH'),('cl','cl'),('NS','NS'),('Alb','Alb'),('End','End'),('Hom','Hom'),('Hg','Hg'),('SO','SO'),('Hilb','Hilb'),('id','id'),('Span','span')]})
label_map={s:s.split(':',1)[0]+':ch03-ks-geometric-'+s.split(':',1)[1] for s in re.findall(r'\\label\{([^}]+)\}',source)}
bib_map={'Fulton':'CH03-FultonIntersectionCycleMap1998','Grothendieck':'BCE-FGA221','GrothendieckErratum':'BCE-FGA221Erratum','Kunnemann':'CH03-Kunnemann1993','RizovKS':'CH03-RizovKS2006','RizovModuli':'CH03-RizovModuli2006','Zarhin':'CH03-Zarhin1983'}
def core_transform(t):
 for old,new in label_map.items():
  t=t.replace('{'+old+'}','{'+new+'}')
 for old,new in bib_map.items():
  t=t.replace('{'+old+'}','{'+new+'}')
 t=re.sub(r'\\([A-Za-z]+)',lambda m:macros.get(m.group(1),m.group(0)),t)
 return t
body=core_transform(source)
# Exact editorial replacements tie imported representation statements to printed proofs.
replacements=[
('We use the following previously established representation-theoretic\nstatements, in their full-module forms. Their proofs are separate from\nthe geometric arguments here.',
 'The representation-theoretic inputs are Proposition~\\ref{prop:ch03-full-clifford-generation}\nand Theorems~\\ref{thm:ch03-ks-full-saturation} and~\\ref{thm:ch03-ks-full-form-isomorphism},\nin their full-module forms:'),
('This is the generic\nfull-Clifford realization theorem, whose circle-width argument is not\nrepeated here.',
 'This is Proposition~\\ref{prop:ch03-full-clifford-generation}; its\ncircle-width argument is in Lemma~\\ref{lem:ch03-ks-spin-width}.'),
('all admissible rational Hodge\nquadratic forms on', 'by Theorem~\\ref{thm:ch03-ks-full-form-isomorphism}, all admissible rational Hodge\nquadratic forms on'),
('The second statement has both a spin-multiplicity proof and an\ninvariant-Clifford proof.',
 'The saturation statement, Theorem~\\ref{thm:ch03-ks-full-saturation}, has both a\nspin-multiplicity proof and an invariant-Clifford proof.'),
('between the two inputs in the generic realization theorem.',
 'between the two inputs in Theorem~\\ref{conditional:ch03-kuga-satake-recovery}.'),
('generic realization theorem produce the fixed primitive tensor at',
 'full-Clifford realization of Proposition~\\ref{prop:ch03-full-clifford-generation}\nproduce the fixed primitive tensor at'),
('The generic full-Clifford\nrealization theorem therefore gives an actual cycle with the',
 'Proposition~\\ref{prop:ch03-full-clifford-generation} therefore gives an actual cycle with the'),
('The full-module form-independence theorem supplies a rational',
 'Theorem~\\ref{thm:ch03-ks-full-form-isomorphism} supplies a rational'),
('Full saturation gives a finite exact rational expression',
 'Theorem~\\ref{thm:ch03-ks-full-saturation} gives a finite exact rational expression'),
('The graded Clifford decomposition\ngives an inclusion',
 'The graded Clifford decomposition of\nProposition~\\ref{prop:ch03-ks-explicit-primitive-compression} gives an inclusion'),
]
for old,new in replacements:
 assert body.count(old)==1,(old,body.count(old))
 body=body.replace(old,new)
headings=[('Scope, conventions, and representation-theoretic inputs','scope'),('The inverse-Lefschetz surface-cover construction','surface-cover'),('A global full even-Clifford family and its fixed tensor','global-family'),('Proper Hilbert specialization and the Baire argument','hilbert-baire'),('Application to a polarized K3 component','k3-application'),('Picard jumps and every prescribed transcendental target','picard-jumps'),('Extent of the conclusion','extent')]
# Handle pre-existing lower headings before demoting top-level headings.
body=body.replace(r'\subsection*{Mechanism}',r'\paragraph{Proof mechanism.}')
body=re.sub(r'\\subsection\{([^}]+)\}',r'\\subsubsection*{\1}',body)
for title,suffix in headings:
 body=body.replace(r'\section{'+title+'}',r'\subsection{'+title+'}\n'+r'\label{subsec:ch03-ks-geometric-'+suffix+'}')
proof_names=['cover','constancy','hilbert-baire','generic-group','global-primitive']
assert body.count(r'\begin{proof}')==len(proof_names)
for name in proof_names:
 body=body.replace(r'\begin{proof}',r'\begin{proof}'+'\n'+r'\label{proof:ch03-ks-geometric-'+name+'}',1) if False else body
# Replace each proof opener once in document order.
it=iter(proof_names)
body=re.sub(r'\\begin\{proof\}',lambda m:m.group()+'\n'+r'\label{proof:ch03-ks-geometric-'+next(it)+'}',body)
assert body.count(r'\begin{corollary}')==1
body=body.replace(r'\begin{corollary}',r'\begin{corollary}[Every prescribed full target]'+'\n'+r'\label{cor:ch03-ks-geometric-every-prescribed-target}')
body=body.replace(r'\end{corollary}',r'''\end{corollary}

\begin{proof}
\label{proof:ch03-ks-geometric-every-prescribed-target}
Theorem~\ref{thm:ch03-ks-geometric-global-primitive} gives the full primitive
class at every point. Equations~\eqref{eq:ch03-ks-geometric-transc-extraction}
and~\eqref{eq:ch03-ks-geometric-pure-transc-cycle} extract its complete
transcendental class, including at a Picard-rank jump. The exact operations
in \eqref{eq:ch03-ks-geometric-saturation-expression}, equivalently
Corollary~\ref{cor:ch03-ks-saturated-cycle-targets}, implement all the
prescribed choices. The primitive class remains available from the same
specialization, with the right-multiplier and duality changes described above.
\end{proof}''')
body='% Geometric proofs integrated from the frozen independent addendum.\n'+body+'\n'
# The complete five source proof bodies are retained modulo macro expansion,
# label/citation resolution, and the one explicit theorem cross-reference.
proof_re=r'\\begin\{proof\}(.*?)\\end\{proof\}'
frozen_proofs=re.findall(proof_re,source,re.S)
prod_proofs=re.findall(proof_re,body,re.S)
comparison=[]
for name,old,new in zip(proof_names,frozen_proofs,prod_proofs):
 expected=core_transform(old)
 for a,b in replacements: expected=expected.replace(a,b)
 actual=re.sub(r'\n\\label\{proof:[^}]+\}', '',new, count=1)
 assert expected==actual, name
 comparison.append({'proof':name,'frozen_sha256':sha(old),'expected_transformed_sha256':sha(expected),'production_without_anchor_sha256':sha(actual),'exact_after_declared_editorial_transform':True})
assert len(prod_proofs)==6
before_parent=PARENT.read_text();before_bib=BIB.read_text()
assert not OUT.exists(), 'Do not overwrite a production integration without explicit review.'
input_line=r'\input{chapters/03_kuga_satake_geometric}'
assert input_line not in before_parent
anchor=r'\input{chapters/03_kuga_satake_saturation}'
assert before_parent.count(anchor)==1
new_parent=before_parent.replace(anchor,anchor+'\n'+input_line)
# Narrow bibliography merge; preserve every unrelated entry byte-for-byte.
new_bib=before_bib
new_fragment=(REC/'derivations/ch03_blind_ks_cover_spread_new_sources.bib').read_text()
fulton=re.search(r'(?ms)^@incollection\{CH03-FultonIntersectionCycleMap1998,.*?^\}',new_fragment).group()
assert 'CH03-FultonIntersectionCycleMap1998,' not in new_bib
new_bib+='\n\n'+fulton+'\n'
fh_pattern=r'(?ms)^@book\{CH03-FultonHarris1991,.*?^\}'
fh_old=re.search(fh_pattern,new_bib).group()
fh_new=re.sub(r'(?s) note=\{.*\}\n\}',r''' note={verified: Original book scan, printed pages 75--88, 294--296 and 298--312 opened in bounded full-text sections; selected pages visually inspected. Clifford conventions and models: equations (20.1)--(20.2), pp.301--302; Lemma 20.3, p.302; Lemma 20.7, p.304; Lemma 20.9, pp.304--305; equation (20.13), p.305; Proposition 20.15, pp.305--306; Lemma 20.16 and equation (20.18), p.306; Proposition 20.20, p.307. Proposition 20.28, pp.308--309, gives the spin covering, with the final connectedness step left as an exercise. Exterior representations: equation (6.2), p.77; Theorem 6.3(4), p.78, with its proof in Lemmas 6.22--6.23, pp.84--86; Pieri formulas (6.8)--(6.9), p.79. The odd-orthogonal exterior statement is Theorem 19.14, p.295, whose proof is left as an exercise; the chapter retains its short graded argument. General highest-weight classification remains a classical prerequisite. Publisher metadata independently matched.}
}''',fh_old)
assert fh_new!=fh_old
new_bib=new_bib.replace(fh_old,fh_new)
varesco=r'''@article{CH03-Varesco2023Similarities,
 author={Varesco, Mauro},
 title={Hodge similarities, algebraic classes, and Kuga--Satake varieties},
 journal={Mathematische Zeitschrift},
 year={2023}, volume={305}, pages={69},
 doi={10.1007/s00209-023-03390-8},
 note={verified: Published PDF pp.11--13 opened in full, including Proposition 3.1, Lemmas 3.2--3.5 and their proofs. The scope is rational Hodge similarities, their even-Clifford algebra isomorphisms and Kuga--Satake isogenies; no result for arbitrary nonsimilar rational forms is attributed to this source.}
}'''
assert 'CH03-Varesco2023Similarities,' not in new_bib
new_bib+='\n'+varesco+'\n'
# Static validation before any production mutation.
combined=new_parent+'\n'+(ROOT/'chapters/03_kuga_satake_saturation.tex').read_text()+'\n'+body
all_labels=re.findall(r'\\label\{([^}]+)\}',combined)
new_labels=re.findall(r'\\label\{([^}]+)\}',body)
assert len(new_labels)==len(set(new_labels))
assert all('ch03-ks-geometric-' in x for x in new_labels)
assert not [x for x in new_labels if all_labels.count(x)!=1]
refs=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',body)
assert not set(refs)-set(all_labels), set(refs)-set(all_labels)
keys=set(re.findall(r'^@\w+\{([^,]+),',new_bib,re.M))
cites=re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',body)
assert not {k for c in cites for k in c.split(',') if k not in keys}
assert not re.search(r'\\(?:'+ '|'.join(macros)+r')(?![A-Za-z])',body)
for env in ['enumerate','proposition','lemma','theorem','corollary','proof','equation']:
 assert body.count(r'\begin{'+env+'}')==body.count(r'\end{'+env+'}'),env
assert all(r'\label{proof:ch03-ks-geometric-'+x+'}' in body for x in proof_names)
OUT.write_text(body);PARENT.write_text(new_parent);BIB.write_text(new_bib)
# Concise independent deltas; consolidated inventories remain untouched.
with (REC/'CH03_BLIND_KS_GEOMETRIC_FORMAL_DELTA.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['label','kind','source_file','lines','proof_anchor','frozen_statement_sha256','production_body_sha256','preservation','status'])
 for m in re.finditer(r'\\begin\{(proposition|lemma|theorem|corollary)\}(.*?)\\end\{\1\}',body,re.S):
  kind,stmt=m.groups();label=re.search(r'\\label\{([^}]+)\}',stmt).group(1)
  suffix=label.split('ch03-ks-geometric-',1)[1]
  old_match=next((x for x in re.finditer(r'\\begin\{'+kind+r'\}(.*?)\\end\{'+kind+r'\}',source,re.S) if ('{'+next((k for k,v in label_map.items() if v==label),'NONEXISTENT')+'}') in x.group()),None)
  start=body.count('\n',0,m.start())+1;end=body.count('\n',0,m.end())+1
  w.writerow([label,kind,str(OUT.relative_to(ROOT)),f'{start}-{end}','proof:ch03-ks-geometric-'+suffix,sha(old_match.group()) if old_match else 'unlabeled frozen final corollary',sha(m.group()),'Five complete frozen proofs retained; final corollary receives explicit deduction proof','root reviewed frozen proof; production integration proposed'])
known=[
('inverse-lefschetz','CH03-Kunnemann1993','Algebraic inverse to L^(b-2) on H^2 of an abelian variety','Theorem 5.2, p.96','prop:ch03-ks-geometric-cover','records/CH03_BLIND_KS_PRIMARY_IMPORTS.json','Exact required inverse, rational normalization fixed in proof'),
('full-even-family','CH03-RizovKS2006;CH03-RizovModuli2006','Connected finite level/spin cover with full even Clifford polarized abelian scheme','KS2006: §2.1 eq.(4) p.5; §2.2 pp.5–6; §2.4 eq.(6) p.7; §2.5 pp.8–9; Remark2.5.6 p.11; Proposition2.5.9 p.12; paragraph before Lemma2.5.11 p.13. Moduli2006: Theorem6.1.2 pp.32–34; Example6.1.6 p.34; Theorem6.2.2 pp.35–36','subsec:ch03-ks-geometric-global-family','records/CH03_BLIND_KS_PRIMARY_IMPORTS.json','2006 author-preprint pagination; full C^+, not a half-spin factor; stack étale/coarse finite-surjective distinction retained'),
('proper-hilbert','BCE-FGA221;BCE-FGA221Erratum','Projective fixed-polynomial relative Hilbert schemes','Theorems3.1–3.2 pp.259–260; Lemma3.7 and Hilbert case pp.264–265; erratum p.302','thm:ch03-ks-geometric-hilbert-baire','records/CH03_BLIND_KS_COVER_SPREAD_ADDENDUM.json','Original primary PDF locators opened; proper specialization and multiplicities explicitly proved'),
('cycle-class-gysin','CH03-FultonIntersectionCycleMap1998','Compatibility of cycle class with regular-embedding refined pullback','Chapter19 Summary p.370; orientation convention §19.1 p.371','lem:ch03-ks-geometric-constancy','records/CH03_BLIND_KS_COVER_SPREAD_ADDENDUM.json','Only public two-page primary preview opened; full chapter proof not claimed opened'),
('zarhin-generic','CH03-Zarhin1983','Real/CM field dichotomy and exact real Hodge group','Theorem1.5.1 p.206; Theorem2.2.1 p.211','lem:ch03-ks-geometric-generic-group','records/CH03_BLIND_KS_PRIMARY_IMPORTS.json','Original article opened; full unitary theorem2.3.1 p.212 verified separately for saturation'),
('clifford-exterior','CH03-FultonHarris1991','Classical complex Clifford, spin and GL exterior representation inputs','Equations20.1–20.2 pp.301–302; Lemmas20.3,20.7,20.9,20.16; eq.20.13 p.305; Props20.15 pp.305–306 and20.20 p.307; eq.6.2 p.77; Thm6.3(4)p.78 proof84–86; Pieri6.8–6.9p.79; Thm19.14p.295','thm:ch03-ks-full-saturation;thm:ch03-ks-full-form-isomorphism','records/CH03_BLIND_KS_CLIFFORD_PRIMARY_LOCATORS.json','Theorem19.14 proof and final connectedness step of Proposition20.28 left as exercises; short full-graded proof retained'),
('hodge-similarities','CH03-Varesco2023Similarities','Comparison with Hodge similarities and corresponding even-Clifford isomorphisms','Published PDF pp.11–13, Proposition3.1 and Lemmas3.2–3.5 with proofs','thm:ch03-ks-full-form-isomorphism','parent source-opening report; parent comparison receipt forthcoming','Parent opened source; no independent opening claimed here; arbitrary nonsimilar forms not attributed to this source')]
with (REC/'CH03_BLIND_KS_GEOMETRIC_KNOWN_INPUT_DELTA.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['atom_suffix','bibliography_keys','statement','exact_primary_locator','targets','receipt','scope_limit']);w.writerows(known)
report=['# Geometric addendum: proof preservation comparison','',f'UTC integration: {datetime.now(timezone.utc).isoformat()}','',f'Frozen source SHA-256: `{sha(SRC.read_bytes())}`.','', 'The five complete original proof environments are reproduced exactly after the declared macro expansion, label and bibliography resolution, and explicit theorem-reference substitution. No mathematical step was removed. The final corollary receives a new short deduction proof. All non-proof construction paragraphs, including determinant descent, the fixed right multiplier, full-class projectors, primitive-to-transcendental extraction and exact target operations, are retained.','', '| Proof | Exact after declared editorial transformation |','|---|---|']
report += [f'| {x["proof"]} | yes |' for x in comparison]
report += ['', '## Editorial transformations','', '- Article preamble and manual bibliography removed; all source sections demoted to book subsections and internal headings to subsubsections.','- Standalone macros expanded, every new label namespaced, and every proof anchored.','- Generic realization, saturation, form isomorphism and primitive compression now cite exact current chapter labels.','- Source bibliography keys map to existing entries where available. Only the Fulton chapter preview and the explicitly requested Varesco entry are new.','- Existing chapter text is byte-identical after removing the single new input line; the saturation fragment was not changed by this program.','- No TeX build was run. Static label, reference, citation, environment and macro checks passed.','', '## Exact declared text substitutions','']
for a,b in replacements:report += ['```text',a,'=>',b,'```','']
(REC/'CH03_BLIND_KS_GEOMETRIC_PROOF_PRESERVATION.md').write_text('\n'.join(report)+'\n')
source_hashes={'Zarhin1983':'148ce5ce39388d213b4ed6b019e8d7783e21b898f0d164c3191df69a43d73689','RizovKS2006v1':'6b962d10d084a0b9756b5ca26371b7d2b123eb48c7716e9d6688c054e15faf9c','RizovModuli2006v2':'c3f4a828f17baf37575d47aea7ecf5dd3a5208bf62ee50c958565d9f66ad82ac','Kunnemann1993':'dafb9dfe1faa2e8de061a0ae0eaeb638be6c977a767e4f33e9c67d300fbf0cd3','GrothendieckHilbert':'abbf37780fdc514bebd2f1811bfc94e706e44fa8751402ce171510a3f1520968','GrothendieckErratum':'007990d289e767a54a273ca45e8491f0052f9f015820ddb451d1e2b2d0fe27f9','FultonChapter19Preview':'fe9edddedc53cdac2fa052371eab690e567bc3dd786d61660e2ac91840c7ac01','FultonHarris1991':'d49ed4712a5f0372507eab5c501a4db0be44ab9fe205afddb4340a0e65c54bad','Varesco2023_parent_opening':'8cf966deb077991a619629676a6ef3c50cf910646613da6400ecd943c2c738d7'}
receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'Post-freeze production integration only; no new candidate reconstruction or source proof modification','first_exposure_receipt':'records/CH03_BLIND_KS_GEOMETRIC_INTEGRATION_EXPOSURE.json','frozen_source':str(SRC.relative_to(ROOT)),'frozen_sha256':sha(SRC.read_bytes()),'production_fragment':str(OUT.relative_to(ROOT)),'production_sha256':sha(body),'parent_before_sha256':sha(before_parent),'parent_after_sha256':sha(new_parent),'parent_only_change':'input new geometric fragment after saturation','bib_before_sha256':sha(before_bib),'bib_after_sha256':sha(new_bib),'bibliography_added':['CH03-FultonIntersectionCycleMap1998','CH03-Varesco2023Similarities'],'bibliography_updated':['CH03-FultonHarris1991'],'bibliography_reused':bib_map,'label_mapping':label_map,'proof_comparison':comparison,'primary_source_sha256':source_hashes,'source_provenance_note':'All primary-source opening receipts predate integration except Varesco, whose bounded opening and SHA are supplied by parent; no independent Varesco opening claimed. No external PDF copied into deliverable.','checks':{'frozen_source_unchanged':True,'five_original_proofs_exact_after_declared_transform':True,'new_final_corollary_proof':True,'all_new_labels_unique_and_namespaced':True,'all_new_references_resolve':True,'all_new_citations_resolve':True,'environment_counts_balanced':True,'standalone_macros_expanded':True,'build_run':False},'new_label_count':len(new_labels),'new_proof_count':len(prod_proofs)}
(REC/'CH03_BLIND_KS_GEOMETRIC_INTEGRATION.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'fragment':str(OUT),'lines':len(body.splitlines()),'proofs':len(prod_proofs),'labels':len(new_labels),'checks':'passed; no build','frozen_sha256':sha(SRC.read_bytes())},indent=2))
