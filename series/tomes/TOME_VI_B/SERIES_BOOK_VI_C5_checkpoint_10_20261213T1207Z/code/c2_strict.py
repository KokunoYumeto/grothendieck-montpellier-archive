from pathlib import Path
b=Path('b')
for x in [b/'TOME.tex',b/'records/C2_33/FINDINGS.tex']:
 s=x.read_text().replace('In a finite category with pullbacks, full faithfulness\nin the slice comparison forces factorization with at most\nfour isomorphism types.', 'In a finite category with pullbacks and at most four\nisomorphism types, equivalence in the slice comparison\nat every base forces factorization.')
 x.write_text(s)
p=b/'chapters/33_slices.tex'
s=p.read_text()
marker=r'\begin{theorem}[Four isomorphism types suffice for factorization]'
addition=r'''\paragraph{Why essential surjectivity matters.}
Full faithfulness at every base still need not give
factorizations. Take three objects \(0,A,S\), with \(0\)
initial and three parallel arrows
\(\alpha,\beta,\gamma:A\to S\), and no other nonidentity
arrows. Declare just \(\alpha,\beta\) and the identities
weak. This satisfies two out of three. The slice over
\(S\) has bottom, three atoms and top. The other slices
are chains of one or two elements. All have meets, giving
the required pullbacks.

None of the atoms is intrinsic. Meet it with a weak
arrow from a different atom to the top. The result
is a nonweak arrow from the bottom. Both extremes are
intrinsic. The closure operator sending \(\alpha,\beta\)
to the top and fixing the other elements has weak unit.
It exhibits the localization as the three-element chain
through \(\gamma\). Its restriction to the two extremes
is fully faithful, with the source localized at identities.
Over the other bases every object is intrinsic and only
identities are weak. Yet \(\gamma\) admits no weak arrow
to an intrinsic object over \(S\).

'''
assert marker in s
if 'Why essential surjectivity matters' not in s:p.write_text(s.replace(marker,addition+marker))
