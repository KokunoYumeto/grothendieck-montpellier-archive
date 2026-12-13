from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1];r=B/'records'
A=r/'independent_assembly24';K=r/'independent_kan_blind25'
C=r/'independent_cutgroups24';F=r/'independent_cut_blind25'
def stage(t,op):
 root=r/(t+'25');root.mkdir(exist_ok=True)
 (root/('working_'+t+'.tex')).write_text(op)
 print(t,len(op),op.count(r'\begin{proof}'),op.count(r'\end{proof}'))
def change(s,x,y):
 assert s.count(x)==1,x
 return s.replace(x,y)
def anchor(x,addon):
 global s
 s=change(s,x,'\n'+addon.strip()+'\n\n'+x)
def load(k):return (K/(k+'.tex')).read_text()
s=(A/'assembly.tex').read_text()
s=change(s,r"""For each common
composite \(w=vu_i\), the maps \(F_v f_i\) in this group have
the same source \(F_w x\) and target.""",r"""In the fibre
over the target of the \(v\)'s take a common successor \(z\)
and maps \(h_v:F_vy\to z\), one for each term in the support.
For each common composite \(w=vu_i\), the maps \(h_v F_v f_i\)
in this group have the same source \(F_w x\) and target \(z\).""")
s=change(s,r"""Follow every
\(v\) by this same transport and vertical sum.""",r"""Follow each \(v\)
by its chosen \(h_v\), then by this same transport and vertical sum.""")
anchor(r'\subsection{Ordinary filtered colimits and Grothendieck constructions}',load('duplicate'))
anchor(r'\begin{theorem}[Cocycles transported by their coefficients]',load('loop'))
ac=change(load('acyclic'),r'formula over the field.',r'formula over the field \cite[Corollary~3B.7, p.~276]{Hatcher2002}.')
anchor(r'\subsection{The number of arrows and the size of a witness}',ac+'\n'+load('primitives'))
anchor(r'\begin{theorem}['+s.split(r'\begin{theorem}[')[-1].split('\n')[0],load('pairs'))
anchor(r'\endgroup',load('drift'))
stage('assembly',s)
p=r/'assembly25/KUNNETH.json'
p.write_text(json.dumps(dict(time=datetime.now(timezone.utc).isoformat(),checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_VI_B, root',source='Hatcher2002',url='https://pi.math.cornell.edu/~hatcher/AT/AT.pdf',sha256='bebb3032bf9021b956da3bd070eb6c67dc662cf849be9cdf6679f677560e5618',locator='Corollary 3B.7 printed p. 276, physical p. 285',applied_to='Cross product over F_p on realizations of simplicial sets with their CW structures, iterated on finite products.',inspected='Statement and context before incorporating the supplementary proof.'),indent=2))
s=(C/'cuts.tex').read_text()
s=change(s,r'For \(\CtA\), an orbit with finite strong support \(F\) gives the',r"""For \(\CtA\), consider an orbit whose point has least finite
strong support \(F\), with stabilizer exactly the pointwise
stabilizer of \(F\). It gives the""")
anchor(r'\endgroup',(F/'supplement.tex').read_text())
stage('cuts',s)

