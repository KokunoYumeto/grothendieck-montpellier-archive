# Template amended after the02:35 distinct review and the single-label consolidation; original receipts preserve the earlier hashes.
"""Integrate the independently reviewed all-interval theorem at its exact scope."""
from pathlib import Path
import csv, re, json, hashlib, datetime, shutil

b=Path(__file__).resolve().parents[1]
work=Path('/workspace/scratch/09f3b1492ff9/work/localizers_nontotal')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def tab(p): return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
def math(t):
    parts=re.split(r'(?<!\\)\$',t);assert len(parts)%2==1
    return ''.join(v if i%2==0 else r'\('+v+r'\)' for i,v in enumerate(parts))

assert not (b/'chapters/aspherical_core.tex').exists()
s=math((work/'all_intervals_aspherical_core.tex').read_text())
s=s.replace('The corresponding\nstatements for simplicial sets follow',r'\cite{Cisinski2006}. The corresponding'+'\nstatements for simplicial sets follow')
s=s.replace('whose collapse','whose collapse')
s=s.replace('Properness here has Cisinski', 'For the total localizer, Theorem~\\ref{thm:total-simplicial-intervals}\ninstead gives, under both left-class conventions,\n\\[\n TC_{\\mathrm{all}}=\\{K\\hookrightarrow L:\n               K=\\varnothing\\Longleftrightarrow L=\\varnothing\\}.\n\\]\nProperness here has Cisinski',1)
s=s.replace('pp.~1328--1329, construct',r'pp.~1328--1329, \cite{Bousfield1997} construct')
s=s.replace('pp.~2415--2416, give',r'pp.~2415--2416, \cite{Bousfield2001Telescopic} give')
s=s.replace("the preceding section's separate computation", "Theorem~\\ref{thm:total-simplicial-intervals}'s separate computation")
s+=r'''
\begin{corollary}[One separating interval for the aspherical core]
\label{cor:single-core-interval}
Under the five assumptions, let
\(\{(I_\lambda,e_\lambda)\}_{\lambda\in S}\) be a set of allowed
sectioned intervals.  Form its coproduct in pointed presheaves,
\[
       (I,e)=\bigvee_{\lambda\in S}(I_\lambda,e_\lambda).
\]
Then \(I\times X\to X\) belongs to \(W\) for every \(X\), and
\[
 TC_{\{(I,e)\}}=TC_{\{(I_\lambda,e_\lambda)\}_{\lambda\in S}},
 \qquad
 F_{\{(I,e)\}}=F_{\{(I_\lambda,e_\lambda)\}_{\lambda\in S}}.
\]
If some \(I_\lambda\) has a second section disjoint from \(e_\lambda\),
then \(I\) has a second section disjoint from \(e\).
More generally, any two disjoint global sections of a summand remain
disjoint after composition with its inclusion into \(I\).  Thus an
underlying separating interval remains separating even when its
chosen base section is not one of that pair.

For every non-total accessible fundamental localizer \(\mathcal W\),
there is a sectioned simplicial set \((J,e)\) with a second section
disjoint from \(e\), whose collapse belongs to \(W=\mathcal W_\Delta\),
such that, for \(V=(\mathcal W_{\mathrm{asph}})_\Delta\),
\[
 TC_{\mathrm{cell},\{(J,e)\}}=
 TC_{\mathrm{lift},\{(J,e)\}}=C\cap V,
 \qquad F_{\{(J,e)\}}=\operatorname{Fib}_V.
\]
The interval depends on \(\mathcal W\). Its collapse is universally
\(W\)-aspherical. For the total simplicial localizer, the separating interval
\(\Delta^0\amalg\Delta^0\), with either chosen endpoint,
realizes the full class computed in
Theorem~\ref{thm:total-simplicial-intervals}.
\end{corollary}

\begin{proof}
The assertion for a general set is Proposition~\ref{prop:interval-wedge}.
For the non-total simplicial application, apply it to the set of sectioned
intervals selected in Theorem~\ref{thm:all-intervals-aspherical-core}.
It includes \((\Delta^1,0)\); the other endpoint gives a second section
disjoint from the common wedge section. The proposition gives universal
asphericity and equality of both left classes and the right class.
For the total case, Theorem~\ref{thm:total-simplicial-intervals}
already proves that the single interval \(\Delta^0\amalg\Delta^0\)
with either endpoint realizes the whole class. Its two endpoint
sections are disjoint, and its collapse is universally weak for
the total localizer.
\end{proof}
'''
(b/'chapters/aspherical_core.tex').write_text(s)
p=b/'TOME.tex';body=p.read_text().replace(r'\input{chapters/cisinski_comparisons}',r'\input{chapters/cisinski_comparisons}'+'\n'+r'\input{chapters/aspherical_core}');p.write_text(body)

pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
stmts={m[2]:dict(env=m[0].title(),title=m[1],body=m[3].strip()) for m in pat.findall(s)}
assert len(stmts)==6
labels=list(stmts);numbers={label:f'3.{15+i}' for i,label in enumerate(labels)}
inv=tab(b/'INVENTORY.tsv');fields=list(inv[0]);byid={r['source_id']:r for r in inv}
core='thm:all-intervals-aspherical-core';single='cor:single-core-interval'
byid['E:DER_LOCALIZERS:B10'].update(statement=stmts[core]['body'],place='Chapter 3',printed_label=core,status='proved',checks='Distinct-worker root full proof/source review; exact final draft reread '+now+'; records/intervals/nontotal/ROOT_REVIEW.md',credited_to='Cisinski; Grothendieck; Quillen via Cisinski; Bousfield for the stated nullification/properness antecedents',reason='Uniform aspherical generation in every slice proves completeness for a genuine set of sectioned intervals; mapping localizers detect contractible fibres. The total exception is included explicitly and refers to its earlier proof.',processing_state='decided at literal mathematical scope; chapter admission pending')
wedge_body=next(m[3].strip() for m in pat.findall((b/'chapters/interval_generators.tex').read_text()) if m[2]=='prop:interval-wedge')
byid['E:DER_LOCALIZERS:B11'].update(statement=stmts[single]['body'],place='Chapter 3',printed_label=single,status='proved',checks='Existing distinct-worker wedge review; all-interval theorem reviewed '+now+'; application awaiting final distinct-worker delta check',credited_to='Cisinski set-based framework; current AI wedge proof and its explicit application',reason='The previously proved wedge theorem covers the general presheaf assertion. The aspherical-core theorem supplies the required set, and the added corollary proves its separating single-interval application, including the total exception.',processing_state='mathematical conclusion assembled; distinct-worker application check and chapter admission pending')
reasons={
core:'Uniform slice generation, section spaces and the mapping-localizer criterion prove both classes and their properness equivalence, with the total case explicitly separated.',
'lem:uniform-aspherical-set':'Cisinski Lemma6.1.6 gives one set valid in every slice;6.1.9 and3.4.25 give generation by collapses. Non-totality supplies vertices.',
'lem:sections-over-selected-base':'Every selected-vertex evaluation of the section space is an ordinary trivial fibration. Fibrewise ordinary equivalence and product stability give the claimed V-equivalence.',
'lem:pullback-localizer-completeness':'The pullback class satisfies all localizer axioms and contains the ordinary slice localizer; regularity and uniform generation apply before weak-fibration recognition.',
'lem:mapping-localizer-kan':'The mapping class satisfies all localizer axioms, including transfinite closure. Generation puts V inside it; the identity self-map is homotopic to a constant.',
single:'The previously checked wedge construction encodes the proved set without changing either left class or the right class; a Delta1 summand supplies a disjoint second endpoint.'}
for i,(label,q) in enumerate(stmts.items(),15):
    inv.append(dict(zip(fields,[f'B-PRINTED-INTERVAL-{i:02d}','printed statement',label,q['env'].lower(),q['body'],'Chapter 3',label,'proved','Root distinct-writer targeted proof and source check '+now if label!=single else 'Root application of the separately checked wedge and core theorems; distinct-worker delta requested','Human inputs credited at exact provenance loci; GPT-6 Astra (OpenAI), ChatGPT Pro mode, current assembly',reasons[label],'mathematically checked; whole-chapter admission pending',q['title']])))
write(b/'INVENTORY.tsv',inv)

prov=tab(b/'PROVENANCE.tsv');pf=list(prov[0])
for r in tab(work/'PROVENANCE.tsv'):
    old=r['statement']
    label=next((x for x in labels if old.startswith(x)),core)
    if old=='set J0 and A0=l(F0)':label=core
    q=stmts[label]
    r['statement']=f"{q['env']} {numbers[label]} ({q['title']}) [{label}]"
    r['role']='idea' if old.startswith('source context') else 'uses'
    r['checked_by']=who+', distinct from section writer derivator_primary_sources'
    r['checked_at']=now
    r['new_and_whose']+=' Current assembly: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; derivator_primary_sources. Root added only the total-case statement cross-reference and the separately listed wedge application.'
    r['read']+=' Root read the full proof and exact Cisinski/Grothendieck primary passages; final clarified draft reread '+now+'. Root also read Bousfield1997 Th4.4/§4.5 pp1328–1329 and Bousfield2001 Th9.9/Rem9.11 pp2415–2416, including their printed proofs. Referenced earlier proofs in those papers are not thereby claimed as independently audited.'
    prov.append(r)
prov.append(dict(zip(pf,[f'Corollary 3.20 (One separating interval for the aspherical core) [{single}]','uses','Cisinski','Cisinski2006; the present explicitly proved wedge construction','Lem6.1.6 pp238–239;Prop6.1.8–9 p239;present Prop3.4 and Th3.15','Application by '+who+'; direct use of the separately checked wedge and core results; no novelty claim','Primary inputs read at the listed loci; own result application written explicitly','Distinct-worker application check requested; not yet certified',now])))
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv');tf=list(tiers[0])
for label in labels:tiers.append(dict(zip(tf,[label,'d','current printed statement only','a: primary Cisinski, Grothendieck and Bousfield passages','Compound explicit horn-class statement assembled from named human results; no whole-source or novelty claim','records/intervals/nontotal/NEAREST_KNOWN_SEARCH.md; ROOT_REVIEW.md'])))
write(b/'SOURCE_TIERS.tsv',tiers)
events=tab(b/'CHECK_EVENTS.tsv');ef=list(events[0])
for label in labels:
    events.append(dict(zip(ef,[label,now,who,'targeted proof check' if label!=single else 'explicit application, distinct check pending',reasons[label],''])))
write(b/'CHECK_EVENTS.tsv',events)
dest=b/'records/intervals/nontotal';dest.mkdir(parents=True,exist_ok=True)
for p in work.iterdir():
    if p.is_file():shutil.copy2(p,dest/p.name)
(dest/'ROOT_REVIEW.md').write_text(f'''# All-interval aspherical-core theorem: distinct-worker review

Reviewer: {who}, distinct from derivator_primary_sources, who wrote the main proof. The first complete mathematical and source review was acknowledged by 2026-12-10 02:28:28 UTC; its exact completion second is not reconstructed. The clarified final draft was reread at {now}. This is a targeted full proof/source review, not a blind reconstruction or human verification.

The uniform set is genuinely uniform over all slices by Cisinski6.1.6. Its enlargement by the simplices preserves generation, and non-totality excludes the empty aspherical object. The set of all its vertices is small, boundary horns reduce the entire horn family to a set, and the usual small-object argument therefore applies without a proper-class assumption. Every permitted horn is V-weak by the written product/pushout triangle.

The section-space step uses every vertex, not one globally chosen vertex. Evaluation gives ordinary trivial fibrations on fibres. Both its source and target over the selected base are Kan fibrations; the ordinary fibrewise criterion works over a non-Kan base by right properness over each simplex and the regular local criterion3.4.47. The pullback class satisfies every localizer axiom. It contains ordinary equivalences by Kan right properness, and only then is regularity invoked through3.4.16/14. Uniform slice generation and6.1.1 prove weak V-fibrancy. The universal consequence for p in V is written out using a V-trivial-cofibration/V-fibration factorization.

The mapping-localizer argument checks the contravariant axioms, the Kan fibration calculation for mapping objects, the section and homotopy for a trivial fibration, and transfinite inverse towers of trivial fibrations. Generation by collapses gives V containment without assuming horn completeness. Applying this to a V-aspherical F0-fibrant Z puts its identity self-map in the component of a constant map. Thus the fibres are ordinarily contractible. The final comparison is explicitly between p and id_Y in the slice; it proves p is an ordinary trivial fibration. The retract argument then supplies completeness, and the two sandwiches cover both left-class conventions and the entire proper-class family.

Equality of weak-monomorphism classes forces equality of localizers by mono/TF factorization. The fundamental/simplicial correspondence and Cisinski6.1.11 then give the properness equivalence. The total exception has its separate previously checked proof and is now part of the printed theorem statement. Root read Cisinski6.1.1,6.1.6–11,3.4.14/16/25/47,4.2.15,4.3.2/3/6/24 and1.5.18 at their exact statements and used arguments. The ordinary Kan theorem is credited to Quillen through Cisinski2.1.42; no original Quillen proof is claimed for this section.

For nearest-known work, root read Bousfield1997 Th4.4 and§4.5 pp1328–1329, and Bousfield2001 Th9.9 andRem9.11 pp2415–2416, including their printed proofs. These supply the expressly identified nullification/properness antecedents; no literal all-horn formula or absence from the literature is attributed to them. The agent's bounded search record is retained. The final wedge corollary is a root-written application and has a distinct-worker delta check requested separately. Chapter-level gates are not repeated here.
''')
with (b/'TOME_references.bib').open('a') as f:
    bib=(work/'references.bib').read_text()
    for key in ['Bousfield1997','Bousfield2001Telescopic']:
        entry=re.search(r'@article\{'+key+r',.*?\n\}',bib,re.S).group(0)
        entry=entry.replace('\n author=', '\n keywords={verified},\n annotation={Primary text read at the exact loci recorded in records/intervals/nontotal/ROOT_REVIEW.md.},\n author=')
        f.write('\n'+entry+'\n')
with (b/'LITERATURE.tsv').open('a') as f:
    for key in ['Bousfield1997','Bousfield2001Telescopic']:f.write(key+'\ta\tTOME_references.bib\trecords/intervals/nontotal/ROOT_REVIEW.md\tPrimary statement and printed proof read at the exact source-context locus\n')
receipt={'at_utc':now,'reviewer':who,'new_eids':['E:DER_LOCALIZERS:B10','E:DER_LOCALIZERS:B11'],'application_distinct_check':'requested, pending','new_printed_statements':6,'index_decisions':sum(bool(x['status']) for x in inv if x['source']=='index'),'printed_statements':sum(x['source']!='index' and bool(x['status']) and x['printed_label']!='not printed' for x in inv),'source_sha256':hashlib.sha256((work/'all_intervals_aspherical_core.tex').read_bytes()).hexdigest(),'chapter_sha256':hashlib.sha256((b/'chapters/aspherical_core.tex').read_bytes()).hexdigest()}
(dest/'ROOT_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
