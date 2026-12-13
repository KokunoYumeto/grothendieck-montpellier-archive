from pathlib import Path
import re,json,hashlib,datetime
r=Path(__file__).resolve().parents[1];rec=r/'records/C2_INTEGRATION'
# Complete independently reconstructed presentation proof, with exact human locators.
s=(r/'records/independent/COHEN_ROOT_REPROOF.md').read_text()
proof=s[s.index('## Stabilizing two generating tuples'):s.index('## Decisive points and controls')]
proof=re.sub(r'^## (.+)$',lambda m:'\\par\\medskip\\noindent\\textbf{'+m[1]+'.}\\quad ',proof,flags=re.M)
q=Path('/dev/shm/series_book_i_c2_inputs/TOME_I_A/ours/E_IIID_07_COHEN_v2s/src/paper.tex');source=q.read_text()
statement=re.search(r'\\begin\{modulecriterion\}.*?\\end\{modulecriterion\}',source,re.S)[0].replace('{modulecriterion}','{theorem}')
header=r'''\section{Uniform finite presentations in an inverse tower}
\emph{Methods: liftable block matrices, Schanuel's lemma, semilocal
residue matrices, and explicit nonclosed ideals.}

Grothendieck's letter to Dieudonn\'e of 27 August 1967, Montpellier
cote~37, scan~093 (manuscript p.~92), records the obstruction of
unbounded relation counts. Scans~097--098 give the accompanying
numerator and finite-projective arguments. The theorem below treats
ordinary finitely presented modules and prescribed ordinary base changes.
Bhargav Bhatt's nearby effectivity statements concern perfect complexes
with derived base change (Lemma~4.2) and finite projectives
(Lemma~4.11, published p.~433) \citep{BhattAlgebraization}.
The elementary ingredients used here are Schanuel's split-pullback
identity (Stacks Tag~00O3), nilpotent Nakayama (00DV), Chinese remainder
(00DT), and the Jacobson-radical unit criterion (0AME) \citep{Stacks}.
The infinite example is the checked independent reconstruction's
idealization, distinct from the earlier manuscript's example.

The proof first makes generator tuples compatible by liftable block
operations, then does the same for relation tuples. For adic kernels,
nilpotence avoids the first doubling. Over a semilocal ring, changes
of tuples lift invertibly and avoid both doublings.

'''
(r/'chapters/01_presentations.tex').write_text(header+statement+'\n\\begin{proof}\n'+proof+'\n\\end{proof}\n')
items={}
for m in re.finditer(r'\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\\end\{thebibliography\})',source):
 if m[1]=='BhattAlgebraization':items[m[1]]=m[0].strip()
# Power series: preserve the complete checked main proofs; auxiliary claims are proof apparatus.
p=Path('/dev/shm/series_book_i_c2_inputs/TOME_I_A/ours/E_IIID_06_POWERSERIES/src/paper.tex');source=p.read_text();lines=source.splitlines(True)
def part(a,b):return ''.join(lines[a-1:b])
statement=part(95,102)+part(110,127)
header=r'''\section{Discrete formal smoothness of power-series algebras}
\label{sec:power-series-smoothness}
\emph{Methods: ordinary differentials, finite-support derivations,
transcendence, coefficient-field adjustment and finite $p$-bases.}

Here formal smoothness always uses the discrete topology and arbitrary
square-zero test ideals. The differential module is the ordinary universal
module, without separated completion. Grothendieck's Montpellier
cote~22, scans~022--025, distinguishes the two characteristics and the
coefficient-map obstruction \citep{Grothendieck22}. Hiroshi Tanimoto's
Theorem~3.2, pp.~170--171, classifies the same-coefficient-ring case
\citep{Tanimoto1984}. The relative theorem below is a deduction from that
human theorem and Cohen's field criterion; its differential basis is
computed explicitly. The characteristic-zero proof detects a nonzero
ordinary differential divisible by every power of a parameter.

For a field of characteristic $p$, an absolute $p$-basis is a family
whose finite-support monomials with exponents less than $p$ form a
basis over the subfield of $p$th powers. A relative $p$-basis uses
$kK^p$ as its coefficient field. All variables below form a finite,
nonempty family.

'''
body=statement+'\n'+part(239,273)+part(275,329)+part(360,472)+part(533,635)
# Remove the unrelated corollary at the end of the first slice if present.
cut=body.find('\\begin{corollary}[The relative lifting assertion')
if cut>=0:
 end=body.find('\\section{Characteristic zero}',cut)
 # This guard is not used with exact selected ranges.
 raise RuntimeError('Unexpected unselected corollary')
# Convert each supporting claim to an unnumbered proof paragraph and replace its references by its title.
claims={}
pat=re.compile(r'\\begin\{(lemma|proposition)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
for m in pat.finditer(body):claims[m[3]]=m[2]
body=pat.sub(lambda m:'\\paragraph{Proof claim: '+m[2]+'.}'+m[4],body)
for label,title in claims.items():
 body=re.sub(r'(?:Lemma|Proposition)~\\ref\{'+re.escape(label)+r'\}', 'the claim ``'+title+"''",body)
body=body.replace('{maintheorem}','{theorem}')
for letter,label in [('A','theorem-characteristic-zero-power-series-obstruction'),('B','theorem-positive-characteristic-power-series-criterion')]:body=body.replace('Theorem~'+letter,'Theorem~\\ref{'+label+'}')
body=body.replace('\\section{','\\subsection{').replace('\\FF','\\mathbf{F}').replace('\\QQ','\\mathbf{Q}')
# EGA input now uses the common Stacks key; all names remain exact.
(r/'chapters/07_power_series.tex').write_text(header+body)
keys=set()
for m in re.finditer(r'\\cite[pt]?(?:\[[^\]]*\])?\{([^}]+)\}',header+body):keys.update(m[1].split(','))
for m in re.finditer(r'\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\\end\{thebibliography\})',source):
 if m[1] in keys and m[1]!='Stacks':items[m[1]]=m[0].strip()
assert keys-set(items)<= {'Stacks'},keys-set(items)
(rec/'SMALL_ALGEBRA_BIBITEMS.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
units=[('theorem-uniform-adic-presentations','01_presentations.tex',['uniform presentations','semilocal presentations']),('theorem-characteristic-zero-power-series-obstruction','07_power_series.tex',['power-series differentials']),('theorem-positive-characteristic-power-series-criterion','07_power_series.tex',['SCHEMES-POSITIVE-CHARACTERISTIC-POWER-SERIES-MAIN'])]
(rec/'UNIT_MANIFEST_SMALL_ALGEBRA.json').write_text(json.dumps(units,ensure_ascii=False,indent=2)+'\n')
q=r/'TOME.tex';t=q.read_text().replace('\\input{chapters/01_local_algebra.tex}','\\input{chapters/01_local_algebra.tex}\n\\input{chapters/01_presentations.tex}').replace('\\input{chapters/07_lifting.tex}','\\input{chapters/07_lifting.tex}\n\\input{chapters/07_power_series.tex}')
t=t.replace('The execution record does not\nexpose a reasoning-effort setting. ','')
q.write_text(t)
allitems={}
for q in sorted(rec.glob('*_BIBITEMS.json')):
 for key,item in json.loads(q.read_text()).items():allitems.setdefault(key,item)
(r/'TOME_BIBLIOGRAPHY.tex').write_text('\\backmatter\n\\begin{thebibliography}{99}\n\\providecommand{\\doi}[1]{\\href{https://doi.org/#1}{doi: #1}}\n'+'\n\n'.join(allitems.values())+'\n\\end{thebibliography}\n')
