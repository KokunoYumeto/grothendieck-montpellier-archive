from pathlib import Path
import re,json,hashlib,datetime,csv
root=Path(__file__).resolve().parents[1];rec=root/'records/C2_INTEGRATION'
p=Path('/dev/shm/series_book_i_c2_inputs/TOME_I_A/ours/E_IIID_04_HENSEL/src/paper.tex');s=p.read_text();lines=s.splitlines(True)
def part(a,b):return ''.join(lines[a-1:b])
intro=r'''\chapter{Descent and limits}
\section{Henselian closed pairs}
\label{sec:henselian-comparison}

\emph{Methods: henselization, proper compactification, local prime
avoidance, closed-cover descent, normal overrings, and finite \'etale gluing.}

Grothendieck's 1964 problem list asks when a closed immersion preserves
cohomology and whether comparison in degree zero suffices
(cote~66, scan~004, subject~21) \citep{Grothendieck66}.
The question appears in Artin's Expos\'e~XII of SGA~4,
Remark~6.13, pp.~123--125 \citep{SGA4}; extension of finite
\'etale covers is already asked in EGA~IV$_4$, 18.5.16(i)
\citep{EGAIV}. The affine torsion theorem is due to Gabber
\citep[\S5, Corollary~1]{Gabber1994}; the proper-pair reduction
is due to Massimo Pippi \citep[Lemmas~7--8, Corollary~1]{Pippi2017}.
The sheaves-of-spaces input is the proper comparison of Peter J. Haine,
Tim Holzschuh and Sebastian Wolf, Corollaries~2.31 and~2.34,
with the torsion convention of Definition~1.9 \citep{HHW2024}.
The theorem below proves the finite-type reduction to these human results.

The counterexample uses Masayoshi Nagata's normal nonvaluation domain,
with his indispensable 1955 correction. The alternate monomial-valuation
ring is proved explicitly, including its whole spectrum. The two constructions
and the source-aware checks remain distinct from the separate statement-only
reconstruction of the main existence theorem. Historical AI authors and
checks are retained in the provenance records; no human expert review is claimed.

'''
macros=r'''\providecommand{\Spec}{\operatorname{Spec}}
\providecommand{\Frac}{\operatorname{Frac}}
\providecommand{\Clop}{\operatorname{Clop}}
\providecommand{\et}{\mathrm{\acute et}}
\providecommand{\ZZ}{\mathbf Z}
\providecommand{\OO}{\mathcal O}
'''
# Exact definitions and accepted main statements; unadjudicated later results excluded.
defs=s[s.index('For a closed immersion $i:Z'):s.index('\\begin{maintheorem}[Comparison')]
main=part(125,140)+part(149,173)
known=r'''\subsection{Known comparison inputs}
For a quasi-compact quasi-separated closed pair, the condition $(H_0)$
is equivalent to bijectivity of
$\Clop(Y)\to\Clop(Y\times_X Z)$ for every finite $Y\to X$
\citep[Proposition~5.4 and Definition~5.5]{HallRydh2023}.
For an affine pair the equivalent condition is henselianity of the
ring pair, and Gabber's theorem gives torsion-abelian comparison
\citep[Tags~09XI, 09ZH and 09ZI]{Stacks}. The clopen criterion is
used below at exactly this scope.

'''+part(308,353)
body=defs+main+known+part(387,570)+part(579,1216)
body=body.replace('{maintheorem}','{theorem}').replace('\\section{','\\subsection{')
for letter,label in [('A','theorem-noetherian-henselian-comparison'),('B','theorem-torsion-comparison-counterexample')]:
 body=body.replace('Theorem~'+letter,'Theorem~\\ref{'+label+'}').replace('Theorem '+letter,'Theorem~\\ref{'+label+'}')
body=body.replace('Proposition~\\ref{proposition-known-henselian-criteria}','the finite-clopen criterion just cited')
# Preserve the strictly stronger older Nagata occurrence, rather than silently weaken it.
body=body.replace('There exist a normal local domain $(R,\\mathfrak m)$,','There exist a henselian normal local domain $(R,\\mathfrak m)$,')
body=body.replace('a,b\\notin R.','a,a^{-1},b,b^{-1}\\notin R.',1)
replacement=r'''The opposite endpoint signs also exclude $a^{-1}$ and $b^{-1}$ from $N$.
Take $R=N^h$. Henselization preserves the normal-local-domain property
and is faithfully flat \citep[Tag~06DI]{Stacks}. After inverting $d$,
$R[1/d]$ is an ind-\'etale algebra over the field $N[1/d]$ and is a
domain. Each element comes from a finite product of finite separable
field extensions; its image lies in one field, so every nonzero element
is invertible. Therefore $R[1/d]=\Frac(R)$.
For $u=c/e\in\Frac(N)$, membership $u\in R$ would imply
$c\in eR\cap N=eN$ by faithful flatness. Hence
$R\cap\Frac(N)=N$, and all four exclusions survive.
This adds the henselian clause required by the older occurrence.'''
assert 'We can therefore take $R=N$.' in body
body=body.replace('We can therefore take $R=N$.',replacement)
(root/'chapters/05_henselian.tex').write_text(macros+'\n'+intro+body)
# Select only bibliographic metadata used by the integrated exposition.
keys=set()
for m in re.finditer(r'\\cite[pt]?(?:\[[^\]]*\])?\{([^}]+)\}',intro+body):keys.update(m[1].split(','))
items={}
for m in re.finditer(r'\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\\end\{thebibliography\})',s):
 if m[1] in keys:items[m[1]]=m[0].strip()
assert keys<=set(items), keys-set(items)
(rec/'HENSELIAN_BIBITEMS.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
a=list(csv.DictReader((root/'records/ADJUDICATIONS.tsv').open(),delimiter='\t'))
clusters=sorted({r['cluster'] for r in a if r['cluster'].startswith(('henselian A:','henselian counterexample:'))})
units=[(c.split(': ',1)[1],'05_henselian.tex',[c]) for c in clusters]
(rec/'UNIT_MANIFEST_HENSELIAN.json').write_text(json.dumps(units,ensure_ascii=False,indent=2)+'\n')
(rec/'HENSELIAN_INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'ours/E_IIID_04_HENSEL/src/paper.tex','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'selected_regions':['definitions and accepted main statements 99–173','proper input statements and arguments 308–353','finite-type proof 387–570','two-branch and explicit-domain proofs 579–1216'],'scope_amendment':'Nagata fractions strengthened to henselian R with four exclusions using exact already-checked supplement in HENSELIAN_COUNTEREXAMPLE_COMPARISON.md section4. No unadjudicated later propositions imported.','occurrences':sum(r['cluster'] in clusters for r in a),'units':len(units)},indent=2)+'\n')
q=root/'code/C2_integrate.py';t=q.read_text();pos=t.index('\ndef read_tsv')
if "UNIT_MANIFEST_*.json" not in t:t=t[:pos]+"\nfor _manifest in sorted(REC.glob('UNIT_MANIFEST_*.json')):\n UNITS.extend(json.loads(_manifest.read_text()))\n"+t[pos:]
q.write_text(t)
q=root/'TOME.tex';t=q.read_text().replace('\\setcounter{chapter}{5}','\\setcounter{chapter}{4}\n\\input{chapters/05_henselian.tex}\n\\setcounter{chapter}{5}')
q.write_text(t)
# Regenerate the shared bibliography from committed chapter selections.
allitems={}
for q in sorted(rec.glob('*_BIBITEMS.json')):
 for key,item in json.loads(q.read_text()).items():allitems.setdefault(key,item)
(root/'TOME_BIBLIOGRAPHY.tex').write_text('\\backmatter\n\\begin{thebibliography}{99}\n\\providecommand{\\doi}[1]{\\href{https://doi.org/#1}{doi: #1}}\n'+'\n\n'.join(allitems.values())+'\n\\end{thebibliography}\n')
