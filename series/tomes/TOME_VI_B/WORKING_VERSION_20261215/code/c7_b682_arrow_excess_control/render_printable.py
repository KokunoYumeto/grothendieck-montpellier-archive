#!/usr/bin/env python3
"""Render the complete B682 proof and two disclosed post-comparison alternatives."""
from pathlib import Path
import re

T=Path(__file__).resolve().parents[2]
src=(T/'work_notes/c7_b682_complete_statement_first_proof.md').read_text()

def section(n):
    start=src.index(f'## {n}.')
    end=src.find(f'## {n+1}.',start)
    return src[start:end if end>=0 else len(src)].split('\n',1)[1].strip()

def subsection(n):
    start=src.index(f'### {n}.')
    body=src.index('\n',start)+1
    m=re.search(r'^#{2,3} ',src[body:],re.M)
    end=body+m.start() if m else len(src)
    return src[body:end].strip()

eqprefix='eq:finmon-acyclic-eight-'

def tex(s):
    replacements={
      'Section 3.1':r'Lemma~\ref{lem:finmon-acyclic-eight-small-corners}',
      'Section 3.3':'the clique-gluing construction',
      'By Section 3,':r'By Lemma~\ref{lem:finmon-acyclic-eight-small-corners} and the unique-arrow natural transformations,',
      'The small-excess lemma':r'Lemma~\ref{lem:finmon-acyclic-eight-small-excess}',
      'the small-excess lemma':r'Lemma~\ref{lem:finmon-acyclic-eight-small-excess}',
      'Section 7':'the residual budget table',
      'the end of finmon_linear_augmentation_small_middle.tex':r'the intersection consequence in Section~\ref{sec:finmon-linear-augmentation-small-middle}',
      'the exact proved intersection conclusion at the end of finmon_linear_augmentation_small_middle.tex':r'the intersection consequence in Section~\ref{sec:finmon-linear-augmentation-small-middle}',
      'Proposition finmon-thirteen-chain-cups':r'Proposition~\ref{prop:finmon-thirteen-chain-cups}',
      'Proposition finmon-four-triangle-leaf-fifteen':r'Proposition~\ref{prop:finmon-four-triangle-leaf-fifteen}',
      'Lemma fin-rank':r'Lemma~\ref{lem:fin-rank}',
      'The arbitrary-partition lemma':r'Lemma~\ref{lem:finmon-arbitrary-object-partition-cups}',
      'the arbitrary-partition lemma':r'Lemma~\ref{lem:finmon-arbitrary-object-partition-cups}',
      'the unconditional order-nine act theorem':r'Lemma~\ref{lem:finmon-nine-element-act-cups}',
      'the unconditional eleven-arrow corollary':r'Corollary~\ref{cor:finmon-triangular-eleven-cups}',
      'the eleven-arrow corollary':r'Corollary~\ref{cor:finmon-triangular-eleven-cups}',
      'The unconditional diamond theorem':r'Proposition~\ref{prop:finmon-four-diamond-fifteen}',
      'the whole diamond theorem':r'Proposition~\ref{prop:finmon-four-diamond-fifteen}',
      'The proved projective-coinvariant bar comparison':r'The actual projective-coinvariant bar comparison of Lemma~\ref{lem:finmon-act-cone-tor}',
      'the printed one-object Rees/projective-coinvariant theorem':r'Lemma~\ref{lem:finmon-projective-coinvariants-minimal-column} and its opposite',
      'The actual Rees coordinates give a monoid isomorphism to':r'The actual Rees coordinates of Lemma~\ref{lem:finmon-finite-category-rees} give a monoid isomorphism to',
      'Its printed length-two projective resolution gives':r'Its projective resolution in Lemma~\ref{lem:finmon-p5-trivial-two-step} gives',
    }
    for a,b in replacements.items():s=s.replace(a,b)
    # Bare exact prerequisite labels become their actual printed references.
    pat=r'(?<!\{)\b(lem|prop|cor|thm):([a-zA-Z0-9-]+)'
    names={'lem':'Lemma','prop':'Proposition','cor':'Corollary','thm':'Theorem'}
    s=re.sub(pat,lambda m:names[m[1]]+r'~\ref{'+m[1]+':'+m[2]+'}',s)
    s=re.sub(r'\((\d+\.\d+)\)',lambda m:r'\eqref{'+eqprefix+m[1].replace('.','-')+'}',s)
    def display(m):
        text=m[1];tag=re.search(r'\\tag\{(\d+\.\d+)\}',text)
        if not tag:return m[0]
        text=text[:tag.start()]+text[tag.end():]
        return r'\begin{equation}'+'\n'+text.strip()+'\n'+r'\label{'+eqprefix+tag[1].replace('.','-')+'}\n'+r'\end{equation}'
    s=re.sub(r'\\\[(.*?)\\\]',display,s,flags=re.S)
    s=re.sub(r'^### [0-9.]+ (.*)$',lambda m:r'\paragraph{'+m[1].rstrip('.')+'.}',s,flags=re.M)
    s=re.sub(r'^#### (.*)$',lambda m:r'\medskip\noindent\textbf{'+m[1].rstrip('.')+'.}',s,flags=re.M)
    s=re.sub(r'\*\*(.*?)\*\*',lambda m:r'\textbf{'+m[1]+'}',s)
    table=re.compile(r'^\| \\?\(?R.*?(?=\n\n|\Z)',re.M|re.S)
    # There is one three-row budget table in the main proof.
    if '| Possible ' in s:
        lines=s.splitlines();beg=next(i for i,l in enumerate(lines) if l.startswith('|') and 'Possible' in l)
        end=beg
        while end<len(lines) and lines[end].startswith('|'):end+=1
        tab=r"""\[
\begin{array}{c|l}
 R&\text{possible }(D,P)\\ \hline
 1&(2,3),(2,4),(2,5),(3,3),(3,4),(4,3)\\
 2&(2,3),(2,4),(3,3)\\
 3&(2,3)
\end{array}
\]"""
        lines[beg:end]=tab.splitlines();s='\n'.join(lines)
    lines=s.splitlines();out=[];active=False
    for pos,line in enumerate(lines):
        if line.startswith('- '):
            if not active:out.append(r'\begin{itemize}');active=True
            out.append(r'\item '+line[2:])
        else:
            if active and not line.strip():
                nxt=next((x for x in lines[pos+1:] if x.strip()),'')
                if nxt.startswith('- '):
                    out.append(line)
                    continue
            if active:out.append(r'\end{itemize}');active=False
            out.append(line)
    if active:out.append(r'\end{itemize}')
    s='\n'.join(out)
    s=s.replace('Mayer–Vietoris','Mayer--Vietoris').replace('–','--').replace('’',"'")
    return s.strip()

header=r"""% GPT-6 Astra Pro (OpenAI), /root/minimum25_reproof; effort not exposed.
% Complete new proof sealed 2026-12-14T10:01:50.541093Z:
% SHA256 2c4449f91a7cbd8d6ced2f86a62dfe3454c6c7504e39cbf6867939de20eda1c1.
% Full original record first read 2026-12-14T10:03:18.007187Z.
% The second five-chain proof and P5 arm proof are post-comparison supplements.
\section{The acyclic arrow-excess-eight obstruction}
\label{sec:finmon-acyclic-excess-eight}

A graph recording the parallel hom-sets provides a useful object
partition. If that graph is bipartite, the two full color blocks
kill a global degree-two square. Otherwise the arrow budget forces
a fully parallel triangle, leaving at most three independent
support cycles. The remaining pieces are controlled through
their actual full intersections.

For a connected category with ordered support, write \(G\) for
its undirected comparability graph and put
\[
 M_x=\operatorname{End}_C(x),\qquad
 D=\sum_x(|M_x|-1),\qquad
 P=\sum_{x<y}(|C(x,y)|-1),\qquad
 R=|E(G)|-|\operatorname{Ob}C|+1.
\]
Only nonempty strict hom-sets enter \(P\). If the category has
\(k\) objects and \(n\) arrows, including identities, then
\(n=2k-1+D+P+R\).

\begin{lemma}[The small-corner groups used in the gluing]
\label{lem:finmon-acyclic-eight-small-corners}
Every monoid of order at most four is rationally acyclic in
positive degrees. Every monoid of order at most five has zero
third rational cohomology. Nonzero second rational cohomology
requires order at least five; at order five it identifies the
monoid with \(P_5\), the identity-adjoined \(2\times2\) rectangular
band. A nonsemisimple rational corner algebra contributes at least
two to \(D\).
\end{lemma}
\begin{proof}
"""
corner=subsection('3.1')
small=section(5).split('**Lemma.** ',1)[1]
smallstmt,smallproof=small.split('**Proof.** ',1)
smallproof=smallproof.replace(r'\(\square\)','').strip()
semi=subsection('4.2').split('We have excluded the semisimple case',1)[0].strip()
alternate=r"""
\begin{proof}[A second proof of the five-chain boundary step]
The budget \(D+P\leq2\), with \(P\geq1\), also gives a different
choice of the detecting face. If \(D=0\), at most two parallel
short hom-sets exclude at most four chain vertices as their
endpoints. If \(D=1\), at most one such hom-set and the one
possible nontrivial corner exclude at most three vertices.
Choose a vertex which is neither an endpoint of a parallel
short hom-set nor a nontrivial corner.

At an endpoint, its adjacent singleton gives the endpoint
augmentation isomorphism. At an internal vertex, both adjacent
crossing sets are singleton and the deleted corner is trivial.
Their actual composition sends the unique source basis vector
to the basis vector of their composite in the skip hom-set.
The latter may have other elements, but this map remains an
injective bimodule map. Every other balanced factor is retained.
Tensoring over the remaining semisimple corner algebras preserves
the injection. Only one degree-four object chain exists, so the
selected component of its boundary is injective.
\end{proof}
"""
s6=section(6)
starstart=s6.index('All arrows incident to the central object')
starend=s6.index('#### The triangle pieces')
starproof=s6[starstart:starend].strip()
# The auxiliary star statement supplies the order hypotheses used in this proof.
starproof=starproof.replace('Since \\(|N_i|\\le2\\)', 'Since \\(|N_i|\\le2\\)')
starlemma=r"""
\begin{lemma}[Finite stars with small semisimple outer corners]
\label{lem:finmon-acyclic-eight-small-outer-stars}
Let \(L\) be a finite category whose ordered support has a star
as its comparability graph, with at least one nonempty arm,
central monoid \(M\) of order at most nine, and outer monoids
\(N_i\) of order at most two. Then every product of two rational
degree-two cohomology classes on \(BL\) is zero.
\end{lemma}
\begin{proof}
"""
theorem=r"""
\begin{theorem}[Acyclic support with eight excess arrows]
\label{thm:finmon-acyclic-arrow-excess-eight}
Let \(C\) be a finite category with \(k\) objects and \(n\) arrows,
including identities, and write \(BC=|NC|\) for its classifying space.
Suppose the relation
\(x\preceq y\) defined by \(C(x,y)\ne\varnothing\) is a partial
order on the objects; endomorphisms are allowed.
If \(n\leq2k+7\), then \(BC\not\simeq\mathbb{CP}^2\).
In particular every such seven-object category with at most
twenty-one arrows is excluded.
\end{theorem}
\sourcecredit{\citet[\S1, Proposition~2, p.~92]{Quillen1973};
\citet[\S2.2, pp.~149--150; \S3.2, pp.~208--210;
Theorem~3.19, p.~220]{Hatcher2002};
\citet[Proposition~2.3, pp.~3--4]{FinRelative}.}
\resultslibrary{592.330}{c/0592/6/index.html\#e-finmon-c-acyclic-arrow-excess-eight}

\begin{proof}
"""
s2=section(2)
beg=s2.index('Let \\(\\Pi\\)')
end=s2.index('The support projection')
s2=s2[:beg]+r"""Let \(\Pi\) be the support poset and use the exact quantities
\(D,P,R\) defined above. The arrow budget is
\[
 n=2k-1+D+P+R,\qquad D+P+R\le8.
 \tag{2.2}
\]
"""+s2[end:]
s32=subsection('3.2')
s33=subsection('3.3')
s41=subsection('4.1')
semimain=r"""
\paragraph{The diagonal reduction.}
If every corner algebra is semisimple,
Lemma~\ref{lem:finmon-acyclic-eight-semisimple} contradicts the
nonzero square. We may therefore assume
\[
 D\ge2,\qquad P\ge1,\qquad R\le5.
 \tag{4.4}
\]
"""
# Keep the first-save P5 graph proof, then append the distinct complete arm proof.
p5mark='Suppose \\(m\\ge6\\).'
p5extra=r"""
There is also a direct armwise proof for this \(P_5\) star at
the present budget. Every full arm has at most eleven arrows
because its local corner and parallel excesses are at most
\(D+P\leq8\). Its products vanish by
Corollary~\ref{cor:finmon-triangular-eleven-cups}.
The actual arm nerves meet in the common \(BP_5\), whose third
rational cohomology is zero by
Lemma~\ref{lem:finmon-p5-trivial-two-step}. Repeated
Mayer--Vietoris makes restriction in degree four injective to
the arms, so products vanish on their entire finite union.

"""
s6=s6.replace(p5mark,p5extra+p5mark,1)
a=s6.index('All arrows incident to the central object')
b=s6.index('#### The triangle pieces')
s6=s6[:a]+r"""Lemma~\ref{lem:finmon-acyclic-eight-small-outer-stars}
therefore applies to the actual star \(L\), in the appropriate
orientation. Its proof gives the orbit functor and the
target-identification comparison explicitly.

"""+s6[b:]
conclusion=section(9).split('The new comparisons used in the proof',1)[0].strip()
# It ends with the claimed consequence; no audit prose is inside the proof.
audit=r"""
\paragraph{Exact scope of the intersection input.}
The edge assertion used at support rank three is the proved
order-three act-cone vanishing in degrees at least three.
Example~\ref{ex:finmon-order4-two-state-unbounded} supplies an
actual seven-arrow, two-state cone on an order-four monoid with
nonzero third homology. The rank-two argument above instead uses
the full diamond and its unconditional cup theorem.

\paragraph{Retained finite controls.}
The fresh arithmetic program and its output are
\par\noindent
\path{code/c7_b682_arrow_excess_control/verify_budget.py}
\par\noindent
\path{code/c7_b682_arrow_excess_control/budget_report.json}.
\par\noindent
They check all \(165\) nonnegative \(D,P,R\) profiles of sum at most
eight, the \(56\) profiles with \(D\geq2,P\geq1\), the ten residual
parallel-triangle profiles, and every large-corner and leaf-arm
inequality used above. This is an arithmetic audit of the stated
case split.

A separate definition-based program
\path{code/c7_b682_five_chain_control.py},
with report
\path{work_notes/c7_b682_five_chain_control.json},
constructs four literal categories and their normalized nerve
boundaries. On the five-object category with binary \(C(0,1)\)
and \(C(3,4)\), every other strict hom-set singleton and trivial
corners, it verifies all \(101\) associativity equations and
\(d^2=0\). There are \(17\) arrows, with
\((D,P,R)=(0,2,6)\). Deleting the middle object gives the actual
\(4\times4\) identity matrix, and \(d_4\) has rank four.
The deliberately altered boundary omitting that face has rank
three and a nonzero \(d_3d_4\); the control detects this invalid
chain complex.

The three further controls are the thin five-chain simplex,
the ordinal sum of three two-point antichains
(\(R=7\), \(H_2=\mathbb Q\)), and the two-level square
(\(R=1\), \(H_1(-;\mathbb F_2)=\mathbb F_2\)).
They check the displayed support and boundary inputs in those
actual examples. The universal conclusion is proved by the
structural argument above; these four examples are not a
category census.

The archive records this result as
\texttt{C:acyclic-arrow-excess-eight} \cite{FinArchiveTwenty}.
The complete new derivation was saved before the full original comparison.
The second five-chain proof and the armwise \(P_5\) proof were
retained after that comparison as complete supplementary arguments.
Their chronology, exact hashes, code scopes, and independent
reviews are preserved in the accompanying work records.
"""
parts=[header,tex(corner),r'\end{proof}',
 r'\begin{lemma}[Three arrows of excess]\label{lem:finmon-acyclic-eight-small-excess}',
 tex(smallstmt),r'\end{lemma}\begin{proof}',tex(smallproof),r'\end{proof}',
 r'\begin{lemma}[The semisimple diagonal through eight excesses]\label{lem:finmon-acyclic-eight-semisimple}',
 r'Let \(C\) be connected with ordered support. Suppose \(D+P+R\leq8\), \(P\geq1\), and every \(\mathbb QM_x\) is semisimple. Then \(H_4(BC;\mathbb Q)=H^4(BC;\mathbb Q)=0\).',
 r'\end{lemma}\begin{proof}',tex(semi),r'\end{proof}',alternate,
 starlemma,tex(starproof),r'\end{proof}',theorem,tex(s2),
 r'\paragraph{Actual corner nullhomotopies.}',tex(s32),
 r'\paragraph{Actual clique intersections and regrouping.}',tex(s33),
 r'\paragraph{No parallel hom-sets.}',tex(s41),tex(semimain),
 r'\paragraph{A nonzero corner restriction.}',tex(s6),
 r'\paragraph{The graph of parallel hom-sets.}',tex(section(7)),
 r'\paragraph{The complete residual clique assembly.}',tex(section(8)),
 tex(conclusion),r'\end{proof}',audit]
out='\n\n'.join(parts)+'\n'
# One explicit citation replaces prose naming of the low-degree intersection input.
out=out.replace('the exact proved intersection conclusion at '+r'the intersection consequence',
                'the intersection consequence')
target=T/'work_notes/c7_b682_acyclic_arrow_excess_eight_draft.tex'
tmp=target.with_suffix('.tex.tmp');tmp.write_text(out);tmp.replace(target)
print(target, len(out.encode()), len(out.splitlines()))

