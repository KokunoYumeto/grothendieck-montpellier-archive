"""Admit the exact B5 and B8 mathematical scopes after distinct-worker review."""
from pathlib import Path
import csv,re,json,datetime,hashlib,shutil
b=Path(__file__).resolve().parents[1];work=Path('/workspace/scratch/09f3b1492ff9/work/localizers_generators')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
def math(t):
 parts=re.split(r'(?<!\\)\$',t);assert len(parts)%2==1
 return ''.join(v if i%2==0 else r'\('+v+r'\)' for i,v in enumerate(parts))
assert not (b/'chapters/two_endpoints.tex').exists()
s=math((work/'two_endpoints_section.tex').read_text()).replace(r'\subsection{',r'\section{')
s=s.replace("Quillen's theorem in Cisinski's Theorem~2.1.42, p.~100,", "Quillen's theorem in Cisinski's Theorem~2.1.42, p.~100,\n\\cite{Cisinski2006}")
(b/'chapters/two_endpoints.tex').write_text(s)
t=math((work/'cisinski_comparison_section.tex').read_text()).replace(r'\subsection{',r'\section{')
t=t[t.index(r'\section{'):]
pos=t.index('\n',t.index(r'\section{'))
t=t[:pos]+r'''
\begin{remark}[Cisinski's two texts]
\label{rem:cisinski-book-thesis}
'''+t[pos+1:]+r'''
\end{remark}
These are comparisons of the statements and their hypotheses in
Cisinski's two primary texts \cite{CisinskiThesis2002,Cisinski2006}.
They neither assert a new version of his theorems nor replace the
separate completeness proof for a proposed family of interval horns.
'''
(b/'chapters/cisinski_comparisons.tex').write_text(t)
p=b/'TOME.tex';body=p.read_text()
body=body.replace(r'\newtheorem{counterexample}[theorem]{Counterexample}',r'''\newtheorem{counterexample}[theorem]{Counterexample}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\theoremstyle{plain}''')
body=body.replace(r'\input{chapters/complete_generators}',r'''\input{chapters/complete_generators}
\input{chapters/two_endpoints}
\input{chapters/cisinski_comparisons}''')
p.write_text(body)
with (b/'TOME_references.bib').open('a') as f:f.write(r'''
@phdthesis{CisinskiThesis2002,
 author={Denis-Charles Cisinski},
 title={Les pr\'efaisceaux comme mod\`eles des types d'homotopie},
 school={Universit\'e Paris VII}, year={2002},
 keywords={verified},
 annotation={Supplied primary thesis text read at Propositions2.2.38p69,2.2.44p71,4.4.22p139; Theorems2.3.4p74,5.1.10pp147--148,5.2.21pp157--158,B.2.10p238; Corollaries5.1.12p148,5.2.20p157. Root compared statements and printed arguments with the book on2026-12-10. No new optical comparison of the thesis is claimed.}
}
''')
pat=re.compile(r'\\begin\{(proposition|remark)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
stmts={m[2]:dict(env=m[0].title(),title=m[1],body=m[3].strip()) for m in pat.findall(s+'\n'+t)}
assert len(stmts)==2
spec=[('B5','prop:two-endpoint-simplicial-interval','proved','The two-ended prism generators give ordinary anodyne maps by Quillen completeness; the earlier acyclic category separates homology, and the terminal endpoint inclusion fails the single-section left lifting test.'),('B8','rem:cisinski-book-thesis','known, cited','All five named theorem pairs and the three recognition references have been compared in both primary texts; the different weak-fundamental scope and accessibility assumptions are retained. The maximal-homology clause is separately proved in Proposition3.11.')]
inv=tab(b/'INVENTORY.tsv');fields=list(inv[0]);byid={r['source_id']:r for r in inv}
for k,label,status,reason in spec:
 q=stmts[label]
 byid['E:DER_LOCALIZERS:'+k].update(statement=q['body'],place='Chapter 3',printed_label=label,status=status,checks='Distinct-worker root proof and exact-source review '+now+'; records/intervals/ENDPOINT_COMPARISON_REVIEW.md',credited_to='Cisinski and Quillen via Cisinski; Hatcher for the acyclic witness; current AI proof assembly separately credited',reason=reason,processing_state='decided at literal mathematical scope; chapter admission pending')
 inv.append(dict(zip(fields,[f'B-PRINTED-INTERVAL-{13 if k=="B5" else 14:02d}','printed statement',label,q['env'].lower(),q['body'],'Chapter 3',label,status,'Root targeted proof and source comparison '+now,'Human sources at exact provenance loci; GPT-6 Astra (OpenAI), ChatGPT Pro mode, current assembly',reason,'mathematically checked; whole-chapter admission pending',q['title']])))
write(b/'INVENTORY.tsv',inv)
prov=tab(b/'PROVENANCE.tsv');pf=list(prov[0])
for r in tab(work/'B5_PROVENANCE.tsv'):
 r['statement']='Proposition 3.13 (The two endpoints and the prescribed localizer) [prop:two-endpoint-simplicial-interval]'
 r['checked_by']=who+', distinct from section writer supplementary_inventory'
 r['checked_at']=now
 r['new_and_whose']+=' Writer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_inventory. Root independently checked the full argument and cited passages.'
 r['read']+=' Root read the same Cisinski passages and their proofs on2026-12-10; the Chapter1 witness and original cote105 panel were already directly checked.'
 if r['names']=='Hatcher':
  r['sources']='Allen Hatcher, Algebraic Topology (2002)'
  r['locators']='Example2.38p142'
 prov.append(r)
prov.append(dict(zip(pf,["Remark 3.14 (Cisinski's two texts) [rem:cisinski-book-thesis]",'uses','Cisinski','Les préfaisceaux comme modèles des types d’homotopie: thesis2002 and Astérisque308(2006)','Book3.4.25p157/Thesis4.4.22p139; Book4.2.15p186/Thesis5.1.10pp147–148; Book5.2.15p225/ThesisB.2.10p238; Book6.1.11p240/Thesis5.2.21pp157–158 andCor5.2.20p157; Book6.1.18pp242–243/ThesisCor5.1.12p148; Book1.3.47p46,1.3.61p51,1.4.3pp53–54/Thesis2.2.38p69,2.2.44p71,2.3.4p74','Exact human statements compared; no new theorem claimed. Current exposition by GPT-6 Astra (OpenAI), ChatGPT Pro mode; supplementary_inventory; inherited DER_LOCALIZERS B8 is AI material.','Both supplied primary text layers read at all listed statements and their printed arguments; root comparison completed2026-12-10. No exhaustive assertion about absent thesis counterparts.',who+', distinct from comparison writer',now])))
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv');tf=list(tiers[0])
for label in stmts:tiers.append(dict(zip(tf,[label,'d','current printed statement only','a: primary Cisinski book/thesis passages and earlier Hatcher locus','Compound comparison or explicit endpoint application; human components individually credited','records/intervals/ENDPOINT_COMPARISON_REVIEW.md'])))
write(b/'SOURCE_TIERS.tsv',tiers)
events=tab(b/'CHECK_EVENTS.tsv');ef=list(events[0])
for label,detail in [
 ('prop:two-endpoint-simplicial-interval','Checked prism small-generation passage, both left conventions, integral-homology vertex witness, and the correctly oriented single-endpoint lifting control. Read Cisinski1.3.13/15,2.1.2–5,2.1.41–42 and their printed proofs.'),
 ('rem:cisinski-book-thesis','Read and compared all five book/thesis statement pairs and all three recognition pairs. Preserved accessibility-at-outset difference, weak-fundamental scope difference, and the separate B4 lifting argument.')]:
 events.append(dict(zip(ef,[label,now,who,'targeted proof check',detail,''])))
write(b/'CHECK_EVENTS.tsv',events)
dest=b/'records/intervals/generators';dest.mkdir(parents=True,exist_ok=True)
for p in work.glob('*'):
 if p.is_file() and p.suffix in {'.md','.tsv','.json','.tex','.py'}:shutil.copy2(p,dest/p.name)
(b/'records/intervals/ENDPOINT_COMPARISON_REVIEW.md').write_text(f'''# Distinct-worker endpoint and source-comparison review

Completed {now} by {who}. Writer: supplementary_inventory, same model and setting in a separate context. This is a targeted review, not a blind re-proof or human review.

The root read the complete two-endpoint proof. The boundary prism set gives the classical anodyne class by Cisinski2.1.3–4; completeness uses Quillen's theorem2.1.42, whose local argument2.1.41 was read. The text correctly avoids relying on2.1.5 alone. Passage to all monomorphisms uses the cellular pushout-product calculation; all generator domains are finite. The homology counterexample uses the checked earlier finite category. For the one-endpoint control, every vertex of the lower map is forced to the terminal endpoint, hence its entire nerve map is constant. Its self-lifting square cannot split its proper inclusion. Both left conventions are covered.

The root read the complete source-comparison draft and each named primary pair, including the printed arguments. Book3.4.25/Thesis4.4.22 agree; Book4.2.15/Thesis5.1.10 agree with both inverse functors and accessibility; Book5.2.15/ThesisB.2.10 agree on cofibrations, weak equivalences and right properness. Book6.1.11 includes accessibility in its equivalent conditions, while Thesis5.2.21 assumes it; Corollary5.2.20 is separately accounted for. Book6.1.18 has the weak-fundamental scope absent from the cited thesis corollary; no exhaustive no-counterpart assertion is made. The recognition pairs1.3.47/2.2.38,1.3.61/2.2.44,1.4.3/2.3.4 were checked. The maximal-homology assertion is already established by the independent groupoid-lifting proof in the book.

Exact B5 and B8 scopes pass. The new statement bodies are extracted verbatim from the current authored TeX into the inventory. No main general open question is closed by this admission.
''')
receipt={'at_utc':now,'reviewer':who,'new_eids':['E:DER_LOCALIZERS:B5','E:DER_LOCALIZERS:B8'],'source_hashes':{n:hashlib.sha256((work/n).read_bytes()).hexdigest() for n in ['two_endpoints_section.tex','cisinski_comparison_section.tex']},'total_index_decisions':35,'total_printed_statements':40,'chapter_admission':'pending B10 and final production'}
(b/'records/intervals/ENDPOINT_COMPARISON_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
with (b/'LITERATURE.tsv').open('a') as f:f.write('CisinskiThesis2002\ta\tTOME_references.bib\trecords/intervals/ENDPOINT_COMPARISON_REVIEW.md\tExact theorem statements and printed arguments compared with the book\n')
print(json.dumps(receipt,indent=2))
