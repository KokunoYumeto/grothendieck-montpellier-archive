from pathlib import Path
z=Path('b/chapters/33_slices.tex')
a=z.read_text().replace(r''' f,g:A\rightrightarrows C,\quad p:A\to D,\quad
 h:C\to S,\quad k:D\to S,\quad a,b:A\rightrightarrows S,
 \qquad hf=kp=a,\quad hg=b .''',r'''\begin{gathered}
 f,g:A\rightrightarrows C,\quad p:A\to D,\quad
 h:C\to S,\quad k:D\to S,\\
 a,b:A\rightrightarrows S,\qquad hf=kp=a,\quad hg=b .
\end{gathered}''')
assert r'\qquad hf=kp=a' in a;z.write_text(a)
