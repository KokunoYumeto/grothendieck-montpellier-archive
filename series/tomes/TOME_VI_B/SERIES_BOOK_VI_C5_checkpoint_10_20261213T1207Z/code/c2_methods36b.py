from c2_diff_late import *
p=B/'chapters/33_slices.tex';s=p.read_text()
def after(t,a):
 global s
 assert a not in s and s.count(t)==1,t
 s=s.replace(t,t+'\n'+a)
after('on ordinary groups.',r'''For comparison, Mathew's filtration condition
\cite[Definition~7.7 and Proposition~7.8, pp.~498--499]{MatG48}
requires a union of modules with finite filtrations.
The two arguments below give termination for each
sequence. See Counterexample~\ref{ce:rc48-mathew} for
the distinction when the group is infinitely generated.''')
after('A cycle of length '+r'\(d>1\) splits under degree \(d\) and'+'\nan infinite cycle splits under degree two. This gives\nthe rational failure on components.',r'''For the integral obstruction use cellular chains as in
Hatcher \cite[pp.~139--141]{Hatcher2002}.''')
after('nilpotent. For nontrivial '+r'\(G\) choose a central \(z\)' if False else r'\(G\), a uniform filtration works even on infinite \(S\).',r'''Compare Mathew's finite regular representation argument
\cite[p.~500]{MatG48}.''')
p.write_text(s)
p=B/'TOME_references.bib';s=p.read_text()
i=s.index('@incollection{Serre1954K47,');j=s.index('@article{DFR48,')
p.write_text(s[:i]+s[i:j].replace('@incollection','@article').replace('booktitle=', 'journal=')+s[j:])
