from c2_corrections import fix
p='chapters/33_slices.tex'
fix(p,r'\begin{proof}[Another proof by thick subcategories]',r'''\begin{proof}[Another proof by thick subcategories]
As above, work with a single orbit over one base component
and take the sum over the orbits at the end.''')
