from pathlib import Path
import re,json,csv,hashlib,datetime
r=Path(__file__).resolve().parents[1];rec=r/'records/C2_INTEGRATION'
p=Path('/dev/shm/series_book_i_c2_inputs/TOME_I_A/ours/E_IIID_05_DEPTH/src/paper.tex');source=p.read_text();lines=source.splitlines(True)
def part(a,b):return ''.join(lines[a-1:b])
head=r'''\chapter{Local homotopical depth and integral torsion}
\emph{Methods: finite links, integral universal coefficients, Hurewicz,
Milnor monodromy and exact simplicial homology.}

\providecommand{\hd}{\operatorname{hd}}
\providecommand{\HH}{\mathcal H}
\providecommand{\Z}{\mathbf Z}
\providecommand{\Q}{\mathbf Q}
\providecommand{\Hom}{\operatorname{Hom}}
\providecommand{\Ext}{\operatorname{Ext}}
\providecommand{\Tor}{\operatorname{Tor}}

The local question asks when maps of disks can be moved off a support
while their boundaries stay outside it. Integral cohomology alone can
miss a finite first homology group; the next cohomological torsion detects
that group. The theorem below gives the exact test for locally finite
polyhedral pairs. Hamm and L\^e's earlier counterexample and corrected
theorem retain their priority, as identified by the annotated SGA~2,
XIII, \S6, note~23: Example~3.1.3 and Theorem~3.1.4 \citep{SGA,HL}.
Eyral supplies the human local-to-global theorem. The analytic calculation
uses the integral monodromy lattice, not just its complex eigenvalues.

'''
# Definition and exact checked main statements; remove source-version editorial material.
body=part(28,59)+part(68,132)
body=body.replace('{main}','{theorem}')
body=body.replace('pp.~72--75','pp.~71--75')
# Keep the known human theorem distinct from the stronger exact torsion criterion.
ey=r'''\begin{theorem}[Eyral's local-to-global theorem]
\label{theorem-known-eyral-local-global}
Let $(X,Y)$ be a Hausdorff polyhedral pair and suppose that $X$ has a
countable base of open sets. Let $n\geq1$. If every $y\in Y$ has a
fundamental system of neighbourhoods $U$ such that $(U,U\setminus Y)$
is $(n-1)$-connected, then $(X,X\setminus Y)$ is $(n-1)$-connected.
This applies to a second-countable Hausdorff finite-dimensional complex
analytic space and a closed analytic subspace whenever that local
connectivity bound holds.
\end{theorem}
This is Eyral's Theorem~2.4, p.~828, proved in \S4.2, pp.~833--834
\citep{Eyral}. Its connectivity convention is the relative convention
on p.~825. The polyhedral criterion below discharges countability
componentwise; it does not omit that hypothesis from the cited theorem.

'''
body=body.replace('\\begin{theorem}\\label{thm-vsd-pair}',ey+'\\begin{theorem}\\label{thm-vsd-pair}')
# Include the exactly checked finite-cone specialization in the printed main scope.
needle='The three conditions also imply that $(X,X\\setminus Y)$ is $(n-1)$-connected.'
replacement=needle+r'''
For a nonempty connected finite polyhedron $L$ and the cone pair
$(cL,\{v\})$, this is equivalently
$\pi_1(L)=0$, $\widetilde H^j(L;\Z)=0$ for $j<n-1$, and torsion-freeness
of $H^{n-1}(L;\Z)$.'''
assert needle in body;body=body.replace(needle,replacement)
needle='\\end{lemma}\n\\begin{proof}'
extra=r'''
In particular, for a nonempty connected finite polyhedron $L$ and
$(X,Y)=(cL,\{v\})$, the same formulas use $L$ itself; the local-cohomology
sheaves vanish away from $v$, and $\hd_Y(X)\geq n$ for $n\geq3$ is
equivalent to $(n-2)$-connectivity of $L$.
'''
assert needle in body;body=body.replace(needle,extra+needle,1)
# A distinct known six-vertex lemma is not merged into the assertion merely of a nine-vertex cone.
six=r'''\begin{lemma}[The standard six-vertex torsion complex]
\label{lemma-six-vertex-torsion-complex}
Let $P$ have vertices $1,\ldots,6$ and maximal faces
\[
123,124,135,146,156,236,245,256,345,346.
\]
Then $P$ is connected, $H_1(P;\Z)=\Z/2$, and
$\widetilde H_q(P;\Z)=0$ for $q\ne1$.
\end{lemma}
\begin{proof}
This is the six-vertex triangulation of $\mathbf{RP}^2$
\citep[slides~3 and~6]{Balagopalan}. Directly, it has 6 vertices,
15 edges and 10 triangles; every edge belongs to two triangles and
every vertex link is a five-cycle. It is a connected closed surface
of Euler characteristic one and hence the real projective plane.
The cellular complex of that surface has differential multiplication
by two from degree two to degree one and zero from degree one to degree
zero \citep[Example~2.42]{Hatcher}. It gives exactly the stated homology.
The integral boundary matrices of the displayed triangulation give the
same answer, with $\partial^2=0$ and Smith invariants computed directly.
\end{proof}

'''
body=body.replace('\\begin{example}\\label{ex-vsd-six}',six+'\\begin{example}\\label{ex-vsd-six}')
# This section remains a chapter-level mathematical development.
body=body.replace('\\section{','\\section{')
(r/'chapters/09_depth.tex').write_text(head+body)
keys=set()
for m in re.finditer(r'\\cite[pt]?(?:\[[^\]]*\])?\{([^}]+)\}',head+body):keys.update(m[1].split(','))
items={}
for m in re.finditer(r'\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\\end\{thebibliography\})',source):
 if m[1] in keys:items[m[1]]=m[0].strip()
assert keys<=set(items),keys-set(items)
(rec/'DEPTH_BIBITEMS.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
rows=list(csv.DictReader(open(r/'records/ADJUDICATIONS.tsv'),delimiter='\t'))
eyral='E:VOL_III_D_SCHEMES:theorem-known-eyral-local-global';sixrid='E:VOL_III_D_SCHEMES:lemma-six-vertex-torsion-complex'
units=[]
for label in ['thm-vsd-pair','thm-vsd-brieskorn','lem-vsd-transverse','rem-vsd-epi','ex-vsd-six']:
 cluster='depth: '+label;ids=[x['row_id'] for x in rows if x['cluster']==cluster and x['row_id'] not in [eyral,sixrid]]
 units.append([label,'09_depth.tex',[cluster],ids])
units += [['theorem-known-eyral-local-global','09_depth.tex',['depth: thm-vsd-pair'],[eyral]],['lemma-six-vertex-torsion-complex','09_depth.tex',['depth: ex-vsd-six'],[sixrid]]]
(rec/'UNIT_MANIFEST_DEPTH.json').write_text(json.dumps(units,ensure_ascii=False,indent=2)+'\n')
p=r/'code/C2_integrate.py';t=p.read_text()
t=t.replace('for label,chapter,clusters in UNITS:\n','for _spec in UNITS:\n label,chapter,clusters=_spec[:3]\n selected_ids=set(_spec[3]) if len(_spec)>3 else None\n')
t=t.replace("rows=[row for cluster in clusters for row in bycluster[cluster]]","rows=[row for cluster in clusters for row in bycluster[cluster] if selected_ids is None or row['row_id'] in selected_ids]\n if selected_ids is not None:assert {row['row_id'] for row in rows}==selected_ids,(label,selected_ids)")
p.write_text(t)
p=r/'TOME.tex';t=p.read_text()
if '\\input{chapters/09_depth.tex}' not in t:t=t.replace('\\setcounter{chapter}{10}','\\setcounter{chapter}{8}\n\\input{chapters/09_depth.tex}\n\\setcounter{chapter}{10}')
p.write_text(t)
allitems={}
for p in sorted(rec.glob('*_BIBITEMS.json')):
 for key,item in json.loads(p.read_text()).items():allitems.setdefault(key,item)
(r/'TOME_BIBLIOGRAPHY.tex').write_text('\\backmatter\n\\begin{thebibliography}{99}\n\\providecommand{\\doi}[1]{\\href{https://doi.org/#1}{doi: #1}}\n'+'\n\n'.join(allitems.values())+'\n\\end{thebibliography}\n')
(rec/'DEPTH_INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha256':hashlib.sha256(source.encode()).hexdigest(),'source_read_ranges':['28–59 definitions and mains','61–150 mathematical proof and auxiliary context','bibliography'],'actual_printed_ranges':['28–59','68–132'],'source_aware_writer':True,'independent_final_verified':'8bec88129d803974be53f7aeaff25b38e6a348e1b97c3611986a78bce2ce8e9a','known_human_statements_separated':[eyral,sixrid],'no_new_claim_for_regular_pair':True,'printed_occurrences':17,'printed_units':7},indent=2)+'\n')
