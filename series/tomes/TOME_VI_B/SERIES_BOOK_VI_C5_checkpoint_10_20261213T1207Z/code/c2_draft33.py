from c2_31 import *
u=B/'records/C2_33';f=B/'records/C2_F14'
ch=(u/'draft33.tex').read_text()
ch=ch.replace(r'''\(W_\infty\)-proper functor preserving all \(W(\mathbb F_p)\)
arrows over its base with finite target category, which''',r'''\(W_\infty\)-proper functor preserving every \(W(\mathbb F_p)\)-arrow
\(X\to Y\) over its base for which \(Y\) is finite, which''')
ch=ch.replace(r'''give categorical witnesses by Lemma~\ref{lem:bis34-realize}.''',r'''give categorical witnesses by Lemma~\ref{lem:bis34-realize}.

Alternatively, on \(S^1\vee S^n\) take the identity on the
circle and represent \(2a-ta\) on the sphere. The two maps to
the circle commute up to a specified homotopy, since
\(\pi_n S^1=0\). The map on the single relative generator is
the identity downstairs and \(2-P\) upstairs. Reversing the
cyclic order in the preceding calculation gives the same
cokernels. Thus the self-map detects exactly the same
obstruction using one relative generator.''')
ch=ch.replace('arrows over its base with finite target category','arrows over its base whose target is finite')
assert '@@'not in ch and ch.count(r'\begin{proof}')==ch.count(r'\end{proof}')
w=(f/'F14_insert.tex').read_text()
for l,title in [('thm:f14-cross','Long composites with large images'),('cor:f14-cross-rank','High ranks in the torsion subgroup'),('lem:f14-cross-towers','The cardinal of the groups in a tower'),('lem:f14-cross-amplify','Amplification on finite spectra'),('cor:f14-cross-phantom','A restriction on phantom maps')]:
 w=w.replace(r'}\label{'+l+'}',r'}['+title+r']\label{'+l+'}')
 if l in ('thm:f14-cross','cor:f14-cross-rank'):w=w.replace(r'\ref{'+l+r'}]'+'\n',r'\ref{'+l+r'}]\label{'+l+r':proof}'+'\n')
assert len(numbered(w))==10
uc=B/'chapters/33_slices.tex';uc.write_text(ch)
z=B/'chapters/stable_detection.tex'
old=z.read_text();assert 'thm:f14-cross'not in old
assert old.count(r'\section{Open question on spectra}')==1
z.write_text(old.replace(r'\section{Open question on spectra}',w+'\n'+r'\section{Open question on spectra}'))
p=B/'TOME.tex';t=p.read_text()
intro=r'''\paragraph{Finite probes of an orthogonal spectrum.}
A nonzero witness to failure of the proposed equality for
modulo-\(p\) homology would have strings of finite ghosts
of arbitrary length with at least continuum many values
on the final probe (\ref{thm:f14-cross}, p.~\pageref{thm:f14-cross}).
Analytic presentations with countably many separating tests
exclude such a witness (\ref{thm:f14-analytic},
p.~\pageref{thm:f14-analytic}).
'''
t=t.replace('% C2 END FINDINGS',intro+(u/'FINDINGS.tex').read_text()+'\n% C2 END FINDINGS')
t=t.replace(r'\input{chapters/32_cocones}',r'\input{chapters/32_cocones}'+'\n'+r'\input{chapters/33_slices}')
p.write_text(t)
p=B/'TOME_references.bib'; assert 'JechF14,'not in p.read_text()
p.write_text(p.read_text()+'\n'+(f/'F14_additions.bib').read_text())
x=frag=next(Path('d').glob('19_*')).read_text().splitlines()
q='\n'.join(line.replace('\xa0'*8,'\t').replace('\xa0',' ') for line in x[1608:1623]if line.strip())
(u/'imported_CHECK_EVENTS.tsv').write_text(q+'\n')
print(len(read(u/'imported_CHECK_EVENTS.tsv')),len(numbered(ch)),len(numbered(w)))
