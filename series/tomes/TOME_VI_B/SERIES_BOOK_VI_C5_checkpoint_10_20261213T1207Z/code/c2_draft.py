from c2_stage import *
B=Path('b')
P31=(r/'31_pushout.tex').read_text()
P31=P31.replace('Suppose a map between two squares',r'''We use Reedy replacement, the calculus of fractions and comparison
of the two Grothendieck constructions.

Suppose a map between two squares''').replace('The maps \\(Q\\to R',r'The maps \(Q\to R')
P31=P31.replace(r'\item An objectwise weak map between such cofibrant diagrams is',r'''\item For a Reedy cofibrant diagram, the colimit map for
nested nonempty lower ideals is an intrinsic cofibration.
An objectwise weak map between such cofibrant diagrams is''')
P31=P31.replace('at the initial object and gives the same assertion.', 'at the initial object and gives the same assertion.')
P31=P31.replace('All these maps preserve the points.', 'All these maps preserve the points.')
P32=doc(23).replace('\xa0',' ').replace(r'\simeqB_n',r'\simeq B_n')
P32=P32.replace('by duality and composition of intrinsic cofibrations.',r'''by duality and stability of couniversal equivalences under
composition. Indeed, each change of base of a composite
is the composite of the two successive changes of base.''')
for z in read(s/'aliases.tsv'):P32=P32.replace('{'+z['reconstructed_key']+'}','{'+z['current_key']+'}')
P32=P32.replace('Grothendieck asks whether a strict cocone',r'''We use the calculus of sieves, the normalized bar resolution,
the Dold--Kan correspondence and descent along lattices.

Grothendieck asks whether a strict cocone''',1)
(B/'chapters/pushout_recovery.tex').write_text(P31)
(B/'chapters/32_cocones.tex').write_text(P32)
tex=(B/'TOME.tex').read_text().split('% C2 START FINDINGS')[0]+('% C2 END FINDINGS' in (B/'TOME.tex').read_text())*(B/'TOME.tex').read_text().split('% C2 END FINDINGS\n')[-1]
if 'input{chapters/pushout_recovery}' not in tex:tex=tex.replace(r'\input{chapters/local_coefficients}',r'''\input{chapters/local_coefficients}
\input{chapters/pushout_recovery}
\input{chapters/32_cocones}''')
lead=r'''% C2 START FINDINGS
\noindent\textit{Pushout comparisons.}
One corresponding cofibration in each span suffices for weak
invariance. We construct common replacements over a variable
least vertex and apply them to the four pointed cofibres
(\ref{thm:pog41-finite}, p.~\pageref{thm:pog41-finite},
and \ref{prop:pog41-cofibres}, p.~\pageref{prop:pog41-cofibres}).
Cofibre detection is equivalent to the reverse cube test under
the indicated hypotheses (\ref{thm:pog41-cube},
p.~\pageref{thm:pog41-cube}). A pullback of endpoints separates
this test from the Cartesian reading on manuscript p.~273
(\ref{ce:pog41-cart}, p.~\pageref{ce:pog41-cart}).
On the fibration side the localization and the coherent right adjoint
require only one-sided pullbacks (\ref{thm:pog41-pull},
p.~\pageref{thm:pog41-pull}).

The two integral comparisons preserve the prescribed cocone
(\ref{prop:pog41-integrals}, p.~\pageref{prop:pog41-integrals}).
A pair of cones separates the object assertion from its version
for maps (\ref{ce:pog41-covers}, p.~\pageref{ce:pog41-covers}).
The same obstruction survives every change of a complementary point,
occurs in a smooth integral, and gives two false converses for
presheaves (\ref{prop:pog41-point}, p.~\pageref{prop:pog41-point},
\ref{ce:pog41-lift}, p.~\pageref{ce:pog41-lift},
\ref{prop:pog41-presheaf}, p.~\pageref{prop:pog41-presheaf}).
A terminal attachment can realize a prescribed suspension
(\ref{prop:pog41-suspension}, p.~\pageref{prop:pog41-suspension}).
We separate the countable bound from the extra cancellation
clause in XVI and compute the two resulting minima
(\ref{thm:pog41-count}, p.~\pageref{thm:pog41-count},
\ref{prop:pog41-minimum}, p.~\pageref{prop:pog41-minimum}).

\noindent\textit{Strict cocones and symmetric powers.}
A strict cocone can succeed where the ordinary pushout fails
precisely when the two-sphere survives
(\ref{thm:sa42-strict}, p.~\pageref{thm:sa42-strict}).
Changes of the complement of a sieve can be tested one point
at a time (\ref{thm:sa42-points}, p.~\pageref{thm:sa42-points}).
In the unary example the obstruction for the group of order two
is cyclic of order four in degree three
(\ref{thm:sa42-quadratic}, p.~\pageref{thm:sa42-quadratic}).

The selection diagram gives a model for barycenters.
Reduced symmetric powers detect the prime-field obstruction
(\ref{thm:sa42-weight}, p.~\pageref{thm:sa42-weight},
\ref{thm:sa42-smash}, p.~\pageref{thm:sa42-smash}).
We give a criterion for stabilization with locally free fundamental
group (\ref{cor:sa46-criterion}, p.~\pageref{cor:sa46-criterion})
and reduce the question for arbitrary groups to a construction
in rank two in the range of Proposition~\ref{prop:sa47-extension}
(p.~\pageref{prop:sa47-extension}).
We distinguish two conditions on the slices of an inclusion
and give their composition criteria
(\ref{thm:sa47-criteria}, p.~\pageref{thm:sa47-criteria}).

% C2 END FINDINGS
'''
assert set(re.findall(r'\\ref\{([^}]*)\}',lead))<=set(re.findall(r'\\label\{([^}]*)\}',P31+P32))
mk='These are the proved deductions and constructions supplied in this text.'
assert tex.count(mk)==1
(B/'TOME.tex').write_text(tex.replace(mk,lead+mk))
p=B/'TOME_references.bib';bib=p.read_text().split('% C2 bibliography')[0].rstrip()+'\n\n% C2 bibliography\n'+(s/'extra.bib').read_text()
keys=set(re.findall(r'@\w+\{([^,]*),',bib))
used={k.strip() for z in re.findall(r'\\cite(?:\[.*?\])?\{([^}]+)\}',P31+P32,re.S)for k in z.split(',')}
assert not used-keys,used-keys
p.write_text(bib)
print('keys',len(keys),'chapter citations',len(used))
