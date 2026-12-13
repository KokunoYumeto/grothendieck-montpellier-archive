from pathlib import Path
import re,json,hashlib,datetime,csv
root=Path(__file__).resolve().parents[1];rec=root/'records/C2_INTEGRATION'
p=Path('/dev/shm/series_book_i_c2_inputs/TOME_I_A/ours/E_IIID_09_PROTOR/src/paper.tex');s=p.read_text();lines=s.splitlines(True)
def part(a,b):return ''.join(lines[a-1:b])
def env(label,kind='mainthm'):
 pat=r'\\begin\{'+kind+r'\}(?:\[[^\]]*\])?\\label\{'+re.escape(label)+r'\}.*?\\end\{'+kind+r'\}'
 m=re.search(pat,s,re.S);assert m,label;return m[0].replace('{mainthm}','{theorem}')
macros=r'''\providecommand{\Tor}{\operatorname{Tor}}
\providecommand{\Ext}{\operatorname{Ext}}
\providecommand{\Hom}{\operatorname{Hom}}
\providecommand{\Exal}{\operatorname{Exal}}
\providecommand{\Der}{\operatorname{Der}}
\providecommand{\m}{\mathfrak m}
\providecommand{\n}{\mathfrak n}
\providecommand{\aI}{\mathfrak a}
'''
localintro=r'''\chapter{Local algebra and complete presentations}
\section{Completion and residue-field equations}
\emph{Methods: Koszul complexes with their transition maps,
fibrewise regular sequences, nilpotent filtrations and Bass modules.}

Pierre Deligne's letter to Grothendieck of 17 October 1966,
Montpellier cote~23, scans~060--065, asks for the local Tor comparison
and states the Artinian lifting problem for algebraic residue fields
\citep{letter}. The full nonlocal Tor comparison below retains the
canonical quotient-induced map. The two classes of local bases in the
second theorem distinguish universal flatness from universal freeness.
The perfect-ring and sequence-module ingredients are due to Hyman Bass
\citep[Theorem~P and \S\S1--2]{bass}; the source-aware reconstruction
retains that credit. The two-filtration and nilpotent-base arguments in
the antecedent CC0 work include the recorded contributions of Claude
Opus~5.5 (Anthropic), effort max. Separate GPT-6 Astra (OpenAI), ChatGPT
Pro-mode reconstructions and comparisons are preserved in the check records.

A system $\{V_r\}$ is pro-zero if, for every $r$, some later
transition $V_s\to V_r$ is zero. A levelwise map is a pro-isomorphism
if its kernel and cokernel systems are pro-zero.

'''
local=localintro+env('theorem-deligne-tor')+'\n'+part(100,141)
local=local.replace('\\begin{lemma}\\label{lemma-deligne-koszul}','\\paragraph{The Koszul calculation.}').replace('\\end{lemma}','',1)
local=local.replace('Lemma~\\ref{lemma-deligne-koszul}','the preceding Koszul calculation')
local=local.replace('\\begin{example}\\label{example-deligne-tor-control}','\\paragraph{The transition maps matter.}').replace('\\end{example}','',1)
definition=s[s.index('A \\emph{triangular presentation}'):s.index('\\begin{mainthm}[Lifting residue-field')]
local+='\n\\subsection{Universal lifting of field equations}\n'+definition+env('theorem-deligne-fields')+'\n'+part(150,187)
local=local.replace('\\begin{example}\\label{example-deligne-nil}','\\paragraph{A nil, non-T-nilpotent base.}').replace('\\begin{example}\\label{example-deligne-nonnil}','\\paragraph{A nonflat two-equation lift.}').replace('\\end{example}','')
local=local.replace('\\section{','\\subsection{',1) if False else local
# The subject header is already a section; the inherited proof subheadings are subsections.
local=local.replace('\\section{The two Koszul filtrations}','\\subsection{The two Koszul filtrations}').replace('\\section{Prescribing lifts of residue-field equations}','\\subsection{Proof of the field-equation criterion}')
(root/'chapters/01_local_algebra.tex').write_text(macros+'\n'+local)
compact=r'''\begin{proposition}[Artinian-module affine compactness]\label{prop:artinian-affine-compactness}
Let $R$ be a ring and let $M_i$ be Artinian $R$-modules, each discrete.
In $\prod_i M_i$, every family of closed cosets of submodules with the
finite-intersection property has nonempty intersection. Consequently,
a family of affine linear equations in finitely many coordinates at a
time has a simultaneous solution whenever every finite subfamily does.
\end{proposition}
\begin{proof}
This is the linear compactness of Artinian modules and their products
\citep[Definition~1 and Lemma~3(i),(iv)]{bergman}. Here is the full product
argument. Extend partial coordinate assignments by inclusion, retaining
the condition that each finite set of assigned values is simultaneously
compatible with each finite family of the prescribed cosets. Unions of
chains retain this property, so choose a maximal assignment by Zorn's lemma.
If coordinate $j$ is missing, project the solution sets for all finite
requirements to $M_j$. They are nonempty cosets with the finite-intersection
property. The descending chain condition gives a minimal underlying
submodule among their finite intersections. The corresponding coset is
unchanged when intersected with any further member, and any one of its
points therefore extends the partial assignment. This contradicts
maximality. Every coordinate is assigned. Each finite coordinate projection
of the tuple is realized in each original coset; closedness puts the tuple
in that coset itself. Finally, an affine equation involving finitely many
discrete coordinates defines a closed coset when soluble, proving the
stated consequence.
\end{proof}
'''
withdrawal=r'''\begin{remark}[The withdrawn argument]\label{rem:ega-withdrawal}
The nonlinear compactness argument in EGA $0_{\mathrm{IV}}$, 19.3.12,
pp.~85--86, does not justify the lifting assertion. Deligne identified
the defect on scan~060 of his letter, and Erratum~8 in EGA~IV$_4$,
p.~347, withdraws that proposition. The continuous lifting assertion
with the pro-Artinian hypotheses in Theorem~\ref{theorem-deligne-artinian}
is nevertheless true.
\end{remark}
The original statement, the invalid argument and its published withdrawal
are separate historical facts \citep{ega,errata,letter}. The following
example exhibits the failed nonlinear inference; the subsequent proof
uses affine equations only at square-zero stages.
'''
mainproof=re.search(r'\\begin\{proof\}\[Proof of Theorem~\\ref\{theorem-deligne-artinian\}\](.*?)\\end\{proof\}',s,re.S)[1]
first,rest=mainproof.split('For arbitrary $J$ let $D_n=\\overline{J^n}$.',1)
powers,finish=rest.split('Now $D_1=J$',1)
square=r'''\begin{proposition}[The square-zero lifting step]\label{prop:square-zero-proartinian}
Under the topological hypotheses of Theorem~\ref{theorem-deligne-artinian},
assume $J^2=0$. Every continuous $A$-algebra map $B\to C/J$ has a
continuous $A$-algebra lift to $C$.
\end{proposition}
\begin{proof}
'''+first+'\n\\end{proof}\n'
power=r'''\begin{lemma}[The tower of closed powers]\label{lem:closed-power-tower}
Let $C$ be complete with its directed system of discrete Artinian
open-ideal quotients, and let $J$ be closed with nilpotent image in each
quotient. Put $D_n=\overline{J^n}$. Then $D_1=J$, the $D_n$ tend to zero,
$D_n^2\subseteq D_{n+1}$, every $C/D_n$ is complete in its quotient
topology, and $C\simeq\varprojlim_n C/D_n$ topologically. The ideals
$D_n$ are not required to be open.
\end{lemma}
\begin{proof}
Put $D_n=\overline{J^n}$.
'''+powers+'\nCompleteness of each quotient follows from Lemma~\\ref{lemma-deligne-closed}.\n\\end{proof}\n'
liftintro=r'''\chapter{Infinitesimal lifting and divided powers}
\section{Continuous algebra lifts}
\emph{Methods: linear compactness, closed powers, continuous Ext,
Artin--Rees flags and square-zero obstruction matrices.}

All topological rings here have linear topologies with open ideals as a
basis. Formal smoothness means continuous lifting to discrete test
algebras across square-zero ideals, equivalently across nilpotent ideals
\citep[$0_{\mathrm{IV}}$, 19.3.1 and 19.4.3]{ega}.
The theorem restores the conclusion at the exact pro-Artinian scope of
the withdrawn EGA assertion. It neither supplies a countable open-ideal
basis nor assumes finite residue fields. The original source is Deligne's
letter of 17 October 1966, cote~23, scans~060--065 \citep{letter}.

'''
lift=liftintro+env('theorem-deligne-artinian')+'\n'+withdrawal+env('example-deligne-nonlinear','example')+'\n'+compact+part(77,82)+square+power
lift+='\n\\begin{proof}[Proof of Theorem~\\ref{theorem-deligne-artinian}]\nBy Lemma~\\ref{lem:closed-power-tower}, $D_1=J$'+finish+'\n\\end{proof}\n'
# Complete formal-projectivity and descent arguments; auxiliary Ext fact is part of proof apparatus.
lift+=part(189,238).replace('\\section{Formal projectivity and descent}','\\section{Formal projectivity and descent}')
lift=re.sub(r'\\begin\{lemma\}\\label\{lemma-deligne-continuous-ext\}(.*?)\\end\{lemma\}',lambda m:'\\paragraph{The continuous Ext criterion.}'+m[1],lift,flags=re.S)
lift=lift.replace('Lemma~\\ref{lemma-deligne-continuous-ext}','the continuous Ext criterion above')
# Cites use one shared Stacks entry.
for old,new in [('stacks','Stacks'),('errata','EGAIVfour')]:
 local=local.replace('{'+old+'}','{'+new+'}');lift=lift.replace('{'+old+'}','{'+new+'}')
(root/'chapters/01_local_algebra.tex').write_text(macros+'\n'+local)
(root/'chapters/07_lifting.tex').write_text(macros+'\n'+lift)
# Only cited bibliographic metadata, not human source bodies.
keys=set()
for m in re.finditer(r'\\cite[pt]?(?:\[[^\]]*\])?\{([^}]+)\}',local+lift):keys.update(m[1].split(','))
items={}
for m in re.finditer(r'\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\\end\{thebibliography\})',s):
 if m[1] in keys:items[m[1]]=m[0].strip()
assert keys-set(items)<= {'Stacks','EGAIVfour'},keys-set(items)
(rec/'DELIGNE_BIBITEMS.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
a=list(csv.DictReader((root/'records/ADJUDICATIONS.tsv').open(),delimiter='\t'))
EGA={x['cluster']:[] for x in a if x['proof_record'].endswith('EGA_LIFTING_REPROOF.md')}
def find(term):
 xs=[k for k in EGA if term in k];assert len(xs)==1,(term,xs);return xs[0]
units=[('theorem-deligne-tor','01_local_algebra.tex',['DELIGNE_PRO_TOR_FULL_CANONICAL_COMPARISON']),('theorem-deligne-fields','01_local_algebra.tex',['DELIGNE_FIELDS_FULL_UNIVERSAL_CLASSIFICATION']),('proposition-deligne-strict','07_lifting.tex',['DELIGNE_FORMAL_PROJECTIVITY_AND_PRESCRIBED_STRICT_QUOTIENTS']),('proposition-deligne-descent','07_lifting.tex',['FORMAL_SMOOTHNESS_DESCENT_LINEAR_TOPOLOGIES']),('prop:artinian-affine-compactness','07_lifting.tex',[find('Artinian-module affine')]),('lemma-deligne-closed','07_lifting.tex',[find('Closed quotients')]),('theorem-deligne-artinian','07_lifting.tex',[find('Continuous lifting under')]),('rem:ega-withdrawal','07_lifting.tex',[find('EGA proof flaw')]),('example-deligne-nonlinear','07_lifting.tex',[find('Finite solvability'),find('Midpoint failure')]),('lem:closed-power-tower','07_lifting.tex',[find('Closed powers')]),('prop:square-zero-proartinian','07_lifting.tex',[find('full lifting assertion with square-zero')])]
(rec/'UNIT_MANIFEST_DELIGNE.json').write_text(json.dumps(units,ensure_ascii=False,indent=2)+'\n')
(rec/'DELIGNE_INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'ours/E_IIID_09_PROTOR/src/paper.tex','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'operation':'Selected accepted complete proofs; reorganized source lifting proof into separately registered square-zero and closed-power statements; full Artinian-module compactness proof supplied from checked reconstruction; omitted unadjudicated depth/correction assertions.','occurrences':30,'units':len(units)},indent=2)+'\n')
q=root/'code/C2_integrate.py';t=q.read_text().replace('corollary|example)','corollary|example|remark)');q.write_text(t)
q=root/'TOME.tex';t=q.read_text().replace('\\setcounter{chapter}{1}','\\setcounter{chapter}{0}\n\\input{chapters/01_local_algebra.tex}\n\\setcounter{chapter}{1}').replace('\\input{TOME_BIBLIOGRAPHY.tex}','\\setcounter{chapter}{6}\n\\input{chapters/07_lifting.tex}\n\\input{TOME_BIBLIOGRAPHY.tex}');q.write_text(t)
allitems={}
for q in sorted(rec.glob('*_BIBITEMS.json')):
 for key,item in json.loads(q.read_text()).items():allitems.setdefault(key,item)
(root/'TOME_BIBLIOGRAPHY.tex').write_text('\\backmatter\n\\begin{thebibliography}{99}\n\\providecommand{\\doi}[1]{\\href{https://doi.org/#1}{doi: #1}}\n'+'\n\n'.join(allitems.values())+'\n\\end{thebibliography}\n')
