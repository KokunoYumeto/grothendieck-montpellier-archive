"""Integrate fully root-reviewed S7; preserve mathematics, history and scope."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re, shutil

R=Path(__file__).resolve().parents[1]
REC=R/'records/CH04_AXES_PRODUCTION_INTEGRATION_2026-12-06.json'
assert not REC.exists(), 'single-use integration'
def sha(b): return hashlib.sha256(b).hexdigest()
def balanced(s,i):
    assert s[i]=='{'
    depth=1;j=i+1
    while depth:
        if s[j]=='\\': j+=2;continue
        depth+=(s[j]=='{')-(s[j]=='}');j+=1
    return j
def entries(s):
    out={}
    for m in re.finditer(r'^@\w+\{([^,]+),',s,re.M):
        end=balanced(s,s.index('{',m.start()));raw=s[m.start():end]
        fs={}
        for f in re.finditer(r'^\s*(\w+)\s*=\s*\{',raw,re.M):
            a=f.end()-1;b=balanced(raw,a);fs[f[1].lower()]=raw[a+1:b-1]
        assert m[1] not in out
        out[m[1]]=(raw,fs)
    return out
def note_replace(raw,note):
    m=re.search(r'^\s*note\s*=\s*\{',raw,re.M);assert m
    a=m.end()-1;b=balanced(raw,a)
    return raw[:a+1]+note+raw[b-1:]
pins={
 'chapters/04_axes_geometry.tex':'aedfe1d4d56e5676b3914442b043f7ca6f4711b3538056210006a7883cc0ab4a',
 'chapters/04_axes_monodromy.tex':'61b1edfcfccd9c9373d657fa98c0456f4555bde87df9285ff818dff238ed0a5a',
 'chapters/04_axes_transfer.tex':'84514d7578a33219b6ee5ba9163acaf52184b8898d71e518108a8cc88c60e9c1',
 'TOME_references.bib':'f3b9e9097b6594d5b6d9d2cc81106340f4aa842b31a6a23337be64633a8a5c9a',
 'records/derivations/CH04_S7_INTEGRATION_FREEZE11_2026-12-06.json':'5fe08339c7071a3ef90e6c61951ed63f05206ddd040663d578ea1a6f7da38709',
 'records/derivations/CH04_S7_axes_new_bibliography_2026-12-06.bib':'f8c311ee91d5b3cf4dfef95896fb2de6c7e391d12a3a423d7e80ce1a040a9efb',
 'TOME.pdf':'5848d7e2c809bdc153f27664a1c2f0308d3d10bdf987ba36b275b55f44e0641b',
 'TOME_WITH_HIS_TEXT.pdf':'f66ec10771751aaa4a0c6a87daa15e82b9ddfb437083c70b6a17f32246556ece',
}
for p,h in pins.items(): assert sha((R/p).read_bytes())==h,p
B=R/'records/history/ch04_before_axes_integration_20261206';B.mkdir(exist_ok=False)
changed=['TOME_references.bib','LITERATURE.tsv','TOME.tex','chapters/04_standard_conjectures.tex','tools/resultslinks.sty','NOTATION.md','NEW_FINDINGS.md','DECISIVE_STEPS.md','REPORT.md']+list(pins)[:3]
baseline={}
for rel in changed+[n+'.'+ext for n in ['TOME','TOME_WITH_HIS_TEXT'] for ext in ['pdf','aux','log','bbl']]+['records/BUILD_REPORT.json']:
    p=R/rel;dst=B/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dst)
    baseline[rel]={'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())}

notes={
 'CH04-SGA7II':"Verified: Expos\'{e} XV, Theorem 3.4(i),(iii), pp.195--196; XVIII, Definition 5.2.2, p.282; XIX, Proposition 2.1, pp.331--332; XXI, Theorem 1.4 and its interpolation proof, pp.374--376; XXII, Theorem 3.1 and Corollary 3.2, p.410.",
 'CH04-MazurMessing1974':"Verified: front-matter Theorem 1, p.III, and the crystalline--de Rham comparison statement, p.VI. These are the integral comparison inputs used here.",
 'CH04-Katz2004Moments':"Verified: Theorem 1.4.6, p.535, and Sections 2.1.1--2.1.6, pp.539--541. The general-weight exponent in Lemma 2.1.5, p.541, is corrected in Proposition~\\ref{prop:ch04-katz-moment-exponent}; the weight-zero application is valid.",
 'CH04-Oort2014Lifting':"Verified: Theorem (8.3).1, p.29 of the author version. The base supplied by the theorem is a mixed-characteristic integral domain with the stated residue map.",
 'CH04-Olsson2011':"Verified: Section 2.1.4, p.299, and Lemma 2.1.8 with its proof, pp.299--300. The latter retains a specified ample line bundle on the special fibre, in every characteristic. The author version is dated 2011; the volume was published in 2012.",
 'CH04-deCataldoMigliorini2005':"Verified: Theorem 3.1.2(b),(c), pp.708--709, with the preceding Weil-operator and polarization conventions.",
}
frag=R/'records/derivations/CH04_S7_axes_new_bibliography_2026-12-06.bib'
fresh=entries(frag.read_text());bib=R/'TOME_references.bib';s=bib.read_text();old=entries(s)
assert not (old.keys()&fresh.keys()) and len(fresh)==10
newraw=[]
for key,(raw,fs) in fresh.items():
    newraw.append(note_replace(raw,notes[key]) if key in notes else raw)
existing_add={
 'CH03-Kunnemann1993':' Theorems 5.1--5.2, p.96, also supply the classical motivic Lefschetz decomposition and lowering factors used for the normalized all-degree calculation.',
 'CH03-BlochEGAIV31966':' Verified also: Proposition 8.9.1, p.34, and Proposition 8.10.5(xii), pp.37--38, for finite-presentation and properness descent.',
 'CH04-EGAIV4':' Verified also: Proposition 17.16.3(i), p.106, and Theorem 18.1.1, pp.109--110, for the required etale neighborhood and residue extension.',
 'BCE-SGA4XVI':' Verified also: Corollary 2.2, p.214, and Theorem 4.1, pp.232--233, for smooth-proper local constancy and comparison with complex cohomology.',
 'CH04-SGA5VII':' The same blow-up maps are used to identify the residual vanishing local system of the prescribed axes.',
}
for key,addition in existing_add.items():
    raw,fs=old[key];s=s.replace(raw,note_replace(raw,fs['note']+addition),1)
s+='\n'+'\n\n'.join(newraw)+'\n';bib.write_text(s)
current=entries(s)
lit=R/'LITERATURE.tsv'
with lit.open(newline='') as f: rd=csv.DictReader(f,delimiter='\t');cols=rd.fieldnames;rows=list(rd)
prior_lit={x['identifier']:dict(x) for x in rows};assert len(prior_lit)==len(rows)
uses={}
for rel in list(pins)[:3]:
    for m in re.finditer(r'\\cite\w*\*?(?:\s*\[[^\]]*\])*\s*\{([^}]+)\}',(R/rel).read_text()):
        for k in m[1].split(','): uses.setdefault(k.strip(),set()).add(rel)
assert set(uses)==set(fresh)|set(existing_add)
for row in rows:
    k=row['identifier']
    if k in existing_add:
        row['where_used']+='; '+'; '.join(sorted(uses.get(k,[])))
        row['how_used']+=existing_add[k]
        row['verification']+=' S7 exact prior-source review and bounded exposure are preserved in records/derivations/CH04_S7_INTEGRATION11_2026-12-06/CITATION_DELTA.json; this registration adds no new primary reading.'
for k,(raw,fs) in fresh.items():
    assert k not in prior_lit
    rows.append({'identifier':k,'authors':fs.get('author',fs.get('editor','')),'title':fs['title'],'date':fs['year'],'where_used':'; '.join(sorted(uses[k])),'how_used':fs.get('note',''),'url':fs.get('url','') or ('https://doi.org/'+fs['doi'] if fs.get('doi') else ''),'verification':'Verified at the exact opened scope recorded in the S7 source ledger09 and credit revision10; root mathematical/source review and exposure boundaries retained. See records/derivations/CH04_S7_INTEGRATION11_2026-12-06/CITATION_DELTA.json.'})
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=cols,delimiter='\t',lineterminator='\r\n');w.writeheader();w.writerows(rows);lit.write_bytes(buf.getvalue().encode())

links=[
 ('axestransferresultlink','E:VOL_III_A_MOTIVES_papers:thm-axes-transfer','465.2','thm:ch04-selected-axes','chapters/04_axes_geometry.tex'),
 ('axestransferresultlink','E:VOL_III_A_MOTIVES_papers:thm-axes-transfer','465.2','thm:ch04-axes-hodge-transfer','chapters/04_axes_transfer.tex'),
 ('axestransferresultlink','E:VOL_III_A_MOTIVES_papers:thm-axes-transfer','465.2','thm:ch04-axes-tate-transfer','chapters/04_axes_transfer.tex'),
 ('axesgramresultlink','E:VOL_III_A_MOTIVES_papers:lem-axes-gram','465.3','prop:ch04-axes-gram-polynomial','chapters/04_axes_geometry.tex'),
 ('axesmonodromyresultlink','E:VOL_III_A_MOTIVES_papers:lem-axes-monodromy','465.4','prop:ch04-axes-coherent-full-orthogonal','chapters/04_axes_monodromy.tex'),
 ('axesmonodromyresultlink','E:VOL_III_A_MOTIVES_papers:lem-axes-monodromy','465.4','prop:ch04-axes-moment-full-orthogonal','chapters/04_axes_monodromy.tex'),
 ('axestorusresultlink','E:VOL_III_A_MOTIVES_papers:lem-axes-torus','465.5','lem:ch04-axes-maximal-torus-open','chapters/04_axes_monodromy.tex'),
 ('axestorusresultlink','E:VOL_III_A_MOTIVES_papers:lem-axes-torus','465.5','prop:ch04-axes-density-and-spectrum','chapters/04_axes_monodromy.tex'),
 ('axespairtensorsresultlink','E:VOL_III_A_MOTIVES_papers:lem-axes-pairtensors','465.8','prop:ch04-axes-positive-diagrams','chapters/04_axes_transfer.tex'),
]
with (R.parent/'source/index/LIBRARY.tsv').open() as f: library={x['eid']:x for x in csv.DictReader(f,delimiter='\t')}
sty=R/'tools/resultslinks.sty';st=sty.read_text();seen=set()
for macro,eid,num,label,rel in links:
    meta=library[eid];assert meta['library_number']==num and not meta['survivor']
    if macro not in seen:
        assert ('\\newcommand{\\'+macro+'}') not in st
        st+='\\newcommand{\\'+macro+'}{\\resultlibrary{'+num+'}{'+meta['url'].replace('#','\\#')+'}}\n';seen.add(macro)
    p=R/rel;t=p.read_text();needle='\\label{'+label+'}';assert t.count(needle)==1
    t=t.replace(needle,needle+'\n\\'+macro+'{}',1);p.write_text(t)
sty.write_text(st)

p=R/'chapters/04_standard_conjectures.tex';s=p.read_text()
needle='\\textbf{An actual trace remainder.}'
insert=r'''\textbf{Prescribed axes and transfer.}
For every sufficiently large degree, a set of axes of exact norm
Dirichlet density one half has the prescribed rational algebraic
middle kernel, simultaneously for all coefficient primes and powers.
An exact Gram polynomial separates the forced classes; orthogonal
monodromy and a joint Frobenius torus remove the remaining invariants.
Hodge and Tate transfer have separate ambient hypotheses and apply
to positive rational product polarizations; see
Theorems~\ref{thm:ch04-selected-axes},
\ref{thm:ch04-axes-hodge-transfer} and
\ref{thm:ch04-axes-tate-transfer}.
\par\smallskip
'''
assert s.count(needle)==1;s=s.replace(needle,insert+needle,1)
outline=r'''
\paragraph{Proof mechanisms.}
\begin{enumerate}
\item Boundary projections separate each Lefschetz string and its
length, yielding every integral matrix unit without division.
\item Multiplication descends through an isogeny exactly when it
kills the finite kernel group scheme, which determines the inverse
denominator.
\item Duality cancels the affine restriction ranges; the remaining
compact-support kernel and middle tensor power give the trace formula.
\item Divisor-valued incidence detects the relevant odd cohomology;
closure on the smooth-axis blow-up absorbs the exceptional family
and identifies the constant part.
\item The normal-Chern Gram polynomial isolates the forced middle
classes. Two distinct monodromy arguments yield the full orthogonal
group; joint torus selection has exact density one half.
\item Rational pair tensors and algebraic coefficient extraction
give transfer. Explicit Lefschetz multipliers and a common-family
positive-ratio argument separately verify the ambient sign.
\end{enumerate}

'''
needle='\\input{chapters/04_integral_operators}';s=s.replace(needle,outline+needle,1)
s+='\n\\input{chapters/04_axes_geometry}\n\\input{chapters/04_axes_monodromy}\n\\input{chapters/04_axes_transfer}\n';p.write_text(s)
newfront=r'''\paragraph{Prescribed algebraic classes in a Lefschetz axis.}
Proved: for every sufficiently large degree in the stated abelian
setting and with the required parity, one set of exact norm Dirichlet
density one half has precisely the prescribed rational algebraic
middle Gysin kernel, simultaneously for all coefficient primes and
all powers. The exact normal-Chern Gram polynomial and two distinct
full-orthogonal monodromy proofs identify that set; see
Theorem~\ref{thm:ch04-selected-axes}, page~\pageref{thm:ch04-selected-axes},
and Proposition~\ref{prop:ch04-axes-density-and-spectrum},
page~\pageref{prop:ch04-axes-density-and-spectrum}.

\paragraph{Separate Hodge and Tate transfer.}
Proved under their respective ambient hypotheses: the selected axes
inherit Hodge-type positivity, or Tate spanning, on every power with
each positive rational product polarization. The Hodge statement
uses rational balanced tensors and two ambient-positivity arguments;
the Tate statement retains the exact finite field when identifying
cycle rank with pole order. See
Theorems~\ref{thm:ch04-axes-hodge-transfer} and
\ref{thm:ch04-axes-tate-transfer},
pages~\pageref{thm:ch04-axes-hodge-transfer} and
\pageref{thm:ch04-axes-tate-transfer}.

\paragraph{The weight in an approximate moment estimate.}
The general-weight error exponent printed in Katz's moment lemma
does not imply its conclusion: a rank-one Tate sheaf supplies a
counterexample. The sufficient exponent is $w/2-1/2$; the weight-zero
application remains valid. See
Proposition~\ref{prop:ch04-katz-moment-exponent},
page~\pageref{prop:ch04-katz-moment-exponent}.

\paragraph{Incidence restriction and smooth-axis constant parts.}
Proved under the stated algebraic-lowering hypothesis: incidence
Picard varieties have the three exact hyperplane restriction ranges,
and every pencil with smooth axis has ambient constant part in the
middle range. The assertion allows arbitrary special members and
retains the finite purely inseparable descent qualification of the
incidence formulation. See
Theorems~\ref{thm:ch04-incidence-hyperplane-restriction} and
\ref{thm:ch04-incidence-smooth-axis-fixed-part},
pages~\pageref{thm:ch04-incidence-hyperplane-restriction} and
\pageref{thm:ch04-incidence-smooth-axis-fixed-part}.
'''
front=R/'chapters/00_ch04_new_findings.tex';assert not front.exists();front.write_text(newfront)
t=R/'TOME.tex';s=t.read_text();needle='\\input{chapters/00_ch03_new_findings}\n';assert s.count(needle)==1;s=s.replace(needle,needle+'\\input{chapters/00_ch04_new_findings}\n');t.write_text(s)
updates={
 'NOTATION.md':'\n## Chapter 4: selected axes, 6 December 2026\n\nThe inherited full middle kernel V, forced K and residual W are written as ambient/forced/residual A,W,V in the selected-axis sections; V(r) is the weight-zero residual sheaf. The actual rational cycle image Alg is a Q-space, not its Q_l span. The raw normal-Chern polynomial q_j has inherited signed version P_j=(-1)^r q_j, and inherited ambient G_jk is Q_jk. Product polarizations are exactly sum alpha_a pr_a^* h_B with positive rational alpha_a. The pair-tensor twists use V(r). The inherited all-ample, critical-map and odd-incidence statements retain separate destinations; see the frozen S7 integration concordance.\n',
 'NEW_FINDINGS.md':'\n## Chapter 4 selected-axis production integration, 6 December 2026\n\nThe three complete, root-reviewed selected-axis sections and their two independent monodromy and ambient-positivity methods are now included in the production wrapper. The general-weight Katz exponent correction is included with its full counterexample and corrected estimate. Public front matter lists exact hypotheses and proof pages. Root mathematical/source review is complete for this target; dual-build and visual acceptance remain pending at this integration event. No all-ample, critical-equivalence or odd-incidence result is admitted through this event. See records/CH04_AXES_PRODUCTION_INTEGRATION_2026-12-06.json and the 111-destination concordance.\n',
 'DECISIVE_STEPS.md':'\n## Selected axes: production integration, 6 December 2026\n\nDecisive mechanisms: the exact signed normal-Chern Gram polynomial with one bound independent of the coefficient prime; full O monodromy by both coherent/crystalline and fourth-moment proofs; one joint maximal-torus choice of exact norm density one half; actual rational algebraic pair tensors and coefficient extraction; positive explicit string multipliers and the independent common-family ratio argument. The full root reviews, source comparison06, production freeze09, classical credit10 and integration concordance11 retain the arithmetic, characteristic-two and rationality controls. Katz Lemma 2.1.5 has an explicit rank-one weight-two counterexample, independently rerun from definitions by root. These prove the exact conditional target, with no assertion of the adjacent all-ample applications. Layout and complete chapter admission remain separate.\n',
 'REPORT.md':'\n### Selected-axis integration, 6 December 2026\n\nThe complete S7 geometry, monodromy and transfer sections have passed full root mathematical review and are integrated with ten verified primary bibliography additions, bounded locator updates, public proof-page pointers and nine printed results-library links. The 111 proposed occurrence destinations preserve all 2,491 census records and exact partial-match limits. This integration does not itself place those rows or admit Chapter 4. The next gate is the dual build and actual rendered review; S2 unrestricted independent reproof remains open.\n',
}
for rel,addition in updates.items():
    with (R/rel).open('a') as f:f.write(addition)
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
data={'utc':datetime.now(timezone.utc).isoformat(),'actor':'/root, GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; no human verification','pins':pins,'before':baseline,'after':{rel:{'bytes':(R/rel).stat().st_size,'sha256':sha((R/rel).read_bytes())} for rel in changed+['chapters/00_ch04_new_findings.tex']},'added_bibliography':list(fresh),'existing_locator_updates':existing_add,'literature_before_rows':len(prior_lit),'literature_after_rows':len(rows),'printed_link_plan':[dict(zip(['macro','eid','library_number','label','file'],x)) for x in links],'production_math_change':'none; result-link commands only','production_reading':'Root full geometry, full monodromy and full transfer review; credit10 geometry diff read; full integration11 report and citation delta read. Frozen reviews retain prior independent and exposed-source provenance.','build_status':'not yet run','visual_status':'not yet reviewed','inventory_admission':'none in this integration','chapter4_admission':False}
REC.write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'utc':data['utc'],'new_bibliography':len(fresh),'literature_rows':len(rows),'printed_links':len(links),'receipt_sha256':sha(REC.read_bytes())},indent=2))
