from pathlib import Path
import csv,json,hashlib,datetime,re,shutil
R=Path(__file__).resolve().parents[1]; D=R/'records/C2_INTEGRATION'; now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def copy_receipt(src,dst,files):
 dst.mkdir(exist_ok=True)
 for n,h in files.items():
  expected=h if isinstance(h,str) else h['sha256']; assert sha(src/n)==expected,(n,sha(src/n),expected);shutil.copy2(src/n,dst/n)
 return {n:sha(dst/n) for n in files}
def events(path,rows):
 with path.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_a'
A=Path('/tmp/series_book_i_c2/fresh_diagrams_abd'); ar=json.loads((A/'CONTROL_RECEIPT.json').read_text()); saved=copy_receipt(A,D/'DIAGRAMS_ABD',ar['files_sha256']);shutil.copy2(A/'CONTROL_RECEIPT.json',D/'DIAGRAMS_ABD/CONTROL_RECEIPT.json')
adj=list(csv.DictReader((R/'records/ADJUDICATIONS.tsv').open(),delimiter='\t'))
s=(A/'ABD_BOOK.tex').read_text(); original=s
assert s.count('\\paragraph{Proof provenance.}')==1
s=s.split('\\paragraph{Proof provenance.}')[0]
s=s.replace('\\begin{maintheorem}','\\begin{theorem}').replace('\\end{maintheorem}','\\end{theorem}')
macros=r'''\begingroup
\def\A{\mathcal A}\def\B{\mathcal B}\def\C{\mathcal C}\def\T{\mathcal T}
\def\Z{\mathbf Z}\def\Ab{\mathrm{Ab}}\def\Mod{\operatorname{Mod}}
\def\Hom{\operatorname{Hom}}\def\Ext{\operatorname{Ext}}\def\RHom{\operatorname{RHom}}
\def\Rlim{\operatorname{Rlim}}\def\Cone{\operatorname{Cone}}\def\Tot{\operatorname{Tot}}\def\id{\mathrm{id}}
'''
heading='\\section{Equivariant modules and the two ordinary diagram comparisons}'
s=s.replace(heading,heading+'\n'+r'\emph{Methods: canonical adjunction mates, simplicial resolutions, split towers of product totals, relative injective cogeneration and presentable derived categories.}'+'\n',1)
(R/'chapters/08_diagrams.tex').write_text(macros+s+'\n\\endgroup\n')
manifest=[]; bindings=[]
for x in ar['scope_rows']:
 rows=[r for r in adj if r['cluster']=='diagrams current: '+x['source_label']];assert len(rows)==1,x
 assert re.search(r'\\label\{'+re.escape(x['book_label'])+r'\}',s)
 manifest.append([x['book_label'],'08_diagrams.tex',[rows[0]['cluster']],[rows[0]['row_id']]])
 bindings.append({'actual_row_id':rows[0]['row_id'],'worker_scope_id':x['scope_id'],'actual_cluster':rows[0]['cluster'],'printed_label':x['book_label'],'scope_origin':x['evidence_origin'],'historical_proof_sha256':sha(R/rows[0]['proof_record']),'historical_comparison_sha256':sha(R/rows[0]['comparison_record'])})
(D/'UNIT_MANIFEST_DIAGRAMS_ABD.json').write_text(json.dumps(manifest,indent=2)+'\n')
(D/'DIAGRAMS_ABD_EXACT_BINDINGS.json').write_text(json.dumps({'at':now,'bindings':bindings,'note':'Four worker E prefixes corrected by exact preserved adjudication cluster to actual PAPER:54e9 IDs; no identity guessed from title.'},indent=2)+'\n')
ev=[]
for lab in ['theorem-coinduction','theorem-ordinary','theorem-images']:
 ev.append(dict(statement_id='fresh-abd-'+lab,date='2026-12-11T05:52:31.144952+00:00',who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_diagrams_abd',type='sealed statement-only reconstruction',outcome='PASS exact current main statement including unbounded scope',evidence='records/C2_INTEGRATION/DIAGRAMS_ABD/FINAL.md; records/C2_INTEGRATION/DIAGRAMS_ABD/SOURCE_LEDGER.md',independence='Fresh isolated INITIAL to source audit to FINAL; mixed theorem C is an explicitly accepted dependency.'))
ev.append(dict(statement_id='fresh-abd-theorem-images',date=json.loads((D/'DIAGRAMS_ABD_DISTINCT_REVIEW.receipt.json').read_text())['completed_utc'],who=who,type='distinct source-aware full A/B/D review and separately authored sign controls',outcome='PASS full three-main scope; 5324 finite sign controls passed',evidence='records/C2_INTEGRATION/DIAGRAMS_ABD_DISTINCT_REVIEW.md; records/C2_INTEGRATION/DIAGRAMS_DISTINCT_SIGN_CONTROLS.json',independence='Separate source-aware check, not another blind reconstruction; finite controls only verify the tested sign identities.'))
ev.append(dict(statement_id='fresh-abd-theorem-mixed',date=ar['completed_utc'],who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_diagrams_abd',type='post-FINAL full exact target comparison and 22-scope derivative',outcome='PASS all 22 preserved scopes; all valid distinct methods retained',evidence='records/C2_INTEGRATION/DIAGRAMS_ABD/TARGET_COMPARISON.md; records/C2_INTEGRATION/DIAGRAMS_ABD/CONTROL_RECEIPT.json',independence='Full current C and target-only helpers are source-aware preservation; no expansion of fresh A/B/D independence.'))
events(D/'DIAGRAMS_ABD_CHECK_EVENTS.tsv',ev)
# Keep the complete frozen PD package and both proof methods.
P=Path('/tmp/series_book_i_c2/fresh_pd_pointfree_finite'); pr=json.loads((P/'DELIVERY_RECEIPT.json').read_text()); ps=copy_receipt(P,D/'PD_POINTFREE',pr['files']);shutil.copy2(P/'DELIVERY_RECEIPT.json',D/'PD_POINTFREE/DELIVERY_RECEIPT.json')
t=(P/'pd_pointfree_finite_extension.tex').read_text();original_pd=t
# Consolidate the repeated formal main statement with the exact existing finite theorem.
t,n=re.subn(r'\\begin\{theorem\}\[Point-free finite detection\].*?\\end\{theorem\}',r'The following two arguments prove Theorem~\\ref{c2pdaux:finite} on an arbitrary Grothendieck topos.',t,count=1,flags=re.S);assert n==1
t=t.replace('thm:c2pdpf:finite','c2pdaux:finite')
t=t.replace('\\section{Finite detection in an arbitrary Grothendieck topos}','\\section{Two point-free proofs of finite detection}')
t=t.replace('This is an accepted dependency of the present\npoint-free extension, with its full arbitrary-topos scope.','This is Theorem~\\ref{c2pd:absolute-topos}, with its full arbitrary-topos scope.')
t=t.replace('Neither accepted dependency is silently replaced by a\nNoetherian or enough-points version.','Both inputs have the hypotheses just stated.')
t=t.replace('accepted absolute comparison','absolute comparison').replace('accepted point-free comparison','point-free comparison').replace('accepted ordinary-ring finite-detection','ordinary-ring finite-detection')
t=t.replace('This method was checked in the target after the independent FINAL was\nsealed.  It is distinct from the transfer proof in\nSubsection~\\ref{subsec:c2pdpf:transfer} and is retained in full.','We first use a finite filtration on a truncated ordinary ring.')
t=t.replace('This is the proof reconstructed and sealed before any target-proof\nexposure.  The ordinary-ring finite-detection theorem and the\nabsolute point-free comparison are its two accepted mathematical\ndependencies.','This second proof uses ordinary-ring finite detection and the absolute point-free comparison.')
t=t.replace('\\subsection{The target\'s additional discrepancy test}','\\subsection{The discrepancy test in the truncated ring}')
t=t.replace('The direct method also gives a useful stronger formulation from the\ntarget.  It is preserved as an additional result; it was not part\nof the sealed independent statement-only task.','The direct method also gives the following stronger formulation.')
t=t.replace('\\subsection{Primary-source and verification limits}','\\subsection{Primary sources}')
t=t.replace('The general human-primary references used for the independent\ntransfer proof are:','The transfer proof uses the following primary references:')
end='The ordinary-ring finite-detection theorem and the absolute point-free\ncomparison remain explicit accepted dependencies of the transfer\nproof.'
if end in t:t=t[:t.index(end)]
(R/'chapters/08_pd_pointfree_finite.tex').write_text(t)
(D/'UNIT_MANIFEST_PD_FINITE.json').write_text((D/'PD_FINITE_STAGED_UNIT_MAP.json').read_text())
prev=(R/'chapters/08_pd_finite.tex').read_text();prev=prev.replace('The independently reconstructed ordinary proof used a second way to identify\nthe truncated graded ring. We retain that method explicitly.','A second argument identifies the truncated graded ring directly.');(R/'chapters/08_pd_finite.tex').write_text(prev)
events(D/'PD_POINTFREE_CHECK_EVENTS.tsv',[
 dict(statement_id='c2pdaux:finite',date='2026-12-11T05:57:05.266021+00:00',who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_q27_full',type='sealed fresh point-free extension',outcome='PASS full arbitrary-topos finite detection',evidence='records/C2_INTEGRATION/PD_POINTFREE/FINAL.md; records/C2_INTEGRATION/PD_POINTFREE/FINAL.seal.json; records/C2_INTEGRATION/PD_POINTFREE/SOURCE_AUDIT.md',independence='Fresh topic; ordinary finite detection and absolute point-free graded theorem are explicitly accepted dependencies.'),
 dict(statement_id='c2pdaux:finite',date=json.loads((D/'PD_POINTFREE_DISTINCT_REVIEW.receipt.json').read_text())['completed_utc'],who=who,type='distinct source-aware full mathematical review',outcome='PASS exact point-free extension',evidence='records/C2_INTEGRATION/PD_POINTFREE_DISTINCT_REVIEW.md; records/C2_INTEGRATION/PD_POINTFREE_DISTINCT_REVIEW.receipt.json',independence='Separate text review, not a second blind reconstruction.'),
 dict(statement_id='c2pdaux:finite',date=pr['delivered_utc'],who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/fresh_q27_full',type='post-FINAL exact target comparison and complete two-method derivative',outcome='PASS current finite theorem and additional discrepancy test',evidence='records/C2_INTEGRATION/PD_POINTFREE/POST_FINAL_COMPARISON.md; records/C2_INTEGRATION/PD_POINTFREE/DELIVERY_RECEIPT.json',independence='Direct target method and discrepancy test checked only after FINAL; no new sharpness or absolute-theorem independent credit.')])
# Wire sections and bibliography without changing historical ledgers.
p=R/'TOME.tex';s=p.read_text();s=s.replace('\\input{chapters/08_pd_auxiliaries.tex}','\\input{chapters/08_pd_auxiliaries.tex}\n\\input{chapters/08_pd_finite.tex}\n\\input{chapters/08_pd_pointfree_finite.tex}\n\\input{chapters/08_diagrams.tex}');p.write_text(s)
p=R/'TOME_BIBLIOGRAPHY.tex';s=p.read_text();addition=''
if '\\bibitem{LurieHA}' not in s:addition+=r'''\bibitem{LurieHA} Jacob Lurie, \emph{Higher Algebra}, 18 September 2017, Propositions 1.3.5.21 and 1.4.4.1, Warning 1.3.5.22. \url{https://www.math.ias.edu/~lurie/papers/HA.pdf}.
'''
if '\\bibitem{LurieHTT}' not in s:addition+=r'''\bibitem{LurieHTT} Jacob Lurie, \emph{Higher Topos Theory}, Annals of Mathematics Studies 170, Princeton University Press, 2009, Corollary 5.5.2.9(2), p.~466. \url{https://www.math.ias.edu/~lurie/papers/HTT.pdf}.
'''
s=s.replace('\\end{thebibliography}',addition+'\\end{thebibliography}');p.write_text(s)
receipt={'at':now,'diagrams_22_exact_bindings':bindings,'new_inherited_occurrences':26,'new_units':24,'pd_independent_scope':'point-free extension only, with explicit ordinary/absolute dependencies','diagrams_independent_scope':'A/B/D, not newly independent C or target-only helpers','retained_frozen_files':{'diagrams':saved,'pd':ps},'editorial_changes':['maintheorem normalized to book theorem environment','local diagram macro group','chapter methods line','production-only chronology moved out of printed prose and retained in frozen originals','duplicate PD formal statement consolidated into c2pdaux:finite; all proof text retained'],'build_status':'Pending actual whole-tome LuaLaTeX build','chapter_hashes':{n:sha(R/'chapters'/n) for n in ['08_diagrams.tex','08_pd_finite.tex','08_pd_pointfree_finite.tex']}}
(D/'DIAGRAMS_PD_INTEGRATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({'at':now,'new_occurrences':26,'new_units':24,'chapter_hashes':receipt['chapter_hashes']}))
