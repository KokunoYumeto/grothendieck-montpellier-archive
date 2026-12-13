from c2_ch36 import *
p=B/'chapters/slices.tex';c=p.read_text()
s=r'''For \(T_W\) the pullback proof of'''
new=r'''For the criterion we use Grothendieck's argument
in II, Proposition~6.1, pp.~87--88, scans~232--233
\cite[pp.~53--54]{GrothendieckDerivateursIIEdition}.
For \(T_W\) the pullback proof of'''
assert c.count(s)==1
c=c.replace(s,new)
s='composition. Even without assuming a closed pair,'
assert c.count(s)==1
c=c.replace(s,r'''composition. Indeed \(2\to3\) transports \(0\to3\)
to \(0\to2\), which lies in \(W\) but outside \(A\).
Even without assuming a closed pair,''')
s='Thus each mixed transporter into'
c=c.replace(s,r'''Thus each mixed transporter into''')
c=c.replace(r'and be closed under composition. Let \(A\subseteq W\)', r'and be closed under composition. Let \(A\subseteq W\)')
p.write_text(c)
