from pathlib import Path
import re
B=Path(__file__).resolve().parents[1]
R=B/'records';D=R/'diagrams'
def get(name):return (R/name).read_text()
a=get('diagrams/assembly_first.tex')
b=get('diagrams/assembly_second.tex')
b=b.replace('If the category is small, the comparison holds on all small\nshapes and the path construction gives a countable\nind-representation there, then',r'''If \(\mathcal M\) is small, if the comparison holds on all small
shapes and if the path construction gives an ind-representation
by a sequence of small categories there, then''')
b=b.replace('Theorem~\\ref{thm:patch-size}. This is a consequence',r'''Theorem~\ref{thm:patch-size}. This is a consequence''')
split=b.index(r'\begin{proposition}')
first=b[:split]
last=b[split:]
one=get('independent_tiny_shapes/independent.tex').replace(r'\begin{proposition}\label{prop:tiny-shapes-independent}',r'''\begin{proposition}[A single test without naturality]
\label{prop:tiny-shapes-independent}''').replace(r'\paragraph{Adverse control.}',r'\paragraph{Why the degrees are unbounded.}').replace('Write \\(L_X=', 'Write \\(L_X=')
t=get('independent_two_letters/independent.tex')
t=t[t.index(r'\begin{theorem}'):]
t=t.replace(r'\paragraph{Failure tests.}',r'\paragraph{The number of generators and relations.}')
t=t.replace('We use a two-generator embedding',r'''We use the Higman--Neumann--Neumann embedding in the form
of \cite[Theorem~4.7, p.~233]{Panagopoulos2008}, indexing
the conjugates by nonnegative integers. We need a two-generator embedding''')
t=t.replace('embeds \\(P\\) and identifies',r'''together with the loop case
\cite[\S4.2, p.~15]{DrorFarjoun2004}
embeds \(P\) and identifies''')
t=t.replace('is finite by\ncellular cohomology.',r'''is finite by
cellular cohomology
\cite[Theorems~3.2 and 4.57, pp.~195 and 393--394]{Hatcher2002}.''')
alt=get('independent_tiny_shapes/two_generators.tex')
alt=alt[alt.index(r'\begin{proof}')+len(r'\begin{proof}'):alt.index('Finally put')]
alt=alt.replace('Set \\(D_1',r'''We can arrange the suspension directly in the cylinder.
All group homomorphisms in this construction use functorial bar
models, so that the attaching squares commute strictly. Set \(D_1''')
alt=alt.replace(r'The graph of groups theorem used',r'The graph of groups theorem used')
alt+=r'''
The maps factor through a suspension of a connected space, so
their maps on fundamental groups are trivial. The same count
of strict actions now applies.
'''
t+=r'''
\paragraph{An embedding with an acyclic vertex subgroup.}
'''+alt
field=get('independent_diagrams_blind/independent.tex')
field=field[field.index('Suppose $\\mathcal M$ is small'):field.index('\\paragraph{Controls E.9.}')]
field=field.replace(r'\paragraph{Decisive step E.9c.}',r'\par').replace('This argument uses only all-shape\nrectification and smallness. It also proves the conditional assertion\nwith the additional countable ind-representation hypothesis.',r'''Here it is enough to have the comparisons for the displayed
projections and their joins, natural for those projections.''')
field=field.replace('Z_{a,b}','Z')
field=re.sub(r'\$([^$]+)\$',lambda m:r'\('+m[1]+r'\)',field)
field=field.replace(r'Choose in it a',r'Choose in it a')
field=field.replace(r'by elimination.',r'by elimination.')
field=field.replace('Hurewicz makes the last arrow null.',r'''Hurewicz
\cite[Theorem~4.32, p.~366]{Hatcher2002}
makes the last arrow null.''')
field=field.replace('A large test with a small quotient','A large test with a small quotient')
field=r'''
\paragraph{A quotient with two objects.}
Here is another proof of the size obstruction, independent of
the groups over spheres.
'''+field
body=a+'\n'+r'\subsection{Constant diagrams and their size}'+'\n'+first+field+'\n'+one+'\n'+r'\subsection{A countable group with two generators}'+'\n'+t+'\n'+r'\subsection{What remains on components}'+'\n'+last
body=body.replace('B\\mathbf B G',r'B(\mathbf B G)')
body=body.replace(r'\mathbf B G_{n,\lambda}',r'\mathbf B G_{n,\lambda}')
body=body.replace(r'\v Cech',r'\v{C}ech')
body=body.replace('infinity category',r'\(\infty\)-category').replace('infinity-category',r'\(\infty\)-category')
body=body.replace(r'leaves this summand unchanged',r'leaves this summand unchanged')

body=body.replace('a \\(1\\)-type. The', 'a \\(1\\)-type. The')
body=body.replace('We use CW models throughout.',r'We use CW models throughout.')
(D/'assembly.tex').write_text(body)
for i,m in enumerate(re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',body,re.S),130):print(i,m[3])
print('unconverted math',body.count('$'),len(body))

