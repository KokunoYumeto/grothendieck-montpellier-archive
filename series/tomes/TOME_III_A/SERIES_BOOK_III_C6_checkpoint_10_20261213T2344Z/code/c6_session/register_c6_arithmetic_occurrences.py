from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,collections
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,r):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(r)
# Existing exact results: make catalogue coverage explicit without new proofs.
changes={
'chapters/01ap_full_duplication.tex':(r'\begin{proposition}[Arithmetic multiplication, with its exact exponent]',r'\begin{proposition}[Arithmetic multiplication, with its exact exponent; \href{https://kokunoyumeto.github.io/results-library/c/0101/index.html\#e-vol-i-a-tower-papers-prop-aq-arithmetic-multiplication-constant}{results library 101.21}]'),
'chapters/01l_joint_primary_residual.tex':(r'\begin{lemma}[A relative quotient from a normal factor]',r'\begin{lemma}[A relative quotient from a normal factor; \href{https://kokunoyumeto.github.io/results-library/c/0101/index.html\#e-vol-i-a-tower-papers-lem-aq-relative-normal-factor}{results library 101.51}]'),
'chapters/01e_cubic_magnus.tex':(r'{results library 101.74}]',r'{results library 101.74}; \href{https://kokunoyumeto.github.io/results-library/c/0152/3/index.html\#e-gt-after-h17-prop-cubic-magnus-eight}{results library 152.149}]')}
for rel,(x,y) in changes.items():
 p=A/rel;s=p.read_text();assert s.count(x)==1,rel;p.write_text(s.replace(x,y,1))
p=A/'chapters/01aa_cubic_comparison.tex';s=p.read_text();x=r'\begin{proposition}[The coefficient-two frame character]';assert s.count(x)==1
s=s.replace(x,r'\begin{proposition}[The coefficient-two frame character; \href{https://kokunoyumeto.github.io/results-library/c/0101/index.html\#e-vol-i-a-tower-papers-lem-aq-cubic-logarithmic-character}{results library 101.6}]',1)
i=s.index(r'\label{prop:aq-cubic-frame-character}');j=s.index(r'\end{proposition}',i)
s=s[:j]+r'''With \(\delta=1+2\omega\), logarithm is a topological isomorphism
\(\mathcal U\simeq4\delta\mathbb Z_2\), and
\[
 \tau(g)=\frac{\log T_{g,2}}{4\delta}\pmod2,
 \qquad T_{g,2}\equiv(1+4\tau(g))I\pmod8.
\]
This is a continuous \(G\)-invariant homomorphism on \(M\).
An element \(t\in\mathcal U\) with
\(\log t/(4\delta)\equiv1\pmod2\) topologically generates
\(\mathcal U\).
'''+s[j:]
j=s.index(r'\end{proof}',j)
s=s[:j]+r'''
For completeness, \(\operatorname{Tr}(a+b\omega)=2a-b\), whose
kernel is \(\delta\mathbb Z_2\). Logarithm and exponential are
inverse on \(1+4O\) and \(4O\); the equality
\(\log(t\bar t)=\log t+\overline{\log t}\) proves the stated
isomorphism. If \(\log t=4\delta r\), every exponential term
beyond the linear one lies in \(8O\), and \(\delta\equiv1\pmod{2O}\).
This proves the scalar reduction. The homomorphism calculation is
spelled out immediately below. The full conjugation calculation
\eqref{eq:c6-cm-conjugation} gives
\(T_{hgh^{-1}}=T_g^{\chi_{-3}(\lambda_h)}\); the sign is invisible
modulo two after logarithmic division. Thus \(\tau\) is
\(G\)-invariant. Finally an odd \(r\in\mathbb Z_2\) topologically
generates the additive group \(\mathbb Z_2\), proving the last clause.
'''+s[j:];p.write_text(s)
# Extract the already printed boundary proof into its own native lemma.
p=A/'chapters/01h_quadratic_arithmetic_restriction.tex';s=p.read_text()
a=s.index(r'Let \(A_f(s)\) be the abelianized Fox derivative');b=s.index(r'\paragraph{A direction outside cyclotomic inflation.}',a)
proof=s[a:b].rstrip();s=s[:a]+r'Lemma~\ref{lem:c6occ-boundary-parity} gives the required comparison'+'\n'+r'\(\rho_2(g)\equiv2m_3(g)\pmod4\) on all \(M\).'+'\n\n'+s[b:]
new=r'''\begin{lemma}[The boundary parity congruence;
\href{https://kokunoyumeto.github.io/results-library/c/0101/2/index.html\#e-vol-i-a-tower-papers-lem-aq-rho2-cubic-modfour}{results library 101.86}]
\label{lem:c6occ-boundary-parity}
For every \(g\in M\), with \(m_3(g)=[S^2T]f_g\) in the
fixed positive marking, the two-adic coordinates satisfy
\[
                    \rho_2(g)\equiv2m_3(g)\pmod4.
\]
\end{lemma}
\begin{proof}
\proofanchor{lem:c6occ-boundary-parity:proof}
'''+proof+'\n'+r'\end{proof}'+'\n\n'
i=s.index(r'\begin{theorem}[Every quadratic arithmetic target lifts');s=s[:i]+new+s[i:];p.write_text(s)
# Two complete elementary consequences of the actual structural interfaces.
rel='chapters/01as_arithmetic_structural_consequences.tex'
assert not (A/rel).exists()
(A/rel).write_text(r'''\section{Two structural consequences for arithmetic quotients}
\label{sec:c6occ-structural}

The following statements retain the actual affine image and the full
compact topology. Their proofs are elementary deductions from the
structural quotient already established; no new arithmetic-image theorem
is assumed.

\begin{proposition}[Commutators of the actual affine image;
\href{https://kokunoyumeto.github.io/results-library/c/0101/index.html\#e-vol-i-a-tower-papers-prop-aq-arithmetic-commutators}{results library 101.43}]
\label{prop:c6occ-affine-commutators}
Let
\[
 A=\{(u,t)\in\widehat{\mathbb Z}^{\times}\ltimes\widehat{\mathbb Z}:
 t\bmod2=\epsilon_8(u)\},\qquad
 (u,t)(v,s)=(uv,t+us),
\]
be the image of Theorem~\ref{thm:aq-arithmetic-affine-quotient}, and put
\(T=\{(1,2t):t\in\widehat{\mathbb Z}\}\). Then
\[
 \overline{[A,A]}=T,\qquad
 \overline{[A,T]}=\{(1,4t):t\in\widehat{\mathbb Z}\}.
\]
Every finite odd-prime-power quotient of \(A\) is abelian.
Every profinite quotient of nilpotency class at most two has derived group of
order at most two; in particular this holds for every finite
class-two two-group quotient.
\end{proposition}
\begin{proof}
\proofanchor{prop:c6occ-affine-commutators:proof}
The quotient \(A/T\simeq\widehat{\mathbb Z}^{\times}\) is abelian.
Take the unit \(u\) whose two-adic component is \(3\) and every
odd component is \(1\). Then \(\epsilon_8(u)=1\), so
\(a=(u,1)\in A\), and \(c=(-1,0)\in A\).
The inverse formula \((u,t)^{-1}=(u^{-1},-u^{-1}t)\) gives
\[
                         [a,c]=(1,2).
\]
The closure of the subgroup generated by \(2\) is
\(2\widehat{\mathbb Z}\), which proves the first equality.
Conjugating a translation \(2t\) by \((u,r)\) multiplies it by
\(u\). Hence every commutator with \(T\) has coordinate
\(2(u-1)t\in4\widehat{\mathbb Z}\). Conversely, the commutator
of \(c\) with translation \(2\) is translation \(-4\), whose
closed span is \(4\widehat{\mathbb Z}\). This proves the second equality.
In a finite odd-prime-power quotient, the order-two element \(c\)
becomes trivial. Since it inverts \(T\), the image of \(T\)
has exponent dividing two and is therefore trivial in that quotient.
It follows that the quotient is abelian. A class-two quotient kills
\([A,T]\); its derived group is consequently a quotient of
\(2\widehat{\mathbb Z}/4\widehat{\mathbb Z}\simeq C_2\).
\end{proof}

\begin{lemma}[Gluing continuous characters;
\href{https://kokunoyumeto.github.io/results-library/c/0101/index.html\#e-vol-i-a-tower-papers-lem-aq-character-gluing}{results library 101.53}]
\label{lem:c6occ-character-gluing}
Let \(G=NH\) be profinite, with \(N\) closed and normal and
\(H\) closed; put \(K=N\cap H\). Let \(V\) be a finite abelian
group with trivial action. A continuous invariant character
\(\psi:N\to V\) and a continuous character \(\eta:H\to V\)
extend to a continuous character of \(G\) if and only if
\(\psi|_K=\eta|_K\). The extension is unique and equals
\[
                         \chi(nh)=\psi(n)+\eta(h).
\]
\end{lemma}
\begin{proof}
\proofanchor{lem:c6occ-character-gluing:proof}
Necessity follows by restriction. Assume the equality on \(K\).
If \(nh=n'h'\), then \(k=n'^{-1}n=h'h^{-1}\in K\), and
\[
 \psi(n)+\eta(h)=\psi(n')+\psi(k)+\eta(h)
                         =\psi(n')+\eta(h').
\]
This proves well-definedness. The identity
\((n_1h_1)(n_2h_2)=n_1(h_1n_2h_1^{-1})h_1h_2\), together
with invariance of \(\psi\), proves additivity. The pullback to
\(N\times H\) is the continuous function
\((n,h)\mapsto\psi(n)+\eta(h)\). Multiplication is a continuous
compact-to-Hausdorff surjection and hence a quotient map; the
function therefore descends continuously. Its restrictions determine
it uniquely because \(G=NH\). No continuous section is required.
\end{proof}
''')
p=A/'TOME_BODY.tex';s=p.read_text();n=r'\input{chapters/02_relation_IV_outer_reduction.tex}';assert s.count(n)==1;p.write_text(s.replace(n,r'\input{'+rel+'}\n'+n))
# Definition-based check of the only new finite computation.
code=A/'code/c6_affine_commutator_control.py'
code.write_text('''from math import gcd
import json
from pathlib import Path
out=[]
for m in [8,16,24,32,40,56]:
 def mul(a,b):return ((a[0]*b[0])%m,(a[1]+a[0]*b[1])%m)
 def inv(a):
  u=pow(a[0],-1,m);return(u,(-u*a[1])%m)
 def comm(a,b):return mul(mul(mul(a,b),inv(a)),inv(b))
 c=(m-1,0)
 for u in range(m):
  if gcd(u,m)!=1:continue
  assert comm((u,1),c)==(1,2)
  for t in range(m):assert comm((u,1),(1,2*t%m))==(1,(2*(u-1)*t)%m)
 assert comm(c,(1,2))==(1,(-4)%m)
 # Adverse control: replacing the derived translation 2 by 1 fails.
 assert comm((3 if gcd(3,m)==1 else 7,1),c)!=(1,1)
 out.append({'modulus':m,'status':'PASS','wrong_translation_rejected':True})
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\\n')
print(json.dumps(out))
''')
import subprocess
subprocess.run(['python',str(code)],check=True)
native={
'A-bf736cbf740d721a05b6':('prop:c6dup-arithmetic','101.21','chapters/01ap_full_duplication.tex'),
'A-99fa9ab392fe11ab3ae3':('lem:aq-normal-factor-relative-quotient','101.51','chapters/01l_joint_primary_residual.tex'),
'A-b303aeaaffd8560ffdf5':('prop:aq-cubic-magnus-eight','152.149','chapters/01e_cubic_magnus.tex'),
'A-26e73f94ae0cc563c8f3':('prop:aq-cubic-frame-character','101.6','chapters/01aa_cubic_comparison.tex'),
'A-3ddb23ae4a862c035ea7':('lem:c6occ-boundary-parity','101.86','chapters/01h_quadratic_arithmetic_restriction.tex'),
'A-e6779de3c06c2164c6c6':('prop:c6occ-affine-commutators','101.43',rel),
'A-bd04b52fce937d8d733e':('lem:c6occ-character-gluing','101.53',rel)}
ih,inv=load('INVENTORY.tsv');by={r['row_id']:r for r in inv};raw={r['row_id']:r['source_statement'] for r in inv};eh,ev=load('CHECK_EVENTS.tsv');labels=[v[0] for v in native.values()];stm={}
for rid,(label,num,fn) in native.items():
 assert not by[rid]['status']
 text=(A/fn).read_text();ms=[m.group() for m in re.finditer(r'\\begin\{(lemma|proposition|theorem|corollary)\}.*?\\end\{\1\}',text,re.S) if r'\label{'+label+'}' in m.group()];assert len(ms)==1;stm[label]=ms[0]
def event(cid,actor,scope):
 e=dict(statement_id='; '.join(labels),date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type='targeted proof check',outcome='PASS: seven whole arithmetic occurrences covered at exact scope',scope=scope,record='records/work_in_progress/C6_remaining_arithmetic_occurrences.md; '+rel+'; code/c6_session/'+Path(__file__).name,check_id=cid);assert not any(x['check_id']==cid for x in ev);ev.append(e);return e
new=[event('C6-A-ARITHMETIC-SEVEN-SOURCE','inspect_attachments','All ten literal source cells were read and compared with current canonical statements and whole relevant proofs. For these seven, all-integer arithmetic multiplication, the topological normal-factor lemma and cubic Magnus theorem are exact existing coverage; boundary parity is already proved in the quadratic theorem; logarithmic generator/invariance, actual affine commutators and general character gluing are complete elementary assemblies printed in the514-line note. No fresh separate main proof or new human reading is claimed. The other three targets remain outside this decision.'),event('C6-A-ARITHMETIC-SEVEN-ROOT','root','Root read the entire514-line note, all seven literal statements, exact canonical theorem headers, full normal-factor proof, whole coefficient-two frame proof and homomorphism paragraph, and the complete boundary calculation. Re-derived log/trace kernel and odd-generator criterion; used the already accepted actual conjugation law for G-invariance. Recomputed the affine inverse/commutator formulas from the group law and ran the six-modulus definition-based program including wrong-translation rejection. Re-derived general character descent and compact quotient continuity. Three exact occurrences reuse accepted whole proofs and their original checks without new independence. Boundary proof is moved intact out of the larger proof, avoiding duplication; no source_statement changes.')]
for rid,(label,num,fn) in native.items():
 row=by[rid];base=next((r for r in inv if r['printed_label']==label and r['status']),None)
 if base:
  for k in ['credited_to','origin','formal_or_ai_check','human_expert_review','publication_boundary']:row[k]=base[k]
 row.update(statement=stm[label],printed_label=label,status='known, cited' if label=='prop:c6dup-arithmetic' else 'proved',place='Chapter1; '+fn+'; '+r'\pageref{'+label+'}; pending CP07 build.',reason='Every native clause is explicitly present and proved; existing results are reused once and elementary additional clauses are now printed.',statement_faithfulness='Whole literal native statement read; source_statement unchanged. No general uniform Magnus bound or gentle-frame coordinate identification inferred.',processing_state='Whole occurrence integrated at scheduled CP07 source cutoff.')
 if not base:row.update(credited_to='Received arithmetic-quotient statement and proof; existing actual affine/Schreier interfaces; current source-aware and root checks.',origin='Elementary full-scope deduction from accepted structural interfaces.',formal_or_ai_check='Two source-aware mathematical checks. No independent main-theorem procedure newly claimed.',human_expert_review='No human expert manuscript review claimed.',publication_boundary='Exactly the stated elementary lemma/proposition; no stronger relative-kernel vanishing.')
 c=json.loads(row['checks']);arr=c.setdefault('this_run',[])
 if base:
  bc=json.loads(base['checks']).get('this_run',[]);seen={x.get('check_id') for x in arr};arr.extend(x for x in bc if x.get('check_id') not in seen)
 arr.extend(new);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
for row in inv:
 if row['row_id'] not in native and row['printed_label'] in stm:
  row['statement']=stm[row['printed_label']];c=json.loads(row['checks']);c.setdefault('this_run',[]).extend(new);row['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
assert all(by[r]['source_statement']==v for r,v in raw.items())
save('INVENTORY.tsv',ih,inv);save('CHECK_EVENTS.tsv',eh,ev)
lh,links=load('LIBRARY_LINKS.tsv')
for rid,(label,num,fn) in native.items():assert not any(x['eid']==by[rid]['source_id'] for x in links);links.append(dict(eid=by[rid]['source_id'],library_number=num,tome='TOME_III_A',label=label,theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lh,links)
th,tiers=load('HUMAN_ACCESS_TIERS.tsv');ph,prov=load('PROVENANCE.tsv')
for label in labels:
 if not any(r['statement_id']==label for r in tiers):tiers.append(dict(statement_id=label,tier='d',scope='Complete elementary deduction from accepted structural interfaces; no new human whole-proof or priority claim.',evidence=rel+'; CHECK_EVENTS.tsv',recorded_at=now))
 prov.append(dict(statement=label,role='Exact whole-occurrence coverage and elementary assembly',names='Received arithmetic-quotient authors; human inputs at existing canonical locators; inspect_attachments and root',sources='C5AArithmeticQuotient2026; existing canonical arithmetic/affine/Magnus proofs',locators='Native complete statements101.6/21/43/51/53/86 and152.149; precise existing labels in INVENTORY',new_and_whose='Three exact existing-result bindings, one extraction of an already printed proof, and complete logarithmic/affine/general-gluing elementary consequences. No independent procedure or human reading newly inferred.',read='Root read complete514-line comparison and exact relevant canonical passages. Source worker scopes and existing deep-proof checks preserved.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',th,tiers);save('PROVENANCE.tsv',ph,prov)
msg='\n## Seven arithmetic occurrences integrated — '+now+'\n\nSix native statements are proved and one arithmetic multiplication occurrence is known/cited. Exact duplicate occurrences share their existing stronger statements; the boundary congruence proof is extracted intact, and full logarithmic-generator, actual affine-commutator and general compact character-gluing clauses are printed. No native source cell changes and no new independent-procedure count. Cubic tame theorem and gentle parity remain under separate checking; gentle harmonic frame normalization remains unresolved.\n'
for p in [B/'PROGRESS_LEDGER.md',A/'NEW_FINDINGS.md',A/'REPORT.md']:
 with p.open('a') as f:f.write(msg)
with (A/'DECISIVE_STEPS.md').open('a') as f:f.write(r'''

## C6: exact elementary arithmetic occurrences

For the actual parity-restricted affine image, \([(u,1),(-1,0)]=(1,2)\) gives the full closed derived translation group. Conjugation of translations gives precisely \(4\widehat{\mathbb Z}\) at the next commutator, so class-two quotients have derived order at most two; inversion by the order-two element kills the derived image in odd-prime-power quotients. The definition-based finite control rejects the wrong translation one. Character gluing uses agreement on the actual intersection and compact quotient continuity, with no chosen section. The logarithmic generator criterion uses the full trace-zero lattice and an odd coefficient, while G-invariance uses the actual conjugation law. The pre-existing boundary Fox calculation is now printed once as its own native lemma.
''')
shutil.copy2(__file__,A/'code/c6_session'/Path(__file__).name)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(ev),'links':len(links),'tiers':len(tiers),'provenance':len(prov)},indent=2))
