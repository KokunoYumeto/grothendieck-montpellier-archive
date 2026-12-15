"""Compile the reviewer's proposed patch and crosswalk in this directory only.
Input lines refer to the chapter sources at checkpoint C2 01. Apply from b/ with patch -p1.
"""
import hashlib, json, csv, difflib, re
from pathlib import Path
here = Path(__file__).resolve().parent
book = here.parents[1]
files = {31:"chapters/pushout_recovery.tex",32:"chapters/32_cocones.tex",33:"chapters/33_slices.tex",0:"TOME_references.bib"}
source={i:(book/f).read_text().splitlines(keepends=True) for i,f in files.items()}
edits = {i:[] for i in files}
def edit(i,label,a,b,required,new):
    old=''.join(source[i][a-1:b])
    assert required in old, (i,label,a,b,old)
    assert "\\label{"+label+"}" in ''.join(source[i]) or not i
    edits[i].append((a,b,label,old,new+'\n'))
def table(f,cols,rows):
    with (here/f).open('w',newline='') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split()); w.writerows(rows)
edit(31,'lem:pog41-leg',95,96,'gluing lemma',r"""Compare R\u adulescu-Banu's gluing lemma for cofibrant objects
\cite[Lemma~1.4.1(1b), pp.~7--8]{RadulescuWk27}.""")
edit(31,'thm:pog41-finite',179,181,'absolute-colimit',r"""coincide. For the induction by latching objects compare
R\u adulescu-Banu's proof for direct categories in a
cofibration category
\cite[Theorem~9.3.5(1), pp.~108--109]{RadulescuWk27}.""")
edit(31,'lem:pog41-roof',448,448,"Anderson's theorem",r"""is Anderson's theorem, as stated by R\u adulescu-Banu""")
edit(31,'prop:pog41-integrals',730,732,'Thomason1980',r"""inclusion is a nerve equivalence. The pushout comparison
for Dwyer maps is due to Thomason
\cite[Definition~4.1 and Propositions~4.2--4.3,
pp.~313--314]{Thomason1980}.""")
edit(31,'prop:pog41-der',1560,1564,'Cisinski2006',r"""For the direct argument, Cisinski's combinatorial model structure
\cite[Theorem~5.2.15, p.~225]{Cisinski2006} lives on
\(\pgCat\) itself with these weak equivalences. We use Groth's
argument with the two model structures on diagrams
\cite[Theorem~1.34, Lemmas~1.35 and~1.37,
Proposition~1.36, pp.~24--25]{Groth2012v2}.""")
edit(32,'prop:sa42-edge',1072,1074,'Grothendieck',r"""Grothendieck writes down this edge and proposes to evaluate
it on spheres \cite[XII, VI, ms.~181--185,
scans~231--235]{GrothendieckDerivateursXIIc33}.""")
edit(32,'prop:sa42-edge',1155,1155,'p.~122',r"""edition \cite[XII, VI, printed p.~122]{GrothendieckDerivateursXIIc33}.""")
edit(32,'prop:sa42-exterior',1770,1770,'nonempty',r"""For the method of applying a functor in each degree compare
Dold \cite[Theorem~5.6, p.~68, and \S7, p.~73]{Dold44}.
Here the exterior power arises from the top chains of a
truncated simplex. For a nonempty set \(A\) write \(\epsilon:k[A]\to k\) for""")
edit(32,'thm:sa42-weight',2044,2046,'Dold--Kan',r"""linear homotopy, by Dold--Kan. By Dold's prolongation theorem
\cite[Theorem~5.6, p.~68]{Dold44}, every degreewise functor
preserves these homotopies. Indeed apply it to the maps indexed
by the simplices of the interval. For the chain comparisons we use""")
edit(32,'thm:sa42-weight',2070,2070,"calage formula",r"""We combine the d\'ecalage formula of Bousfield and Quillen
with the bar description, as presented by Breen, Mikhailov
and Touz\'e""")
edit(32,'thm:sa42-weight',2072,2072,'identify',r"""to obtain""")
edit(32,'thm:sa42-smash',2191,2193,'Steenrod',r"""We use Steenrod's splitting in the simplicial form given
by Dold \cite[Theorem~7.2 and (7.3)--(7.5), p.~73,
(9.1)--(9.3), p.~75, and their geometric interpretation,
p.~76]{Dold44}.""")
edit(32,'thm:sa42-smash',2221,2221,'BMTSA42',r"""by Bousfield and Quillen's d\'ecalage formula, as recorded
by Breen, Mikhailov and Touz\'e
\cite[Proposition~3.5, (3-9), p.~270]{BMTSA42}.""")
edit(32,'thm:sa42-free',3381,3381,'degree zero',r"""In degree zero we use Bass's successive multiplication system
\cite[Lemmas~1.1--1.2, pp.~468--469]{Bass44}
over \(\mathbb F_p[A/L]\).""")
edit(32,'thm:sa42-free',3471,3471,'Bass flat',r"""\(u_i=[t_i]-1\), and form the Bass flat module
\cite[Lemmas~1.1--1.2, pp.~468--469]{Bass44}""")
edit(32,'thm:sa42-split',3527,3528,'independent lifts',r"""equations on different cells, so that we can realize each
map without commuting independent lifts. For the successive
multiplications compare Bass
\cite[Lemmas~1.1--1.2, pp.~468--469]{Bass44}.""")
edit(32,'prop:sa45-descent',4514,4515,'Cohn45',r"""For the stronger free ideal ring assertion see Cohn
\cite[Corollary~7.11.8, p.~507]{Cohn45}. Here is a direct""")
edit(32,'prop:sa45-rank',4672,4672,'bar calculations',r"""For the bar calculations underlying these tests compare Touz\'e""")
edit(32,'prop:sa46-powers',5232,5235,'Hochster46',r"""The case of the zero ideal is immediate. For the reduction
of generators and the count of Frobenius exponents compare
Hochster's proof of the Brian\c con--Skoda theorem
\cite[pp.~1 and~4]{Hochster46}. Here graded elimination
bounds the number of generators of the reduction by \(d+1\),
and we contract at a single lattice stage.""")
edit(32,'thm:sa46-square',5355,5355,'Cohn45',r"""ring is finite free by Cohn's free ideal ring theorem
\cite[Corollary~7.11.8, p.~507]{Cohn45}.""")
edit(32,'lem:sa46-necessity-detection',6290,6290,'062D',source[32][6289].rstrip().replace('Tag 062D','Tag 062F'))
edit(32,'thm:sa47-composition',6844,6845,'Theorem~3',r"""\cite[XII, V, Definition~2, ms.~109--110, print pp.~75--76,
and the question after Corollary~3 to Theorem~3,
ms.~113--114, print pp.~77--78]{GrothendieckDerivateursXII}.""")
edit(32,'lem:sa47-labels',7054,7060,'ExactTotal2026',r"""For the reduction to orbits and the calculation of stabilizers
we adapt the argument for ordered two-graphs
\cite[Proposition~3.2, p.~7, Lemmas~5.5--5.6 and
Proposition~5.7, pp.~15--16, Theorem~5.10, p.~17]{ExactTotal2026}.
That paper reorganizes calculations of GPT-6 Astra (OpenAI), ChatGPT Pro mode.
The reduction from disjoint to intersecting supports there is due to
Claude Fable 5.2 (Anthropic) at effort max
\cite[\S7, p.~18]{ExactTotal2026}.
Here continuous simplex labels require a retraction onto three
faces. The common face can consist of a single vertex.""")
edit(33,'thm:rc42-fibre',89,91,'CisinskiCatLRChains29',r"""object is fibrant by composition. Apply Cisinski's localization
theorem \cite[Definitions~7.4.6 and~7.4.12, pp.~360--361 and
365--366, Theorem~7.5.18, p.~380]{CisinskiCatLRChains29}
to \(\mathcal H\) and the whole""")
edit(33,'thm:rc42-boundary',799,800,'Lurie2009HigherTopos',r"""and Lurie's construction of a localization, first obtaining
small generation and then the reflector
\cite[Proposition~5.5.4.16, p.~483, and
Proposition~5.5.4.15, p.~482]{Lurie2009HigherTopos}.""")
edit(33,'thm:rc42-finite',1490,1491,'nilpotence',r"""is annihilated by \(MU\). The nilpotence theorem of
Devinatz, Hopkins and Smith, applied to its unit""")
edit(33,'thm:rc42-finite',1511,1511,'Theorem~7',r"""We use the thick subcategory argument of Hopkins and Smith
\cite[conventions before Definition~6, Theorem~7 and
the paragraph on generic properties, p.~3]{HopkinsSmith1998}.
Our subcategory is the whole category, the""")
edit(33,'thm:rc42-finite',1522,1522,'Proposition~1.1',r"""\cite[\S1.2, p.~11, before Proposition~1.1]{HopkinsSmith1998}.""")
for a,b,s,new in [(1227,1227,'effort' if 'effort' in source[0][1226] else 'Fable',
r"""  author={{GPT-6 Astra (OpenAI), ChatGPT Pro mode} and {Claude Fable 5.2 (Anthropic) at effort max}},"""),
(1231,1231,'AI-produced',r"""  note={AI-produced. Section 7 records the November 2026 division of proof and writing work. No human review is claimed},""")]:
    edit(0,'lem:sa47-labels',a,b,s,new)
diff=[];sites=[];scope=[]
for i,f in files.items():
    proposed=source[i].copy()
    last=0
    for a,b,label,old,new in sorted(edits[i]):
        assert a>last
        sites.append([label,f,a,b,old.rstrip().replace('\n',r'\n'),new.replace('\n',r'\n')])
        last=b
    for a,b,label,old,new in sorted(edits[i],reverse=True):
        proposed[a-1:b]=[new]
    diff.extend(difflib.unified_diff(source[i],''.join(proposed).splitlines(keepends=True),'a/'+f,'b/'+f))
    if not i:continue
    labs=[l for l in json.loads((book/'records'/('C2_'+str(i))/'receipt.json').read_text())['labels'] if ':f14-' not in l]
    pts=sorted((next(j for j,line in enumerate(source[i],1) if '\\label{'+l+'}' in line),l) for l in labs)
    for (a,l),(stop,_) in zip(pts,pts[1:]+[(len(source[i])+1,'')]):
        keys=set(k.strip() for group in re.findall(r'\\cite(?:\[[^\]]+\])?\{([^}]+)\}',''.join(source[i][a-1:stop-1])) for k in group.split(','))
        scope.append([l,f,a,','.join(sorted(keys)) or '—',','.join(str(t[0]) for t in edits[i] if t[2]==l) or '—'])
assert len(scope)==94
table('SCOPE.tsv','label file line citations_until_next_label proposed_lines',scope)
table('PATCHES.tsv','label file first last before after',sites)
table('BASE.tsv','file sha256',[(f,hashlib.sha256((book/f).read_bytes()).hexdigest()) for f in files.values()])
(here/'proposals.patch').write_text(''.join(diff))
