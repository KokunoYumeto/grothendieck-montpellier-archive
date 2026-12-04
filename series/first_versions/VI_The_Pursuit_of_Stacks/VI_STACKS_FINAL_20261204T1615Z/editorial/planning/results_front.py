from pathlib import Path
import csv,re,collections
w=Path('work');e=w/'editorial'
def rows(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def output(p,h,rs):
 with p.open('w') as f:
  d=csv.DictWriter(f,h,delimiter='\t',lineterminator='\n',extrasaction='ignore');d.writeheader();d.writerows(rs)
def tx(t):
 return ''.join({'&':r'\&','%':r'\%','#':r'\#','_':r'\_','{':r'\{','}':r'\}','$':r'\$','^':r'\textasciicircum{}','~':r'\textasciitilde{}','\\':r'\textbackslash{}'}.get(v,v) for v in t)
def math_prose(t):
 # Translate the source register's plain-text mathematical notation for print.
 replacements={
 'V**/V':r'V^{**}/V','L_{2r+1}φκV=0':r'L_{2r+1}\varphi\kappa V=0','L_{2r}φκV=E^r(V)':r'L_{2r}\varphi\kappa V=E^r(V)',
 'wᵀC⁻¹v':r'w^{T}C^{-1}v','1+t+⋯+t^{k−1}':r'1+t+\cdots+t^{k-1}','T_k':r'T_k','S^k':r'S^k','A_{k−1}':r'A_{k-1}','t^m':r't^m','F₂^I':r'\mathbb F_2^I',
 'H^q=0':r'H^q=0','(q+1)max_i N_i':r'(q+1)\max_i N_i','(Sʷ)^{n+1}/(diag Sʷ+N(Sʷ)^{n+1})':r'(S^w)^{n+1}/(\operatorname{diag} S^w+N(S^w)^{n+1})',
 '2pm+(2p−2)p^{i+1}M':r'2pm+(2p-2)p^{i+1}M','I/I^[2]':r'I/I^{[2]}','L_p':r'L_p','H_(p)':r'H_{(p)}','β_i':r'\beta_i',
 'c_m=A^[2^m−1]c₀':r'c_m=A^{[2^m-1]}c_0','c_m':r'c_m','i=2^m':r'i=2^m','S⁺=(t)_pd':r'S^+=(t)_{\rm pd}','ξ_k=binom(k,i)ξ':r'\xi_k=\binom{k}{i}\xi',
 'S²∨S⁴':r'S^2\vee S^4','H₄(BM;ℚ)≠0':r'H_4(BM;\mathbb Q)\ne0','A₁⊕A₁':r'A_1\oplus A_1','S²':r'S^2','CP²':r'\mathbb{CP}^2','2|U|−|E(U)|≥log(1+5|U|)':r'2|U|-|E(U)|\ge\log(1+5|U|)'
 }
 parts=re.split('('+'|'.join(map(re.escape,sorted(replacements,key=len,reverse=True)))+')',t)
 return ''.join('$'+replacements[x]+'$' if x in replacements else tx(x) for x in parts)
a=e/'result-sources' 
rs=rows(e/'RESULTS_CITED_algebra.tsv')+rows(a/'RESULTS_136.tsv')+rows(a/'RESULTS_COLIMITS_root.tsv')+rows(e/'volume-supplements/rows.tsv')
h='id statement status paper identifier theorem section key_step'.split()
output(w/'RESULTS_CITED.tsv',h,rs)
labs={r['id']:r['proof_label'] for p in (e/'RESULT_LABELS_algebra.tsv',a/'PROOF_LOCATORS_136.tsv',a/'PROOFS_COLIMITS_root.tsv') for r in rows(p)}
for r in rows(e/'volume-supplements/rows.tsv'):labs[r['id']]='proof:'+r['id']
groups=collections.defaultdict(list)
for r in rs:
 k=r['id']
 if k.startswith('E:DOSSIER_EGA_SGA:'):continue
 cat=('Linearization and representation of homotopy types' if ('linearization' in k or 'COTE1348' in k) else 'Finite categorical models' if ('SMALLMONOIDS' in k or 'CP2' in k) else 'Divided powers and de Rham theories' if k.startswith('E:SMALL_CATEGORIES_AS_MODELS:') else 'Presentability ranks' if k.startswith('E:RESEARCH_SA23:') else 'Total asphericity and exact colimits')
 slot=next((i for i,(_,_,lab) in enumerate(groups[cat]) if lab==labs[k]),None)
 val=(r['statement'],r['status'],labs[k])
 if slot is None:groups[cat].append(val)
 elif len(r['statement'])>len(groups[cat][slot][0]):groups[cat][slot]=val
groups['Other recent comparisons']=[
 ('Weak localizers can fail relative comma tests, gluing or colimit closure in different combinations. Four constructions distinguish the hypotheses.','unrefereed posting; proof checked','proof:weakloc-A'),
 ('Forward gluing gives strong saturation for a weak fundamental localizer; with filtered-colimit closure it recovers a fundamental localizer.','unrefereed posting; proof checked','proof:weakloc-B'),
 ('The implication in XVI, Corollary 7.7.2 holds without accessibility. Forward gluing and filtered-colimit closure are separately necessary in general; sequential closure does not suffice.','unrefereed posting; counterexamples checked','proof:weakloc-C'),
 ('Every countable homotopy type occurs as the shape of an open in the classifying topos of elementary topoi; the whole topos is contractible and its quasicompact opens realize exactly the finite homotopy types.','Hora, unrefereed posting; proof examined','proof:hora-shape'),
 ('Bar nerves commute with the finite-product comparisons for a group sheaf, and stackification gives its torsors.','Lecca and Velasco, unrefereed posting; discrete-group case checked','proof:cohesive-loops'),
 ('The isomorphism locus of a dependent product along the indicated monomorphism is the universal quantification of the original locus.','Sun, unrefereed posting; proof checked under the stated existence assumptions','proof:sun-loci'),
 ('For a finite monoid, bounded integral homology of its classifying space, finite CW type and finite-dimensional CW type coincide.','unrefereed posting; argument examined','proof:alg-bounded-integral'),
 ('Bounded mod-p homology of a finite monoid constrains the p-part of its universal group; a finite-group-to-space test supplies the prime-local obstruction.','unrefereed posting; argument examined','proof:alg-bounded-monoid'),
 ('For an acyclic category modelling a space with nonzero homology in degree n, at least n+1 objects are required: a nondegenerate simplex visits distinct objects.','Carcacía Campos, preprint; dimension bound independently checked','proof:alg-cp2-32'),
 ('The written globular comparison claims the homotopy hypothesis in the specified coherator framework via elementary expansions. The announced formal check has narrower scope.','OpenAI preprint; proof and formalization scopes distinguished','proof:alg-globular-expansions')]
if (e/'planning/front-context.tsv').exists():
 groups['Results in the wider field']= [(x['statement'],x['standing'],x['proof_label']) for x in rows(e/'planning/front-context.tsv')]
out=[r'\chapter*{New findings}\label{sec:new-findings}',r'\addcontentsline{toc}{chapter}{New findings}',r'Each page reference locates the proof, calculation or source discussion named in its entry. A paper and its collected version share an entry when they share a proof. The full statements and their numbering are in the indicated sections.']
for cat,ls in groups.items():
 out += [r'\subsection*{'+cat+'}',r'\begin{itemize}[leftmargin=1.25em]']
 for statement,st,lab in ls:
  short=st.rstrip('.')
  if short.startswith('proved under the stated hypotheses; proof checked in this edition'):short='proved under the stated hypotheses'
  clause=(statement.rstrip('.') if cat=='Results in the wider field' else math_prose(statement.rstrip('.')))+'.'
  out += [r'\item '+clause+' '+r'\textit{'+tx(short[0].upper()+short[1:])+r'.} Page~\pageref{'+lab+'}.']
 out+=[r'\end{itemize}']
(e/'planning/findings.tex').write_text('\n'.join(out)+'\n')
print(len(rs),'registered results;',sum(map(len,groups.values())),'front matter entries')
