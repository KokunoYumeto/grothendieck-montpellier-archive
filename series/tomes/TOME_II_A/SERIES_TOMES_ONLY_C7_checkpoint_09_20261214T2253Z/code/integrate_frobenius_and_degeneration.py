#!/usr/bin/env python3
"""One-time reviewed Chapter4 integration; preserve every changed predecessor."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil

root = Path(__file__).resolve().parents[1]
receipt = root/'records/CONTINUATION_FROBENIUS_DEGENERATION_ROOT_INTEGRATION.json'
assert not receipt.exists(), 'This integration has already run'
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
archive = root/'records/versions'/('frobenius_degeneration_'+stamp)
archive.mkdir(parents=True, exist_ok=False)
changes=[]

def sha(b):
    return hashlib.sha256(b).hexdigest()

def edit(rel, transform):
    p=root/rel
    old=p.read_bytes()
    new=transform(old.decode())
    assert new != old.decode(), rel
    copy=archive/rel
    copy.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(p,copy)
    p.write_text(new)
    changes.append({'path':rel,'before_sha256':sha(old),'after_sha256':sha(p.read_bytes()),'predecessor':str(copy.relative_to(root))})

def one(text,old,new):
    assert text.count(old)==1, old[:100]
    return text.replace(old,new)

def frobenius(text):
    text=one(text,r'\section{Frobenius kernels and finite infinitesimal neighbourhoods}',r'\section[Frobenius kernels and finite neighbourhoods]{Frobenius kernels and finite infinitesimal neighbourhoods}')
    start=text.index(r'\noindent\textit{Source identity:}')
    end=text.index('The finite-group criterion',start)
    return text[:start]+text[end:]

def degeneration(text):
    text=one(text,r'\section{A level-two degeneration and its ambient obstruction}',r'\section[Degeneration and the ambient obstruction]{A level-two degeneration and its ambient obstruction}')
    start=text.index(r'\resultstatus{Two separate statement-led derivations')
    return text[:start]+r'''\resultstatus{Origin: an explicit construction and correction using
classical Witt and finite Dieudonn\'e methods; no priority claim.
Statement faithfulness: the bare degeneration exists, while the
specified Tate-flat ambient is impossible. The arbitrary-base closure
and unspecified \(\Phi,C,u\) questions remain separate.
AI verification: two separately frozen statement-led derivations,
subsequent source-image comparison and exact algebraic controls.
Formal verification: none. Human review: none recorded.}
'''

def boundary(text):
    start=text.index(r'\subsection{Components whose formulation remains to be recovered}')
    return text[:start]+r'''\subsection{Recovered formulations and remaining source questions}
\label{subsec:ch04-btl-formulation-boundary}

Scan~090 uses \(G[i]=\ker F^i\), distinct from the
\(p\)-torsion notation above. Section~\ref{sec:ch04-frobenius-neighbourhoods}
proves its correctly twisted finite-group criterion, supplies explicit
associated graded conditions, and uses Messing's finite-order
smoothness definition for the sharp bound \(p^n-1\).
The formal-group comparison, the complete neighbourhood chain and
the Cartier-dual dimension relation \(d+d^*=h\) are proved there
at their stated characteristic-\(p\) scopes. The separate Notes~I
references remain unidentified; in particular no statement is
invented for the wholly unstated Proposition~2.1.

Section~\ref{sec:ch04-level-two-degeneration} constructs the
cyclic-to-additive degeneration on scan~108 and proves that its
specified rank-\(p^4\), Tate-flat ambient cannot exist.
The Galois d\'evissage note on scan~107 still does not define its
functor \(\Phi\) or state the conjecture it is meant to prove.
Likewise the symbols \(C,u,C=C^{(p)}\) and the equations
\(V=uF\), \(V^2=up\), \(F^2=u^{-1}p\) do not by themselves
specify the missing construction. These source-identification
questions and the arbitrary-base extension of
Proposition~\ref{prop:ch04-level-two-dvr} are distinct from the
explicit results now proved.
'''

edit('chapters/ch04_frobenius_neighbourhoods.tex',frobenius)
edit('chapters/ch04_level_two_degeneration.tex',degeneration)
edit('chapters/ch04_bt_levels.tex',boundary)
edit('chapters/ch04_degree_one.tex',lambda t:one(t,r'\subsection{Three coefficient groups on a curve}',r'\subsection{Three coefficient groups on a curve}'+'\n'+r'\sourceplace{43}{133}'))
edit('chapters/05_finite_groups_dieudonne.tex',lambda t:one(t,r'\input{chapters/ch04_bt_levels}',r'''\input{chapters/ch04_bt_levels}
\input{chapters/ch04_frobenius_neighbourhoods}
\input{chapters/ch04_level_two_degeneration}'''))

def bibliography_notes(text):
    old="The BT foundations continuation also read II (3.3.17)--(3.3.20), III Definition 1.1 and Remark 1.2, p.~77, and IV Corollary 1.14, p.~122; native pp.~77 and 122 were inspected."
    new=old+" The Frobenius-neighbourhood continuation opened II Proposition 2.1.2 and Remark 2.1.3, pp.~28--30; Corollary 2.1.5, pp.~30--31; Definitions 2.1.6/2.1.7 and Theorem 2.1.7, pp.~31--32; Theorem 2.1.8, pp.~33--34; Proposition 3.1.1 and Definition 3.1.2, pp.~35--38. Native pp.~28--38 were visually inspected."
    text=one(text,old,new)
    marker="    additions={\n"
    extra="     'TomeASGA3VIIA': 'The finite-Frobenius criterion also uses Theorem 7.4, conditions (ii)--(iii), in the opened editor-hosted original-French typesetting, pp.~283--284, original marginal pp.~466--468. It is invoked over a field; the uncorrected footnote does not justify discarding flatness.',\n"
    return one(text,marker,marker+extra)

edit('code/prepare_chapter04_preview.py',bibliography_notes)

record={'utc':datetime.now(timezone.utc).isoformat(),'changes':changes,
 'review':{'frobenius':'Root read the entire production and source comparison. The Tate reduction on perfect fibres, conormal lifting by finite-module Nakayama and equal ranks, associated-graded filtration argument, compatible formal coordinates, sharp endpoint and Cartier-dual rank argument pass at the written hypotheses. This is post-worker-production root review, not a second blind derivation.',
 'degeneration':'Root independently froze the same all-prime family and ambient obstruction before worker proof exposure, then read the whole production and its native-source comparison. Both derivations agree; rank, Hopf, generic/special fibre, p-map, nonflat p-kernel and scaling controls pass.',
 'curve_source':'The original43/133 authentication closes the historical locator gap for the already checked coefficient formulas; no mathematical formula changed.'},
 'status_axes':{'origin':'Classical inputs, explicit refinements and source-aware corrections distinguished in production','statement_faithfulness':'Explicit claims treated; unidentified historical statements and arbitrary-base comparison not silently admitted','ai_verification':'Declared derivation chronology, root review and recorded exact controls','formal_verification':'none','human_review':'none recorded'},
 'master_promotion':False,'chapter_acceptance':False,'next_gate':'Build both preview editions and inspect affected rendered pages; finish remaining coLie and closure comparisons.'}
receipt.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'receipt':str(receipt),'changed_files':len(changes),'archive':str(archive)}))
