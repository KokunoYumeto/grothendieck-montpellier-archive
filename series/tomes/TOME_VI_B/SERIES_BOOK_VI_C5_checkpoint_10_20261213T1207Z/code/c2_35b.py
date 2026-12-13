from c2_31 import *
p=B/'chapters/34_change.tex'
s=p.read_text().replace('the markings contain identities.','the markings contain identities.')
s=s.replace('markings contain identities. One can compose words in separate','markings contain identities. For this coordinate argument see\nZhang \\cite[Lemma~2.4, p.~4]{ZhangWk27}, who credits Maltsiniotis.\nOne can compose words in separate').replace('Theorem~1.34, pp.~24--25]{Groth2012v2}','Theorem~1.34 and Proposition~1.36, pp.~24--25]{Groth2012v2}')
assert 'Proposition~1.36' in s and 'ZhangWk27' in s
p.write_text(s)
p=B/'chapters/34_choices.tex'
s=p.read_text().replace('The variants on scan~126 can also be separated in the other\ndirection.',r'''The fork of Counterexample~\ref{ce:mc-change} separates
the variants on scan~126 in the other direction.''')
assert 'ce:mc-change' in s
p.write_text(s)
p=B/'chapters/35_finite.tex'
s=p.read_text().replace(r'\begin{lemma}[Splitting off two-spheres]',r'''\clearpage
There is a useful last test for a proposed model. Having too
much second homology need not invalidate a comparison in higher
degrees. When the surplus is free and splits off, it can be
realized by actual two-spheres, provided the comparison map
has the following properties.

\begin{lemma}[Splitting off two-spheres]''')
s=s.replace(r'''Wedging these maps with $f$ gives an integral homology
isomorphism between simply connected CW complexes.''',r'''Indeed the Hurewicz map in degree two is an isomorphism
for the simply connected target. Wedging these maps with $f$
now gives an isomorphism in degree two since the chosen lifts
split the quotient. In higher degrees the new spheres contribute
nothing. The wedge is still simply connected, and both spaces
are connected, so the map is an integral homology isomorphism
in all degrees. Homological Whitehead gives the equivalence.
For infinite rank we use the CW wedge. Its reduced cellular
chains are the direct sum of the reduced chains of the summands,
and the maps on the summands define a continuous map by the
weak topology.''')
p.write_text(s)
p=B/'TOME.tex'
s=p.read_text().replace('identify GPT-6 Astra in ChatGPT Pro mode','identify GPT-6 Astra (OpenAI), ChatGPT Pro mode').replace('and Claude Fable 5.2, with effort','and Claude Fable 5.2 (Anthropic), with effort').replace('identify Claude Opus 5.5 at','identify Claude Opus 5.5 (Anthropic) at').replace('and Gemini 4 Neon at extra high effort','and Gemini 4 Neon (Google) at extra high effort')
p.write_text(s)
