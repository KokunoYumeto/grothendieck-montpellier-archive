from pathlib import Path
import re,json,hashlib,datetime
root=Path(__file__).resolve().parents[1]
source=Path('/dev/shm/series_book_i_c2_inputs/TOME_I_A/ours/E_IIID_13_NATBUN/src/paper.tex')
s=source.read_text()
core=s[s.index('Fix a scheme $S$'):s.index('\\subsection*{Credit and context}')]
proof=s[s.index('\\section{Proof overview}'):s.index('\\section{Scope of the answer}')]
body=core+'\n'+proof
body=body.replace('{maintheorem}','{theorem}').replace('\\section{','\\subsection{')
for letter,label in [('A','theorem-fixed-order-natural-bundles'),('B','theorem-categorical-natural-bundles'),('C','theorem-formal-locality-finite-order')]:
 body=body.replace('Theorem '+letter, 'Theorem~\\ref{'+label+'}')
header=r'''\chapter{Representable functors and moduli}
\section{Coordinate frames and natural bundles}
\label{sec:natural-bundles}

\emph{Methods: augmented principal parts, universal coordinate changes,
Zariski descent, coefficient rings, and contraction of charts.}

The fixed-order question comes from unsigned notes in the Montpellier
Grothendieck archive, cote~23, scans~040--041 (manuscript footer pages
39--40). The working hand is unconfirmed. The notes construct bundles
from coordinate frames and ask for their image; they do not assert
that every natural construction has finite order
\citep{ArchiveNaturalBundles}. We use all smooth schemes of the fixed
relative dimension, all relative \'etale maps, and every base change.
This scope includes the universal parameter schemes needed by the proof.

Emily Cliff's Theorem~5.2.1, Step~1, in arXiv:1410.8457v3,
pp.~32--34, supplies the weight-spread-plus-one bound over an
algebraically closed field of characteristic zero \citep{Cliff2017}.
The numerical bound is hers. The proof here contracts actual charts
over any base ring and tests equality after nonreduced base changes;
its extension to arbitrary bases does not require division by factorials.
The finite-type formal-locality argument below uses injectivity of
polynomial coefficient-ring inclusions, and does not assume finite
presentation of the fibre. Principal parts and their \'etale invariance
are used in the scope of EGA~IV$_4$, 16.3.1--16.3.2 and 16.3.7
\citep{EGAIVfour}.

The exposition incorporates the checked CC0 constructions in the
antecedent natural-bundle paper. Separate instances of GPT-6 Astra
(OpenAI), ChatGPT Pro mode, reconstructed the classification, formal
finite-order theorem, and weight theorem from their statements in this
continuation, before seeing the inherited proofs. Their subsequent
comparisons and the separate finite-components lemma are recorded with
actual dates and exposure boundaries. These are AI checks; no human
expert review or formal certificate is asserted.

\subsection{Conventions and locality}
'''
macros=r'''\providecommand{\OO}{\mathcal O}
\providecommand{\Aff}{\mathbf A}
\providecommand{\PP}{\mathbf P}
\providecommand{\GL}{\operatorname{GL}}
\providecommand{\Spec}{\operatorname{Spec}}
\providecommand{\Spf}{\operatorname{Spf}}
\providecommand{\Aut}{\underline{\operatorname{Aut}}}
\providecommand{\Isom}{\underline{\operatorname{Isom}}}
\providecommand{\FF}{\mathcal F}
\providecommand{\BB}{\mathcal B}
'''
(root/'chapters/06_natural_bundles.tex').write_text(macros+'\n'+header+'\n'+body)
keys=['ArchiveNaturalBundles','Cliff2017','EGAIVfour','Stacks']
items={}
for m in re.finditer(r'\\bibitem(?:\[[\s\S]*?\])?\{([^}]+)\}([\s\S]*?)(?=\\bibitem|\\end\{thebibliography\})',s):
 if m[1] in keys:items[m[1]]=m[0].strip()
(root/'records/C2_INTEGRATION/NATURAL_BIBITEMS.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
(root/'records/C2_INTEGRATION/NATURAL_INTEGRATION.json').write_text(json.dumps({'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':'ours/E_IIID_13_NATBUN/src/paper.tex','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'operation':'Selected accepted statement and complete proof blocks; new subject introduction, source placement and current check attribution; excluded unadjudicated smooth-comparison remark and working-document metadata.','stronger_finite_components_clause':'retained; independent statement-only B worker derivation read and checked alongside root contraction proof','target':'chapters/06_natural_bundles.tex'},indent=2)+'\n')
# Add only the twelve adjudicated clusters.
p=root/'code/C2_integrate.py';s=p.read_text();i=s.index('\ndef read_tsv')
s=s[:i]+"\nimport csv as _csv\nwith (ROOT/'records/ADJUDICATIONS.tsv').open() as _f:\n _natural=sorted({r['cluster'] for r in _csv.DictReader(_f,delimiter='\\t') if r['cluster'].startswith('natural bundles: ')})\nfor _cluster in _natural:\n UNITS.append((_cluster.split(': ',1)[1],'06_natural_bundles.tex',[_cluster]))\n"+s[i:]
p.write_text(s)
