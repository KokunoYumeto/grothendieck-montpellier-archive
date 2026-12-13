from c2_diff_late import *
f=B/'chapters/32_cocones.tex';prev=f.read_text()
assert 'subsec:sa48-grid'not in prev
kernel=pieces(newdoc(3,'cocones'))['prop:sa47-kernel']
stmt=kernel[kernel.index(r'Write \(R_0='):kernel.index(r'\end{proposition}')]
proof=kernel[kernel.index(r'\emph{The complex over the full group ring.}'):kernel.index('Both cases\nare impossible.')+len('Both cases\nare impossible.')]
proof=proof.replace(r'Restrict to \(A=\mathbb C[L]\) for a full lattice \(L\).',r'''Restrict to \(A=\mathbb C[L]\) for a full lattice \(L\).
The Laurent polynomial algebra \(A\) is Noetherian of
dimension two by localization of the polynomial ring
\cite[Proposition~10.114.2, Tag 00OQ]{Stacks45} and the
chain of primes obtained by setting the two basis variables
successively to one.''')
proof=proof.replace('The vanishing holds also over',r'''Here localization commutes with homology, and an element
nonzero in a module survives at a maximal ideal containing
its annihilator.

The vanishing holds also over''')
proof=proof.replace('A nonzero map to',r'''The argument for the dual and the lattice bound comes
from the continuation of the rank-two calculation in
December 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode.
A nonzero map to''')
proof=proof.replace('element at a time, taking roots of the required orders','element at a time, taking roots of the required orders')
proof=proof.replace('in this divisible group. At each finite stage',r'''in this divisible group. We do not require that the character
itself have finite order. At each finite stage''')
p=prev.index(r'\label{prop:sa47-kernel}')
q=prev.index(r'\end{proposition}',p)
r0=prev.index(r'\end{proof}',q)
s=prev[:q]+stmt+prev[q:r0]+'\n'+proof+'\n\\end{proof}\n'+(late/'monodromy.tex').read_text()+prev[r0+len(r'\end{proof}'):]
g=B/'records/C2_LATE_GRID'
marker=r'\paragraph{Which one-point test is available.}'
assert marker in s
s=s.replace(marker,(g/'grid.tex').read_text()+'\n'+marker)
f.write_text(s)
b=B/'TOME_references.bib'
with b.open('a')as w:w.write(r'''
@misc{BGHlate,
 author={Bays, Martin and Gavrilovich, Misha and Hils, Martin},
 title={Some Definability Results in Abstract {Kummer} Theory},
 year={2013},eprint={1112.6012v3},archivePrefix={arXiv},
 url={https://arxiv.org/abs/1112.6012v3},
 note={Theorem~1.1 and discussion, pp.~1--2},
 keywords={verified}}
''')
z=Path('input/late/kum.pdf')
write(late/'SOURCE_RECEIPTS.tsv',[dict(key='BGHlate',source='https://arxiv.org/pdf/1112.6012',sha256=digest(z),pages_or_locus='v3, Theorem 1.1, p.1. Discussion on p.2 of the torus case, attribution to Zilber and of the fundamental group method of Gavrilovich for abelian varieties. Related comparison, not a citation for the full mixed prime assertion.')])
