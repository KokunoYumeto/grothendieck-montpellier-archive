#!/usr/bin/env python3
"""Explicit, line-by-line translations written in this run for cote10's missing pages.
Unlisted lines contain unchanged mathematical notation, layout, or source comments.
"""
from pathlib import Path
import csv,sys,json
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT.parent/'archive_work'
T={
2:{4:r'\uline{Polarizations on}\\',5:r'general $\otimes$\uline{-categories}'},
3:{},
4:{
3:r'\deleted{$\mathcal M$ a $K$-linear abelian category, $K\subset\mathbb R$}',
5:r'\deleted{\unsure{a)}} $\mathcal M$ a $\otimes$-category over $K\subset\mathbb R$, with \deleted{\unsure{grading and}} \inserted{\deleted{\unsure{let}} an} invertible object',
6:r'\deleted{$K(1)$ of degree $2$.} $L$',
8:r'1) Let $M\in\operatorname{Ob}\mathcal M^{\unsure{i|\check\imath|*}}$, $\varphi:M\otimes M\to L\deleted{\unsure{K(1)}}$. Suppose $\varphi$ symmetric',
9:r'or alternating, $\varphi$ nondegenerate. Then $\varphi$ defines on $\operatorname{End}(M)$ an',
10:r'\uline{anti-involution} $u\mapsto u^*$ $[\,\varphi(ux,y)=\varphi(x,u^*y)\,;$ setting',
11:r'$\varphi(x,y)=\langle x,\widetilde\varphi y)$, \inserted{$\widetilde\varphi:M\to\check M\otimes L$,} \unsure{we|i.e.} \unsure{will have|with} therefore $u^*=\widetilde\varphi^{-1}\circ\check u\otimes L\circ\widetilde\varphi\,]$. \deleted{\unsure{Every|$\widetilde\varphi=u$|$\widetilde\varphi\to$}} We',
12:r'have a bijection',
16:r'[$\psi$ and $u$ correspond if $\psi(x,y)=\varphi(x,uy)$, i.e',
17:r'$\widetilde\psi=\widetilde\varphi u$], and this latter \deleted{\unsure{obliges|bijection|which passes}} transforms',
18:r'$\psi\mapsto\varepsilon{}^{\unsure{s|t}}\psi$ into $u\mapsto\varepsilon u^*$, (where $\varepsilon=\pm1$ according as $\varphi$ symmetric or',
19:r'alternating). Thus the symmetric \unsure{(}resp. alternating) forms in',
20:r'$\operatorname{Hom}(M\otimes M,L)$ correspond to the $u$ such that',
23:r'2) We say that $\varphi$ \deleted{\unsure{is p|is a|is definite}} satisfies the c\uline{ondition of Weil}',
24:r'if \inserted{$\varphi$ (symmetric \unsure{-|or} \unsure{alternating|antisymmetric} \unsure{non|non}degenerate) is such that} $\operatorname{Tr}u^*u>0$ for $u\in\operatorname{End}(M)$, $u\ne0$. This implies,',
25:r'if $\operatorname{End}(M)$ is finite-dimensional over $K$, that',
26:r'$\operatorname{End}(M)$ is semisimple, and for \unsure{every|$\forall$} subobject $N\hookrightarrow M$, $\varphi|N$',
27:r'is a Weil form.',
29:r'\margin{\uline{say that} $M$',
30:r'\uline{is semisimple}',
31:r'if it is of finite length',
32:r'(every subobject has a complement)}',
34:r'3) \deleted{\unsure{As|We}} Let $\varphi\in\operatorname{Hom}(M\otimes M,L)$, $\psi\in\operatorname{Hom}(N\otimes N,L)$,',
35:r'$\varphi$ and $\psi$ $\varepsilon$-symmetric. $(\varepsilon\unsure{\ne|=}\pm1)$. Then $\varphi\oplus\psi$ \unsure{satisfies|satisfy} the',
36:r'Weil condition iff $\varphi$ and $\psi$ satisfy it, and',
37:r'if moreover, for \unsure{every|$\forall$} $u:M\unsure{-|\to}N$, we have',
39:r'\margin{Generalize to the case \unsure{of a field|where we have} \deleted{\unsure{ordered|where the}} arbitrary of \unsure{factors|type} (\unsure{in coefficients|with conjugation|with involution|or summands|non-cyclotomy})}',
42:r'\operatorname{Tr}u^*u>0\qquad\text{if }u\ne0',
44:r'[$u^*$ computed for the forms $\varphi$ and $\psi$ on $M$ and $N$]',
},
5:{
3:r'We then say that the forms $\varphi$ and $\psi$ \deleted{(\unsure{satisfying}',
4:r'the Weil \unsure{conditions})} are \uline{compatible}.',
6:r'4) Compatibility of \deleted{\unsure{the}} Weil forms is a',
7:r'reflexive and symmetric \deleted{\unsure{equivalence}} relation. \deleted{\unsure{E|Of|If|It}}',
8:r'\inserted{\deleted{\unsure{More precisely|more precise}, if $\varphi$ is a form \unsure{of}}}',
9:r'$\varphi,\varphi\prime$ on $M$, $\psi,\psi\prime$ on $N$ and \deleted{\unsure{$\chi$ are two of the forms of|if the forms of}',
10:r'Weil, \unsure{if} $\varphi$ is compatible with $\psi$, $\psi$ \unsure{with|\prime} $\unsure{\chi|\rho}$, and if there exists',
11:r'a form} \inserted{if $\varphi,\varphi\prime$ compatible, $\psi,\psi\prime$ compatible\unsure{s},}',
12:r'then $\varphi$ and $\psi$ are compatible iff $\varphi\prime$ and $\psi\prime$',
13:r'are. To see this, we must make explicit:',
15:r'\margin{\deleted{\unsure{$\varphi,\psi$, $\varphi$ is|Hypothesis, every} \unsure{compatible} \unsure{conditions|iff $\varphi$ and $\psi$}}',
16:r'relation not transitive, for if $M,N$ are such that',
18:r'then for two \deleted{forms $\varphi,\unsure{\psi}$} \inserted{Weil}',
19:r'$\varphi$ on $M$, $\psi$ on $N$, we have $\varphi$ compatible with $\psi$,',
20:r'$\psi$ compatible with $-\varphi$ but not $\varphi$ with $\unsure{-\varphi\prime|-\varphi}$.}',
22:r'5) \deleted{\unsure{Let}} $\varphi$ and $\psi$ two $\varepsilon$-symmetric forms $M\otimes M\to L$,',
23:r'\deleted{\unsure{we}} $u\mapsto u^*$ of $\operatorname{End}(M)$, associated with $\varphi$, and',
24:r'$\psi$ defined by $\alpha\in\operatorname{End}(M)$, $\psi(x,y)=\varphi(x,\alpha y)$, i.e. $\widetilde\psi=\widetilde\varphi\circ\alpha$.',
25:r'Then $u^{\operatorname{ad}(\psi)}$ defined by $\psi$ is \deleted{\unsure{given by}} \inserted{equal to} $\alpha^{-1}u^*\alpha$,',
26:r'\deleted{thus $\unsure{\varphi}$ $\psi$ is \unsure{compatible} with $\varphi$ iff $\operatorname{Tr}$}',
27:r'and $u^{\operatorname{ad}(\varphi,\psi)}$ \deleted{\unsure{defined by|defined|defined by $\psi$}} \inserted{equal to} $u^*\alpha$. \deleted{\unsure{Thus|$\psi$|$\varphi$}}',
31:r'&\operatorname{Tr}u\,u^{\operatorname{ad}(\varphi,\psi)}>0 &&\text{for every }u\ne0\\',
33:r'&\operatorname{Tr}uu^*\alpha>0 &&\text{for every }u\ne0\\',
39:r'Moreover, this condition implies that \deleted{for every} \inserted{$\psi$ is Weil}, i.e.',
43:r'&\operatorname{Tr}u\,u^{\operatorname{ad}(\psi,\psi)}>0 &&\text{for }u\ne0\\',
44:r'\text{i.e.}\quad &\operatorname{Tr}u\alpha^{-1}u^*\alpha>0 &&\text{for }u\ne0',
48:r'Thus the Weil forms on $M$ compatible \unsure{with|:} $\varphi$',
49:r'correspond to the \deleted{\unsure{homomorphisms|homomorphism}} $\alpha\in\operatorname{End}(M)$ such that',
50:r'$\operatorname{Tr}u^*u\alpha>0$ for $u\ne0$.',
51:r'\inserted{Thus, in the set of \inserted{Weil} forms on $M$,',
52:r'the compatibility relation is an equivalence relation.}',
54:r'\margin{Consequence: if $\varphi$ and $\psi$ are compatible Weil forms',
55:r'on the same $M$, $\varphi\unsure{+\!|\circ|\oplus|\otimes}\psi$ is Weil',
56:r'and compatible with $\varphi$ and $\psi$}',
58:r'6) Let \deleted{$\varphi_i$} $(M_i,\varphi_i)$, \deleted{\unsure{some|of}} with $\varphi_i:M_i\otimes M_i\to L$,',
59:r'$\varphi_i$ $\varepsilon$-symmetric Weil forms ($\varepsilon=\pm1$ fixed). Suppose',
60:r'that for $i,j$, $\varphi_i$ and $\varphi_j$ are compatible. Then',
},
6:{
3:r'this condition is still fulfilled if we',
4:r'close under taking direct sums of',
5:r'forms and induced forms, on subobjects.',
7:r'\inserted{\deleted{\unsure{More precisely,',
8:r'for $\varphi$ fixed,',
9:r'we have}}',
10:r'\unsure{If|of} $I$ finite, the forms on $\coprod M_i$ which are compatible with the $\varphi_i$',
11:r'are those which are compatible \deleted{\unsure{with}} with $\coprod_i\varphi_i$. If $\varphi$ \unsure{Weil|is Weil} on $M$\unsure{,|.}',
12:r'\margin{and $N\hookrightarrow M$, the',
13:r'forms on',
14:r'$N$ compatible with $\varphi$ are',
15:r'those compatible',
16:r'with $\varphi|N$}}',
18:r'7) \deleted{\unsure{Let us call}} Suppose $\mathcal M$ graded, equipped with a',
19:r'``Tate object\!\!\!\!\!\!" $K(1)$ of degree $-2$. We call',
20:r'a \uline{prepolarization} \unsure{of|on} $\mathcal M$ \deleted{the \unsure{datum}} the datum, \deleted{\unsure{of a}}',
21:r'for every $M\in\operatorname{Ob}\mathcal M$ of degree $i$, of a \uline{nonempty} subset',
22:r'\deleted{\unsure{of}} $P(M)\subset\operatorname{Hom}(M\otimes M,K(-i))$, consisting of',
23:r'$(-1)^i$-symmetric forms, \deleted{of \unsure{Weil|weight},} satisfying the condition',
26:r'&\varphi\in P(M),\ \psi\in P(N)\quad(M,N\in\operatorname{Ob}\mathcal M^i),\ u:M\to N\quad\text{implies}\\',
27:r'&\operatorname{Tr}u^{*(\varphi,\psi)}u>0\qquad\text{if }u\ne0.',
30:r'This means that for the $M\in\operatorname{Ob}\mathcal M^i$ ($i$ fixed) the',
31:r'$\varphi\in P(M)$ are mutually compatible.',
32:r'\margin{\uline{NB} If $\exists$ prepolarization',
33:r'$P$, then $\mathcal M$',
34:r'is semisimple}',
35:r'If $P$ and $P\prime$ are prepolarizations, then',
36:r'$P\subset P\prime\overset{\text{def}}{\Longleftrightarrow}\forall M$ of degree $i$, we have $P(M)\subset P\prime(M)$.',
37:r'Notion of maximal prepolarizations. Thanks to 4) we \unsure{find|derive}',
39:r'\uline{Proposition} Every prepolarization $P$ is contained',
40:r'in a unique maximal prepolarization $\widehat P$. We have',
41:r'$\widehat P(M)=$ set of Weil forms on $M$ compatible',
42:r'with the forms of $P(M)$.',
44:r'\uline{Corollary} a) If $\varphi\in\widehat P(M)$, $\psi\in\widehat P(N)$, then $\varphi\oplus\psi\in\widehat P(M\oplus N)$',
45:r'($M$ and $N$ of the same degree $i$)',
46:r'b) If $\varphi\in\widehat P(M)$ \deleted{\unsure{$\varphi\in\widehat P$|$\varphi\subset P$}} $N\subset M$, then $\varphi|N\unsure{.|,}\in\widehat P(N)$',
47:r'c) if $\varphi\in\widehat P(M)$, then $\check\varphi(-i)\in\widehat P(\check M\deleted{\unsure{)|\varphi}}(-i))$',
},
7:{
3:r'8) \deleted{\unsure{Polar}} The datum of a prepolarization $P$ decomposes into components $P^i$ ($i\in\mathbb Z$).',
4:r'They are a priori completely independent.',
5:r'A prepolarization is called admissible if it satisfies the conditions',
10:r'&\quad\Longrightarrow\unsure{\chi|\varphi}\ \text{compatible with }\varphi\otimes\psi\quad\text{i.e. in }\widehat P(M\otimes N)',
16:r'\text{(P3)}\quad&\forall i,\quad\text{the canonical homomorphism }K(\unsure{1|i})\otimes K(\unsure{1|i})\to K(\unsure{1i|2i})\quad\deleted{\text{\unsure{prescribed|positive}}}\\',
17:r'&\hspace{13em}\text{is in }\widehat P(K(\unsure{1|i})).',
21:r'In the presence of (P2), (P3) is equivalent to:',
23:r'\deleted{$(\mathrm{P}\prime3)_0$ \inserted{\unsure{the canonical homomorphism|the homomorphism}} $\deleted{\unsure{K(0)\otimes|K\otimes}}K(0)\unsure{\to|=}K(0)$ is in $\widehat P(K(0))$}',
27:r'(\mathrm P\prime3)_{\unsure{3|i|1}}\quad&\text{If }\varphi\in P(M),\quad\text{then }\varphi(i)\in\widehat P(M(i)).',
31:r'\deleted{(\unsure{it|It} suffices to assume it for $i=1$) \unsure{and}}',
33:r'A \uline{polarization} is a maximal and admissible prepolarization.',
35:r'\uline{NB} If $P$ is a prepolarization, it is admissible',
36:r'iff $\widehat P$ is a polarization. This follows from the following fact:',
37:r'if $\varphi\in\operatorname{Hom}(M\otimes M,L)$, $\varphi\prime\in\operatorname{Hom}(M\prime\otimes M\prime,L\prime)$',
38:r'($L,L\prime$ invertible) and if $\varphi,\varphi\prime,\varphi\otimes\varphi\prime\in\operatorname{Hom}(\underline{M\otimes M\prime}\otimes(M\otimes M\prime),L\otimes L\prime)$',
39:r'are \unsure{Weil|in correspondence|correspondences}, \unsure{then|the} $\varphi_1$ compatible with $\varphi$ and $\varphi\prime_1$ compatible with $\unsure{\varphi\prime,|\varphi\prime_1}$',
40:r'\unsure{implies|imply} $\varphi_1\otimes\varphi\prime_1$ compatible with $\varphi\otimes\varphi\prime$.',
42:r'\margin{c\uline{heck}}',
44:r'9) Let $P$ be a polarization. Then we have, for the \inserted{polarization} forms',
46:r'a) stability under $\varphi\oplus\psi$',
48:r'\inserted{a$\prime$) \deleted{\unsure{st}} stability under $\varphi+\psi$ [follows from a) and b)]}',
52:r'\text{b) stability under }&\varphi|\unsure{N|D}\\',
53:r'\text{c) stability under }&\varphi\otimes\psi\\',
54:r'\inserted{\text{e) stability under }\check\varphi}',
58:r'd) stability under $\varphi(i)$',
60:r'f) \deleted{\unsure{Contains}} $\left.K(0)\unsure{\otimes} K(0)\xrightarrow{\sim}K(0)\right\}$ is a polarization form',
61:r'iff it is defined by $\lambda\in K$, with $\lambda>0$',
63:r'\margin{\uline{NB} conditions b) c) e) f) already imply that $P$ is a prepolarization.',
64:r'The maximal $P$ satisfying b) c) e) f) are the maximal \unsure{prepolarizations} satisfying (P2).',
65:r'Thus the polarizations $\unsure{\Rightarrow|=}$ \deleted{\unsure{maximal}} systems satisfying b) a) d) e) f)',
66:r'\uline{maximal} (\uline{NB} a) \unsure{follows} from them)}',
}
}
from root_new10_part2 import T as T2, source_lines
source_lines(SOURCE)
T.update(T2)

from root_new10_part3 import T as T3, source_lines as source_lines3
source_lines3(SOURCE)
T.update(T3)

# Literal apostrophes are source notation; the entry syntax above uses a temporary
# spelling solely to avoid terminating Python single-quoted raw strings.
for page,mapping in T.items():
    for i,t in list(mapping.items()):mapping[i]=t.replace(r'\prime',"'")
# Preserve the source's ordinary quote characters rather than adding spacing.
T[12][4]=(SOURCE/'french/10/10_scan012.tex').read_text().splitlines()[3].replace('alors','then')
T[15][31]=T[15][31].replace("{1|'}",r'{1|\prime}')
T[23][15]=T[23][15].replace("{'}",r'{\prime}')
T[17][10]=T[17][10].replace('Line.','Ligne.').replace('line.','ligne.')
T[9][37]=T[9][37].replace('Characteristic','For.')
T[2][5]=r'\uline{general $\otimes$-categories}'
T[5][11]=T[5][11].replace(r'compatible\unsure{s}',r'\unsure{compatible}')
T[6][19]="``Tate object'' $K(1)$ of degree $-2$. We call"

def run():
    result=[]
    for n,mapping in sorted(T.items()):
        page=f'10_scan{n:03}'; src=SOURCE/'french/10'/(page+'.tex')
        original=src.read_text(); lines=original.split('\n')
        for i,v in mapping.items():
            assert '\n' not in v,(n,i)
            lines[i-1]=v
        target='\n'.join(lines)
        (ROOT/'english_new/10'/(page+'.tex')).write_text(target)
        result.append({'page':page,'lines':len(original.splitlines())})
    with (ROOT/'reports/root_new10_EN_WRITTEN_HERE.tsv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['page','lines'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(result)
    sys.path.insert(0,str(SOURCE/'tools'));import check_pages
    for n in T:
        p=f'10/10_scan{n:03}.tex'; a=(SOURCE/'french'/p).read_text();b=(ROOT/'english_new'/p).read_text()
        bad=check_pages.compare(a,b)
        print(p,'lines',len(a.splitlines()),len(b.splitlines()),'check',bad)
if __name__=='__main__':run()
