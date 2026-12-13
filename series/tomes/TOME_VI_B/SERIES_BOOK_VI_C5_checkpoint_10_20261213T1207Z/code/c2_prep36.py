from c2_diff_late import *
folder=B/'records/C2_LATE_CHOICES'
path=B/'chapters/32_cocones.tex'
a=path.read_text()
for k,t,right in [('closure',r'Write \(D\) for the full part of \(C\) reached by arrows',0),('low','torsor class has coefficients on the source.',1),('transport','No use of that map as a perfect fibration is needed.',1),('levels',r'\label{par:sa45-levels}',1)]:
 v=(folder/(k+'.tex')).read_text().strip()
 if k=='levels':v=v.split('as stated.')[0]+r'''as stated. The qualification on p.~178 concerns
the statement, and the restriction to categorical groundwork
concerns the earlier argument. The corrected version allows
a wider choice of methods
\cite[printed pp.~116 and 119]{GrothendieckDerivateursXIIc33}.'''
 assert t in a and a.count(t)==1 and v not in a
 a=a.replace(t,t+'\n'+v if right else v+'\n'+t)
a=a.replace('on pp.~170--187 (scans~221--237)','on pp.~171--187 (scans~221--237)')
path.write_text(a)
p=B/'TOME.tex';a=p.read_text()
mark=r'(p.~\pageref{prop:sa47-extension}).'
assert a.count(mark)==1
a=a.replace(mark,mark+r'''
The construction remains open. We prove that the complex
first homology of the abelian cover would have to be flat
of rank one with zero dual
(\ref{prop:sa47-kernel}, p.~\pageref{prop:sa47-kernel}).
On cubical boundaries, simultaneous replacements yield
a prescribed number of three-spheres within the bound on
the number of corners
(\S\ref{subsec:sa48-grid}, p.~\pageref{subsec:sa48-grid}).''')
p.write_text(a)
p=B/'TOME_references.bib'
a=p.read_text().replace('v2, pp.~70--71 and 105}',r'v2, pp.~70--71, 105 and 132 (\S48)}')
p.write_text(a)
