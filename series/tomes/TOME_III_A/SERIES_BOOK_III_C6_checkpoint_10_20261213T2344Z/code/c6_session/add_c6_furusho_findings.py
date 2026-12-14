from pathlib import Path
from datetime import datetime,timezone
import csv
B=Path('SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
items=[
('DEPENDENCY','err:furusho-dependency-list','p.103, sentence introducing the five specialized derivative identities',r'The sentence lists \((I),(II),(III),(K_2)\) as the dependencies for equations(6)–(14).','misdescribed proof dependency',r'Theorem3.1 p102 and Lemmas4.1,4.2,4.5 pp105–107 explicitly use IV. This verifies the actual proof dependency; it does not disprove another implication from I,II,III,K2.',r'Replace III by IV in this description of the printed proof.','Theorem3.1 is not refuted by this dependency-description correction.'),
('EQUALITY','err:furusho-kn-equality','p.104, Lemma3.3, last displayed chain',r'The display concatenates \(\varphi_n(y^{\Psi_m})\varphi_n(f)\) and \(y^{\Psi_n+\Psi_m}f\) without an equality sign.','missing equality sign',r'Under the displayed K-relations and the stated additivity, \(\varphi_n(y^{\Psi_m})\varphi_n(f)=y^{\Psi_m}y^{\Psi_n}f=y^{\Psi_n+\Psi_m}f\).',r'Insert the equality sign; the full corrected chain is printed in the appendix.','The corrected chain retains Lemma3.3 under its stated additivity and domain inputs; this check does not independently prove those earlier inputs.'),
('FOX8','err:furusho-fox-eight','p.106, Lemma4.3, equation(8), with definition(1) p102',r'For \(q=\Psi_2^{(0)},P=f_+\), the second x-derivative summand is printed \(P_X^\iota 2x\).','incorrect universal Fox calculation in the stated proof',r'The defining expansion gives \(D_x(x^2)=1+x\) and preserves the left factor \(y^{2q}\). The formal commutator \(P=[X,Y],q=0\) yields nonzero discrepancy \((1-x^2yx^{-2})(1-x)\), but fails GT two-cycle, so is not an actual GT counterexample.',r'\(D_xf=y^{2q}\{P_W^\iota(1-xyx^{-1})+P_X^\iota(1+x)\}\).','Equation(9) agrees. The corrected identity holds on the actual domain. The printed identity would require an additional vanishing not established by its direct calculation; no conditional GT lemma or Theorem3.1 is declared false.'),
('FOX10','err:furusho-fox-ten','p.107, Lemma4.4, equation(10), with relation(2) p102',r'The second summand is printed \(y^{-q}P_X^\iota 2x\).','incorrect universal Fox calculation in the stated proof',r'Differentiation of \(y^qP^\iota=P(1,x,y)\) gives the common left factor \(y^q\) and \(1+x\). Its discrepancy is \(y^{-q}\Delta_q\), with the same \(\Delta_q\) as equation(8). Formal controls test the derivative, not GT or K2 membership.',r'\(P_X(1,x,y)=y^q\{P_W^\iota(1-xyx^{-1})+P_X^\iota(1+x)\}\).','Equation(11) agrees. The shared discrepancy cancels in one subsequent substitution; no refutation of Theorem3.1 or actual GT witness is claimed.'),
('FOX14','err:furusho-fox-fourteen','p.107, Lemma4.5, equation(14)',r'The last term in \(P_Y=P\{P_W^\theta X^{-1}W^{-1}Y^{-1}+P_X^\theta\}\) has a plus sign.','sign error in the universal Fox consequence',r'Differentiate \(P\theta(P)=1\): \(D_Y\theta(P)=-P_W^\theta X^{-1}W^{-1}Y^{-1}+P_X^\theta\). The formal word \(P=[X,Y]\) satisfies the two-factor identity and has discrepancy \(2(X-P)\ne0\). It is not asserted to be GT. The canonical01e already repairs this sign.',r'\(P_Y=P\{P_W^\theta X^{-1}W^{-1}Y^{-1}-P_X^\theta\}\).','Equations(12),(13) agree; canonical eq:aq-cubic-fox-correction already uses the repair. This is an existing checked repair newly registered, not a new native result or a claimed false GT theorem.')]
fh,fs=load('SOURCE_FINDINGS.tsv');eh,es=load('CHECK_EVENTS.tsv');labels=[x[1] for x in items];mathlabels=labels[2:]
def ev(cid,actor,typ,outcome,which,scope,record):
 assert not any(e['check_id']==cid for e in es)
 es.append(dict(statement_id='; '.join(which),date=now,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid))
ev('C6-A-FURUSHO-SOURCE','cubic_independent','targeted proof check','PASS: five bounded primary passages with exact limits',labels,r'The worker received the suspected passages, then read and visually inspected primary pp102–107. Universal noncommutative Fox formulas were derived from the source expansion; formal witnesses and their failure of GT/K2 hypotheses were established. Equations9,11,12,13 agree. The actual dependency trace covers01e,01w,01y,01af,01an and the pending odd-Anderson note. The p107(14) repair already exists canonically; no new native decision or original-Anderson proof reading is claimed.','records/work_in_progress/C6_Furusho_Fox_source_findings.tex; chapters/99_source_findings.tex')
ev('C6-A-FURUSHO-ROOT','root','targeted proof check','PASS: complete note, primary symbols, exact repairs and limitations',labels,r'Root read all350 lines of the new note, the complete control program, primary text pp97–108, and actually viewed the original pages103,104,106,107. The three derivative formulas were independently recalculated from product/inverse/substitution rules. The two-factor formal witness and source hypotheses were kept distinct. Root read the existing01e sign repair and the bounded current dependency trace. The source claims of direct calculation require the displayed corrections; no actual GT counterexample or false Theorem3.1 is alleged.','records/work_in_progress/C6_Furusho_Fox_source_findings.tex; chapters/01e_cubic_magnus.tex; chapters/99_source_findings.tex')
ev('C6-A-FURUSHO-CONTROLS','root','computation or formal certificate','PASS: root rerun of definition-based free-group-ring controls',mathlabels,r'1098 fundamental identities,11244 chain-derivative identities,2811 involution-product identities and561 formal-cocycle derivative identities passed. Explicit nonzero printed-minus-corrected discrepancies are retained, together with the witness failure of the GT two-cycle. Arbitrary test words are not falsely said to satisfy K2.','code/c6_furusho_fox_controls.py; code/c6_furusho_fox_controls.json')
for key,label,locator,claim,kind,evidence,corrected,unaffected in items:
 fid='C6-A-FURUSHO-'+key;assert not any(r['finding_id']==fid for r in fs)
 fs.append(dict(finding_id=fid,source='Furusho; C5AFurusho2003',version='Author PDF, Mathematical Research Letters10(2003),97–108; SHA256 c47accf0da1808237ba329b3ee6dffa1d98b522b9418451b2eb55937064f4673',locator=locator,source_claim=claim,kind=kind,evidence=evidence,corrected_statement=corrected,unaffected_results=unaffected,check_events='C6-A-FURUSHO-SOURCE; C6-A-FURUSHO-ROOT'+('; C6-A-FURUSHO-CONTROLS' if label in mathlabels else ''),check_scope='Two source-aware same-model checks, with actual primary-page viewing; bounded formal controls rerun by root for the derivative findings. No human expert review. Full proof and propagation limits: '+label+' in chapters/99_source_findings.tex.'))
save('SOURCE_FINDINGS.tsv',fh,fs);save('CHECK_EVENTS.tsv',eh,es)
tex=r'''

\section*{Furusho: proof dependencies and noncommutative derivatives}

The inspected primary version is the author PDF of
\cite{C5AFurusho2003}, printed pp.~102--107. The following five
findings have two source-aware checks by GPT-6 Astra (OpenAI),
ChatGPT Pro mode, including direct inspection of the printed pages.
The derivative controls were also rerun by the principal worker.
No human expert review is claimed. These are bounded corrections
of the displayed arguments; none supplies an actual GT counterexample
or declares Theorem~3.1 false.

\paragraph{The dependency list.}\label{err:furusho-dependency-list}
The sentence on p.~103 introducing the five specialized derivatives
lists \((I),(II),(III),(K_2)\). In the actual proof, Theorem~3.1
on p.~102 and Lemmas~4.1, 4.2 and 4.5 on pp.~105--107 use
\((IV)\). Thus \((III)\) must be replaced by \((IV)\) in that
description of the proof dependencies. This is a misdescription of
the printed argument. It does not show that the listed formulas could
not follow from \((I),(II),(III),(K_2)\) by a different argument.

\paragraph{An omitted equality.}\label{err:furusho-kn-equality}
The last display in Lemma~3.3, p.~104, concatenates two successive
expressions without an equality sign. Under the \(K\)-relations and
the exponent additivity used in that proof, the correct chain is
\[
\begin{aligned}
 \varphi_{nm}(f)&=\varphi_n(\varphi_m(f))
  =\varphi_n(y^{\Psi_m}f)\\
 &=\varphi_n(y^{\Psi_m})\varphi_n(f)
  =y^{\Psi_m}y^{\Psi_n}f
  =y^{\Psi_n+\Psi_m}f
  =y^{\Psi_{nm}}f.
\end{aligned}
\]
Here \(\varphi_n(y)=y\). The correction inserts the missing equality;
it does not independently reprove the earlier additivity assertion.

\paragraph{The exact derivative convention.}
The source's equations (6)--(7), p.~106, define derivatives by
\[
 w-1=D_xw(x-1)+D_yw(y-1),\qquad
 P-1=P_W(W-1)+P_X(X-1)+P_Y(Y-1).
\]
These identities fix every factor order. They imply
\[
 D_j(uv)=D_j(u)+uD_j(v),\qquad
 D_j(u^{-1})=-u^{-1}D_j(u).
\]
Substituting the fundamental expansions of the arguments into that
of \(P\) gives the chain rule, with the substituted derivative on
the left of the derivative of its argument. These rules hold for
free words and pass continuously to the completed group algebra.
Put
\[
 q=\Psi_2^{(0)}(\sigma),\quad P=f_+,\quad A=xyx^{-1},\qquad
 \iota=(A,x^2,y).
\]
A superscript \(\iota\) denotes this substitution only. Directly,
\[
 D_xA=1-A,\quad D_yA=x,\qquad D_x(x^2)=1+x,
 \quad D_y(x^2)=0.
\]
Consequently, for every profinite exponent \(a\),
\[
\begin{aligned}
 D_x(y^aP^\iota)&=y^a\{P_W^\iota(1-A)+P_X^\iota(1+x)\},\\
 D_y(y^aP^\iota)&=\frac{y^a-1}{y-1}
                    +y^a\{P_W^\iota x+P_Y^\iota\}.
\end{aligned}
\]
The quotient in this display is the continuous geometric sum, not a
localization of the group ring.

\paragraph{Equation (8).}\label{err:furusho-fox-eight}
Lemma~4.3, p.~106, assumes \(\sigma=(\lambda,f)\in\widehat{GT}\)
and defines \(P\) by \(f=y^{2q}P^\iota\). The printed second
summand of the \(x\)-derivative is \(P_X^\iota 2x\). The actual
consequence of the definition is
\[
 D_xf=y^{2q}\{P_W^\iota(1-A)+P_X^\iota(1+x)\}.
\]
Both the left factor \(y^{2q}\) and the geometric sum \(1+x\)
are required. The corresponding \(y\)-derivative agrees with the
source's equation (9).

\paragraph{Equation (10).}\label{err:furusho-fox-ten}
Lemma~4.4, p.~107, additionally assumes \((K_2)\), expressed by
\(y^qP^\iota=P(1,x,y)\). Its derivative is
\[
 P_X(1,x,y)=y^q\{P_W^\iota(1-A)+P_X^\iota(1+x)\}.
\]
The printed second summand is instead \(y^{-q}P_X^\iota 2x\).
The \(y\)-derivative agrees with equation (11). To state exactly
what these findings establish, put
\[
 \Delta_q=y^{2q}P_X^\iota(1+x)-P_X^\iota2x.
\]
The corrected-minus-printed differences in (8) and (10) are
\(\Delta_q\) and \(y^{-q}\Delta_q\), respectively. The printed
formulas would therefore require the additional vanishing of this
quantity on their GT domains; the cited direct calculation does not
establish it. There is also a concrete limit to the downstream effect:
the shared discrepancy cancels when the two printed formulas are
combined in one later substitution. The correct shortcut follows
directly from (1)--(2):
\[
 f=y^qP(1,x,y),\qquad D_xf=y^qP_X(1,x,y).
\]
Thus these two findings do not by themselves refute Theorem~3.1.

\paragraph{Equation (14).}\label{err:furusho-fox-fourteen}
Under relation \((IV)\), Lemma~4.1 gives
\(P\theta(P)=1\), where
\[
 \theta(W)=Z_*=X^{-1}W^{-1}Y^{-1},\qquad
 \theta(X)=Y,\qquad\theta(Y)=X.
\]
This substitution is an involution. Its first argument has derivatives
\(-X^{-1}W^{-1},-X^{-1},-Z_*\). Differentiating the two-factor
identity gives the three exact noncommutative identities
\[
\begin{aligned}
 P_W&=P P_W^\theta X^{-1}W^{-1},\\
 P_X&=P\{P_W^\theta X^{-1}-P_Y^\theta\},\\
 P_Y&=P\{P_W^\theta Z_*-P_X^\theta\}.
\end{aligned}
\]
The first two agree with the source's (12)--(13), whereas its (14),
p.~107, has a plus sign before the last derivative. The minus sign
is forced by
\(D_Y\theta(P)=-P_W^\theta Z_*+P_X^\theta\) and
\(0=P_Y+P D_Y\theta(P)\). If both signs held for a given \(P\),
then \(2P P_X^\theta=0\), hence \(P_X=0\), because multiplication
by two is injective, \(P\) is a unit, and \(\theta\) is an
automorphism. No actual GT parameter with \(P_X\ne0\) is asserted
here. The correction concerns the claimed universal calculation.

\paragraph{Formal controls and their hypotheses.}
Take \(P=[X,Y]\), \(q=0\), and \(f=P^\iota=[x^2,y]\).
Both are commutators and \(P\theta(P)=1\). With
\(C=1-x^2yx^{-2}\), the true derivative is \(C(1+x)\), whereas
the printed (8) gives \(2Cx\). Their difference is
\[
 C(1-x)=1-x-x^2yx^{-2}+x^2yx^{-1}\ne0.
\]
For (14), one has
\[
 P_W=0,\qquad P_X=1-XYX^{-1},\qquad P_Y=X-P,
 \qquad P P_X^\theta=P-X.
\]
The wrong sign gives discrepancy \(2(X-P)\ne0\). Residual
finiteness separates each finite word support in a finite quotient,
so these discrepancies remain nonzero in the completed integral ring.
But
\[
 f(x,y)f(y,x)=x^2yx^{-2}yx y^{-2}x^{-1}\ne1,
 \qquad P^\iota=[x^2,y]\ne[x,y]=P(1,x,y).
\]
The witness fails the GT two-cycle and \((K_2)\). It is a test of
the formal derivative calculations, not a counterexample to a
conditional GT statement. Definition-based finite controls verify
1,098 fundamental identities, 11,244 chain derivatives, 2,811
involution-product derivatives and 561 corrected formal-cocycle
derivatives; they retain these failed-sign controls explicitly.

\paragraph{Effect on the present arguments.}
Equation~\eqref{eq:aq-cubic-fox-correction} already prints and proves
the repaired sign in (14), with its own formal test. This is an existing
checked repair newly registered here. The odd-companion proof uses that
corrected differentiation and direct \(y\)-derivatives; it does not
import (8) or (10). The signed harmonic argument uses the nonabelian
identities (3)--(4) of Lemmas~4.1--4.2, with \((IV)\) retained.
Lemma~\ref{lem:c6obs-arithmetic-exponent} derives its own derivatives
and generator transport from the earlier Alexander and arithmetic
interfaces. These bounded dependencies remain valid. This account does
not certify every use of Furusho elsewhere or claim that his original
Anderson input has been reproved.
'''
p=A/'chapters/99_source_findings.tex';s=p.read_text();assert 'err:furusho-fox-eight' not in s;p.write_text(s+tex)
lh,lit=load('LITERATURE.tsv')
for r in lit:
 if r['identifier']=='C5AFurusho2003':r['verification']+=' C6 root read complete primary text pp97–108 and viewed pp103,104,106,107; cubic_independent read/viewed102–107. Five bounded corrections are in SOURCE_FINDINGS and the appendix. Formal controls do not establish actual GT counterexamples. Existing canonical(14) repair is newly registered; original Anderson proof remains unread.'
save('LITERATURE.tsv',lh,lit)
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\nFurusho primary findings registered '+now+': five bounded dependency/typesetting/Fox-calculation findings, two source-aware checks and a root rerun of exact formal controls. Existing01e repair newly bound, no new native decision or movement. The paused initialCP05 build produced no installedPDF; the restarted capture will include45findings after the separate NS/Ihara convention repair.\n')
print({'at':now,'findings':len(fs),'checks':len(es),'added':5})
