"""Integrate the checked interval statements, retaining the exact open scopes."""
from pathlib import Path
import csv, re, json, shutil, datetime, hashlib
b=Path(__file__).resolve().parents[1];work=Path('/workspace/scratch/09f3b1492ff9/work')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
assert not (b/'chapters/interval_generators.tex').exists(), 'One-time integration already applied'
s=(work/'localizers_next/interval_generation_section.tex').read_text()
s=s.replace(r'\section{Interval generators: factorization and recognition}',r'\chapter{Interval generators and their obstructions}').replace(r'\subsection{',r'\section{')
s=s.replace('This section separates the construction',r'\noindent\emph{Methods:} the small-object argument, the retract lemma, support, and equivariant vertex extension.'+'\n\n'+'This chapter separates the construction')
s=s.replace(r'TC_{\mathcal I}=\operatorname{wsat}(\mathcal H_{\mathcal I}),',r'TC_{\mathrm{cell},\mathcal I}=\operatorname{wsat}(\mathcal H_{\mathcal I}),')
s=s.replace('We omit the subscript when it is fixed.',r'We write \(TC=TC_{\mathrm{cell},\mathcal I}\) when the family is fixed, and put \(TC_{\mathrm{lift},\mathcal I}=l(F_{\mathcal I})\). The manuscript uses the lifting convention (Montpellier cote~105, fifth PDF page, archive footer~4, manuscript section p.~1); cellular saturation is kept separate here. No equality for a proper-class family is presumed.')
s=s.replace('[Exact content of E:DER\\_LOCALIZERS:B1]','[Interval-horn factorization]').replace('[Exact recognition equivalence of E:DER\\_LOCALIZERS:B2]','[Recognition of the prescribed weak equivalences]').replace('[E:DER\\_LOCALIZERS:B3 and the negative assertions of B2]','[The empty-object obstruction]').replace('[The wedge theorem of E:DER\\_LOCALIZERS:B11]','[One interval encoding a set of intervals]')
s=s.replace(r'\section{The recognition condition}',r'''\section{The recognition condition}

Grothendieck states the following equivalence in \emph{Les D\'erivateurs},
XIX, equations~(2.2)--(2.4), manuscript p.~13 (Montpellier cote~157-5,
scan~625). His equations~(2.6)--(2.8), manuscript pp.~14--15, distinguish
the additional small-generation condition \cite{GrothendieckDerivateursXIX}.
The equivalence is used for any two weak factorization systems with
the indicated preliminary inclusions; it is not restricted to the
cellular construction when another construction supplies those systems.
''')
s=s.replace('This proves equality of the two $TC$ classes; their right lifting\nclasses are equal as well.','This proves equality of the two $TC$ classes; their right lifting\nclasses are equal as well. Both interval families are sets, so\nTheorem~\\ref{thm:interval-factorization} identifies each cellular class\nwith its left lifting class. The same wedge equality therefore holds\nunder the manuscript\'s lifting convention.')
start=s.index('In particular, \\emph{if} an independent theorem')
s=s[:start]+r'''The proposition replaces any set of allowed interval generators by one
interval. It does not by itself prove that such a set generates all
monomorphisms in a prescribed localizer.

The factorization methods and cylinder argument above are Cisinski's
\cite{Cisinski2006}: \S\S1.2.21--1.2.23, pp.~15--16;
Proposition~1.2.27 and Remark~1.2.29, pp.~17--18;
Examples~1.3.8--1.3.9, pp.~26--27; and Lemma~1.4.13,
pp.~56--57. The elementary support and wedge deductions are assembled
from these methods, without a claim of priority.
'''
e=(work/'localizers_extensions/interval_obstructions_section.tex').read_text()
e=e.replace('[Support obstruction; E:DER\\_LOCALIZERS:B12]','[Support obstruction]').replace('[Equivariant failure; E:DER\\_LOCALIZERS:B13]','[Equivariant failure]').replace('[The total clause of E:DER\\_LOCALIZERS:B10]','[All intervals for the total simplicial localizer]')
start=e.index('Let $\\mathcal E=');end=e.index(r'\subsection{The support obstruction',start)
e=e[:start]+r'We retain the two classes $TC_{\mathrm{cell}}$ and $TC_{\mathrm{lift}}$ defined above, for an arbitrary class of sectioned intervals.'+'\n\n'+e[end:]
e=e.replace('The same application already\nappears in the earlier AI-run entry B13; this exposition supplies its\nfull proof and does not claim novelty.','The same application appears in the inherited AI material; this\nexposition supplies its full proof and does not claim novelty.')
e=e.replace('It concerns the componentwise product\ninterpretation in B13','It concerns the componentwise product\ninterpretation in the manuscript (cote~105, twentieth PDF page,\narchive footer~19, manuscript section p.~8)')
e=e.replace('This proves only the total-localizer clause of B10.','This computes the total-localizer case.').replace('the asserted identification','an identification')
# Keep formulas in the requested LaTeX delimiters throughout the new fragments.
def math_delimiters(t):
 parts=re.split(r'(?<!\\)\$',t);assert len(parts)%2==1
 return ''.join(x if i%2==0 else r'\('+x+r'\)' for i,x in enumerate(parts))
s=math_delimiters(s);e=math_delimiters(e)
(b/'chapters/interval_generators.tex').write_text(s)
(b/'chapters/interval_obstructions.tex').write_text(e)
t=b/'TOME.tex';z=t.read_text().replace(r'\input{chapters/adjunctions_exact_squares}',r'\input{chapters/adjunctions_exact_squares}'+'\n'+r'\input{chapters/interval_generators}'+'\n'+r'\input{chapters/interval_obstructions}')
z=z.replace('its remaining material on localizers,\ncoefficients, paths, and finite categorical models','its remaining material on coefficients, paths,\nand further localizer and finite-model questions')
z=z.replace('and base-change theorems with their exact mate orientations.','and base-change theorems with their exact mate orientations. The interval\nchapter uses Grothendieck\'s recognition criterion and Cisinski\'s\nsmall-object, test-category and equivariant constructions; it gives\nexplicit obstructions for support and group actions.')
z=z.replace(r'\end{enumerate}'+'\n\n'+r'\tableofcontents',r'''\item Interval factorization does not imply recognition of the prescribed
weak equivalences. The support and equivariant examples survive every
choice of sectioned intervals; for the total simplicial localizer the
exact left class consists of monomorphisms preserving emptiness. See
Proposition~\ref{prop:interval-recognition},
Theorems~\ref{thm:delta-arrow-support-obstruction},
\ref{thm:equivariant-all-intervals-fail}, and
\ref{thm:total-simplicial-intervals},
pp.~\pageref{prop:interval-recognition}--\pageref{thm:total-simplicial-intervals}.
\end{enumerate}

\tableofcontents''')
t.write_text(z)
with (b/'TOME_references.bib').open('a') as f:f.write(r'''
@book{Cisinski2006,
 author={Denis-Charles Cisinski},
 title={Les pr\'efaisceaux comme mod\`eles des types d'homotopie},
 series={Ast\'erisque}, volume={308}, year={2006},
 publisher={Soci\'et\'e Math\'ematique de France},
 url={https://www.numdam.org/item/AST_2006__308__R1_0/},
 note={Exact statements and proof passages used are recorded in the provenance table}
}
@misc{GrothendieckDerivateursXIX,
 author={Alexander Grothendieck}, title={Les D\'erivateurs, chapitre XIX},
 year={1990--1991},
 howpublished={Montpellier manuscript, cote 157-5, manuscript pp.13--15, scans625--627},
 url={https://grothendieck.umontpellier.fr/157-5.pdf},
 note={Equations (2.2)--(2.8), recognition and small generation}
}
''')
# Extract exactly the printed statement bodies, not paraphrases of the input.
pat=re.compile(r'\\begin\{(lemma|proposition|corollary|theorem)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
stmts={m[2]:{'env':m[0].title(),'title':m[1],'body':m[3].strip()} for m in pat.findall(s+'\n'+e)}
assert len(stmts)==8, len(stmts)
inv=list(csv.DictReader((b/'INVENTORY.tsv').open(),delimiter='\t'));fields=list(inv[0]);byid={r['source_id']:r for r in inv}
complete={'B2':['prop:interval-recognition','prop:interval-empty-obstruction'],'B3':['prop:interval-empty-obstruction'],'B12':['prop:all-intervals-preserve-support','thm:delta-arrow-support-obstruction'],'B13':['thm:equivariant-all-intervals-fail']}
reasons={
 'B2':'The recognition equivalence is exactly Grothendieck XIX (2.4). The three negative substitutions use the proved total-localizer example instead of the inherited pointer to B4; that pointer is not treated as a proof of B4.',
 'B3':'The total simplicial localizer is explicitly set-generated; the empty-object obstruction is valid for both cellular and lifting conventions and for every interval family.',
 'B12':'The support claim and strict-test counterexample are proved for both conventions. The inherited reference to the separate non-total B10 theorem is not used or certified.',
 'B13':'The exact componentwise convention was checked on cote105 twentieth PDFpage footer19. Cisinski supplies the chaotic regular-action nerve; the all-horn lift and no-fixed-vertex obstruction verify the entire finite-base example and extend it to any nontrivial small group.'}
for key,labels in complete.items():
 r=byid['E:DER_LOCALIZERS:'+key];r.update(statement='\n\n'.join(stmts[x]['body'] for x in labels),place='Chapter 3',printed_label=labels[0],status='proved',checks='Distinct-worker targeted checks and root source/proof review; see records/intervals and CHECK_EVENTS.tsv. '+now,credited_to='Grothendieck XIX (2.4); Cisinski2006 at the exact provenance loci; inherited AI application separately credited',reason=reasons[key],processing_state='decided at literal mathematical scope; chapter production pending')
for key,scope in [('B1','Proper-class lifting convention is not proved by the cellular factorization argument; the omitted earlier-run definition remains unavailable.'),('B11','The set-wedge theorem is proved under both conventions; its application to the set claimed by the unproved non-total B10 remains unresolved.'),('B10','Only the total-localizer clause is proved, including countable generators; the non-total aspherical-core and properness assertions remain unproved.')]:
 byid['E:DER_LOCALIZERS:'+key]['processing_state']='partial proof only; '+scope
for i,(label,q) in enumerate(stmts.items(),1):
 inv.append(dict(zip(fields,[f'B-PRINTED-INTERVAL-{i:02d}','printed statement',label,q['env'].lower(),q['body'],'Chapter 3',label,'known, cited' if label=='prop:interval-recognition' else 'proved','Targeted proof reviews and exact primary reads; see records/intervals. '+now,'Human methods and exact recognition source as in PROVENANCE.tsv; current AI proof assembly','Consolidated statement; the associated indexed scopes and partial dependencies are separately recorded.','mathematically checked; chapter production pending',q['title']])))
with (b/'INVENTORY.tsv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(inv)
prov=list(csv.DictReader((b/'PROVENANCE.tsv').open(),delimiter='\t'));pf=list(prov[0]);number={k:i for i,k in enumerate(stmts,1)}
def add(label,names,sources,locators,new,read,checker,at):
 q=stmts[label]
 prov.append(dict(zip(pf,[f"{q['env']} 3.{number[label]} ({q['title']}) [{label}]",'uses',names,sources,locators,new,read,checker,at])))
for r in csv.DictReader((work/'localizers_next/HUMAN_CREDIT_CHECK.tsv').open(),delimiter='\t'):
 label=re.search(r'\[([^]]+)\]$',r['statement'])[1]
 add(label,r['names'],r['sources'],r['locators'],r['new_and_whose'].replace('GPT-6 Astra,','GPT-6 Astra (OpenAI), ChatGPT Pro mode,'),r['read']+' Root read the same primary text passages on 2026-12-10.', 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; supplementary_inventory, distinct from interval writer',r['checked_at'])
add('prop:interval-recognition','Grothendieck','Les Dérivateurs XIX, Montpellier cote157-5','Equations(2.2)–(2.4), ms13 scan625; (2.6)–(2.8), ms14–15 scans626–627','Exact human theorem; proof exposition by GPT-6 Astra (OpenAI), ChatGPT Pro mode; earlier DER_LOCALIZERS B2 credited as inherited AI material.','Supplied primary French text read by derivator_primary_sources and root, 2026-12-10; no new XIX optical comparison claimed.','GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; derivator_primary_sources, distinct from base-section writer',now)
for label,loc,new in [
 ('prop:all-intervals-preserve-support','Cisinski2006 Remark1.2.20p15; Grothendieck cote105 PDFpage20/footer19 case(a,b)','Subterminal lifting argument, root proposal expanded and checked by derivator_primary_sources; inherited AI B12. No exact human theorem match or novelty asserted.'),
 ('thm:delta-arrow-support-obstruction','Cisinski2006 Cor4.1.22p181; 4.3.1–3p190; Th4.2.15p186;Th4.3.24p196;Cor2.1.21p91;Th2.1.42p100','Explicit strict-test and support calculation from inherited AI B12; root proposal expanded by derivator_primary_sources. The source theorems, not the AI row, supply human provenance.'),
 ('thm:equivariant-all-intervals-fail','Cisinski2006 Lem3.4.56p171 and Prop3.4.57pp171–172; Cor1.4.22pp61–62; Cor2.1.21p91; Grothendieck cote105 PDFpage20/footer19 case(b)','Cisinski chaotic nerve with new exposition of inherited AI B13 all-horn argument, generalized to any nontrivial small group; root proposal expanded by derivator_primary_sources.'),
 ('thm:total-simplicial-intervals','Cisinski2006 small-object argument1.2.23p16; simplicial boundary-cell method Lem2.3.2pp107–108','Exact total-case classification and countable generators; root argument, independently proved by alpoge_source_audit before reading the draft, exposition by derivator_primary_sources; inherited AI B10 total clause only.')]:
 add(label,'Cisinski; Grothendieck' if label!='thm:total-simplicial-intervals' else 'Cisinski','Cisinski, Astérisque308(2006); Grothendieck, Montpellier cote105' if label!='thm:total-simplicial-intervals' else 'Cisinski, Astérisque308(2006)',loc,new,'Exact primary text passages read by writer and root; source crosswalk in records/intervals/extensions/SOURCE_READS.tsv. Cote105 case(b) and convention page directly inspected visually.','GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root targeted review, after the proposed argument; separate blind total-case review by alpoge_source_audit',now)
prov.append(dict(zip(pf,['paper','rests_on','Grothendieck; Cisinski','Grothendieck Les Dérivateurs XIX; Cisinski Astérisque308(2006)','XIX(2.4)ms13; Cisinski1.2.23p16,3.4.56p171,4.1.22p181','Interval chapter consolidates inherited AI questions with explicit proofs; no priority claim.','Precise source loci read; records/intervals','GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root and distinct-agent source reviews at the stated scopes',now])))
with (b/'PROVENANCE.tsv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=pf,delimiter='\t');w.writeheader();w.writerows(prov)
p=b/'SOURCE_TIERS.tsv';tiers=list(csv.DictReader(p.open(),delimiter='\t'));tf=list(tiers[0])
for label in stmts:tiers.append(dict(zip(tf,[label,'a' if label=='prop:interval-recognition' else 'd','current printed statement only','a: primary manuscript/Cisinski/Hatcher passages individually inspected','Exact recognition source' if label=='prop:interval-recognition' else 'Compound explicit construction assembled from cited human methods; no priority claim','records/intervals; source crosswalks and bounded nearest-search records'])))
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=tf,delimiter='\t');w.writeheader();w.writerows(tiers)
p=b/'CHECK_EVENTS.tsv';events=list(csv.DictReader(p.open(),delimiter='\t'));ef=list(events[0])
for label in stmts:events.append(dict(zip(ef,[label,now,'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root','targeted proof check','Full proposed statement and proof read; primary source scopes checked. Cellular/lifting distinction retained. No mathematical defect found; no human expert review recorded.',''])))
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=ef,delimiter='\t');w.writeheader();w.writerows(events)
dest=b/'records/intervals';dest.mkdir(exist_ok=True)
for sub,target in [('localizers_next','base'),('localizers_convention','convention'),('localizers_extensions','extensions')]:
 for p in (work/sub).glob('*'):
  if p.is_file() and p.suffix in {'.md','.tsv','.json','.py'} and not p.name.startswith(('source-manifest','extracted_receipts')):
   q=dest/target/p.name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
(dest/'ROOT_REVIEW.md').write_text(r'''# Root review of the interval chapter

The root read the complete four-statement base proof and complete
four-statement extension proof. This is a targeted check after reading
the proposed arguments, not a blind reconstruction. The support and
equivariant mechanisms were first proposed by the root and independently
developed by the extension writer; their division of work is explicit.

The base proof's bounded generating set, horn composition, regular-cardinal
smallness, all three retract arguments, the empty-family wedge and general
disjoint pair were checked. Manuscript cote105 PDFpage5/footer4 was directly
inspected: its TC is the left lifting class. The base now names both
classes and does not assert their equality for a proper class.

The root read Grothendieck XIX scans625–627 in the supplied primary text:
the recognition equivalence is explicitly (2.4), not an unlocated result.
Cisinski's exact elementary methods and definitions were read at pp15–18,
26–27,52–54,56–57. The source's two Lawvere endpoints are interchanged in
our notation only; disjointness and the argument are unaffected.

For the extensions the root checked subterminal orthogonality for arbitrary
families, the Yoneda map in Delta×[1], the explicit appended-terminal
contraction of its simplex categories, the regular-action vertex extension
for all small groups, and the total-case right class and countable cell
generators. Cote105 PDFpage20/footer19 was visually read and explicitly
states the componentwise convention. Cisinski Cor1.4.22pp61–62,
Cor2.1.21p91, Th2.1.42p100, Lem3.4.56 and Prop3.4.57pp171–172,
Cor4.1.22p181, 4.3.1–6pp190–191 and Th4.3.24p196 were inspected at
their relevant statements; the diagram-localizer and chaotic-nerve proofs
were read. No fine-versus-underlying equivariance substitution is made.

No proof of the non-total B10 is asserted. B1's arbitrary-family lifting
clause and B11's application to the claimed B10 set remain explicit
unresolved scopes. B12's reference to that separate theorem is not treated
as evidence for it. No human peer review or formal certificate is claimed.
'''+f'\nCompleted: {now}\n')
(b/'records/INTERVAL_ADMISSION_COUNTS.json').write_text(json.dumps({'at':now,'new_index_decisions':4,'total_index_decisions':31,'new_printed_statements':8,'total_printed_statements':34,'inventory_rows':len(inv),'chapter_production':'pending compile and visual sample'},indent=2)+'\n')
with (b/'LITERATURE.tsv').open('a') as f:
 f.write('Cisinski2006\ta\tTOME_references.bib\trecords/intervals; PROVENANCE.tsv\tExact recorded statements and proof passages only\nGrothendieckDerivateursXIX\ta\tTOME_references.bib\trecords/intervals/convention/SOURCE_READS.tsv\tEquations(2.2)–(2.8), ms13–15\n')
print({'new_statements':len(stmts),'inventory_rows':len(inv),'indexed_decisions':sum(r['source']=='index' and bool(r['status']) for r in inv)})
