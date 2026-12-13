"""Close five inherited scopes using two span propositions and one reviewed delta."""
from pathlib import Path
import csv,datetime,hashlib,json,re,shutil
b=Path(__file__).resolve().parents[1]
w=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/nul')
d=Path('/workspace/scratch/09f3b1492ff9/work/derivator_basechange_delta')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');z.writeheader();z.writerows(rows)
    tmp.replace(p)
assert not (b/'chapters/span_axiom_crosswalk.tex').exists()
assert sha(w/'AXIOM_CROSSWALK.tex')=='da75eaf34e9fbe2f4560de41eb902091fe47726db9fc81fcd08101903aca2ec8'
assert sha(d/'BASECHANGE_COUNTERCONTROL.tex')=='26dd6b21388cd5cab12242466e2706b53bacdd4ecd67763acb84efc4a32c13ad'
s=(w/'AXIOM_CROSSWALK.tex').read_text()
s=s.replace('total-map formulation stated explicitly in the inherited\nDER\\_LOCALIZERS~A.3','total-map formulation used in this section')
s=s.replace('explicitly uses the total \\(f\\).', 'explicitly uses the total \\(f\\), \\cite{GrothendieckCote105}.')
s=s.replace('manuscript pages~16--18.', 'manuscript pages~16--18, \\cite{GrothendieckDerivateursXII,GrothendieckDerivateursXVI}.')
(b/'chapters/span_axiom_crosswalk.tex').write_text(s)
p=b/'TOME.tex';t=p.read_text();t=t.replace(r'\input{chapters/reversible_operations}',r'\input{chapters/reversible_operations}'+'\n'+r'\input{chapters/span_axiom_crosswalk}');p.write_text(t)
p=b/'TOME_references.bib';t=p.read_text();t=t.replace('Scans032 and040; original images viewed10December2026','Scans032,040,052 and053; original images viewed10December2026. For052 read the right-hand manuscript page17;053 is manuscript18. The crowded first cube glyph on052 is not claimed palaeographically resolved');p.write_text(t)

pat=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
def statements(x):return {m[2]:{'kind':m[0],'title':m[1],'body':m[3].strip()} for m in pat.findall(x)}
new=statements(s);assert len(new)==2
for n,q in enumerate(new.values(),24):q['number']=f'5.{n}';q['ordinal']=n
label2='prop:derivator-mate-orientation-control'
p=b/'chapters/adjunctions_exact_squares.tex';prior=p.read_text();oldbody=statements(prior)[label2]['body']
replacement=(d/'BASECHANGE_COUNTERCONTROL.tex').read_text()
replacement=replacement.replace('For complexes over a nonzero ring \\(k\\), choose \\(M=k[0]\\).','For complexes over a nonzero ring \\(k\\), choose \\(M=k[0]\\).\nThe derived-diagram examples are described by Groth,\nExample~1.2(2), p.~319, and Example~4.2(1), p.~355,\n\\cite{Groth2013}.')
start=prior.index(r'\begin{proposition}[The two orientations need not agree]')
end=prior.index(r'\end{proof}',start)+len(r'\end{proof}')
p.write_text(prior[:start]+replacement.rstrip()+prior[end:])
newbody=statements(replacement)[label2]['body']
allstm={}
for p in (b/'chapters').glob('*.tex'):allstm.update(statements(p.read_text()))

inv=tab(b/'INVENTORY.tsv');prov=tab(b/'PROVENANCE.tsv');tiers=tab(b/'SOURCE_TIERS.tsv');events=tab(b/'CHECK_EVENTS.tsv')
reasons={
 'prop:specified-span-totalizations':'The fibred totalization follows by opposition from the natural covariant homotopy-colimit theorem. The explicit sieve-cover tag functor is fully faithful left adjoint to augmentation; maps and homotopies are retained.',
 'prop:four-reverse-axioms':'All strict spans and morphisms are covered. Reversibility gives the three-clause cube; the degenerate span morphism recovers reverse excision. Original manuscript names were checked, with the total-map convention explicit.',
 label2:'Both unrestricted Kan comparisons fail on opposite empty pullback squares. Empty and singleton comma categories give initial→M and M→terminal, including finite sets and nonzero complexes.'}
for label,q in new.items():
    r={k:'' for k in inv[0]};r.update(row_id=f'B-PRINTED-PRIMARY-{q["ordinal"]:02d}',source='printed statement',source_id=label,kind=q['kind'],statement=q['body'],place='Chapter 5',printed_label=label,status='proved',checks='Distinct-writer root full proof and original-image review '+now+'; records/span_axioms/ROOT_REVIEW.md',credited_to='Grothendieck, Thomason and the precise human sources in provenance; present AI assembly separately credited',reason=reasons[label],processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label);inv.append(r)
for r in inv:
    if oldbody in r['statement']:r['statement']=r['statement'].replace(oldbody,newbody)
mapping={
 'E:DER_LOCALIZERS:A1':['prop:specified-span-totalizations'],
 'E:DER_LOCALIZERS:A3':['prop:four-reverse-axioms'],
 'E:DER_LOCALIZERS:A5':['thm:sphere-null-two-localizer','lem:seven-object-projective-plane','prop:four-reverse-axioms'],
 'E:DER_LOCALIZERS:A6':['prop:projective-generator-stable-class','prop:sphere-null-two-stable-defect'],
 'E:BISITE:F.3':[label2]}
for eid,labels in mapping.items():
    r=next(x for x in inv if x['source_id']==eid);assert not r['status']
    reason=reasons.get(labels[0], 'The exact previously proved stable Moore equality and the explicit P counterexample settle the displayed mathematical statement; the old phrase Part A.1 is a prompt cross-reference, not the now-proved span lemma.')
    if eid.endswith(':A5'):reason='The explicit Nul2 definition, all mapping-space components, BZ2 inclusion and exact seven-object P exclusion combine with the now-checked equivalence of all four historical axioms.'
    r.update(statement='\n\n'.join(allstm[x]['body'] for x in labels),place='Chapter 2' if eid=='E:BISITE:F.3' else 'Chapter 5',printed_label=labels[0],status='refuted' if eid=='E:BISITE:F.3' else 'proved',checks='Exact-scope distinct-writer check '+now+'; records/derivator_basechange_delta or records/span_axioms as applicable',credited_to='Named human sources at printed loci; inherited and current AI work separately credited',reason=reason,processing_state='decided at literal component scopes; production delta pending',printed_components=';'.join(labels))
write(b/'INVENTORY.tsv',inv)
for r in tab(w/'CROSSWALK_PROVENANCE.tsv'):
    match=re.search(r'\[([^]]+)\]$',r['statement']);label=match.group(1) if match else r['statement'];q=new[label]
    r['role']='uses'
    r['names']=';'.join(x.strip() for x in r['names'].split(';'))
    r['new_and_whose']+=' Writer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_nul_continuation.'
    r['statement']=f'Proposition {q["number"]} ({q["title"]}) [{label}]';r['checked_by']=who+', distinct from supplementary_nul_continuation';r['checked_at']=now
    r['read']+=' Root read the complete two-proposition packet, A34_reduction source paragraphs846–864, and original105 scan052 right manuscript17 and scan053 manuscript18. XII/XVI readings already recorded are reused without relabelling them as new checks.'
    prov.append(r)
prov.append(dict(zip(prov[0],['Proposition 2.8 (The two orientations need not agree) ['+label2+']','uses','Groth','Derivators, pointed derivators and stable derivators, AGT13(2013),313–374','Definition1.5/Example1.6 p322; Warning1.16 p328; derived-diagram Example1.2(2) p319 and stable-model Example4.2(1) p355','Root expands the existing endpoint control into both orientations and stable coefficients, closing inherited BISITE F3. Same printed label and theorem number; no new independent theorem counted.','Root read the exact primary examples and prior pointwise arguments; derivator_primary_sources first reconstructed the endpoint calculations from the statement, then read the full delta. No other Chapter2 proof reopened.','GPT-6 Astra (OpenAI), ChatGPT Pro mode; derivator_primary_sources, distinct from root',now])))
write(b/'PROVENANCE.tsv',prov)
for label,q in new.items():
    tiers.append(dict(zip(tiers[0],[label,'d','current printed statement only','a: primary manuscript images and existing natural homotopy-colimit comparison','Explicit totalization comparison and four-axiom assembly; no new priority claim','records/span_axioms/CROSSWALK_RECEIPT.json'])))
for label in list(new)+[label2]:
    r={k:'' for k in events[0]};r.update(statement_id=label,date=now,who=who if label!=label2 else 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; derivator_primary_sources',type='targeted delta proof check',outcome='PASS. '+reasons[label],original_statement_id=';'.join(e for e,ls in mapping.items() if label in ls));events.append(r)
write(b/'SOURCE_TIERS.tsv',tiers);write(b/'CHECK_EVENTS.tsv',events)
for folder,source,names in [('span_axioms',w,['AXIOM_CROSSWALK.tex','CROSSWALK_RECEIPT.json','CROSSWALK_PROVENANCE.tsv']),('derivator_basechange_delta',d,['BASECHANGE_COUNTERCONTROL.tex','INDEPENDENT_DELTA_REVIEW.md','INDEPENDENT_DELTA_REVIEW_RECEIPT.json'])]:
    dest=b/'records'/folder;dest.mkdir(parents=True,exist_ok=True)
    for name in names:shutil.copy2(source/name,dest/name)
(b/'records/span_axioms/ROOT_REVIEW.md').write_text(f'''# Exact span and axiom comparison

Completed {now} by {who}, distinct from supplementary_nul_continuation.
Both full proofs have been read. PASS at their printed scopes. The
opposition isomorphism is an isomorphism of categories with all fibre
inclusions; the natural reversal homeomorphism on classifying spaces
then preserves the relevant edge maps and homotopies. No false strict
naturality of the chosen sieve tags under arbitrary cover maps is used.
The Hom bijection proves alpha left adjoint to q, with identity unit.

The reverse implication from the cube uses precisely the morphism
(U←A→V)→(X←V→V); both totalizations augment by equivalences to X.
The two outer maps are U→X and idV, and the middle one is A→V,
so the three-clause statement recovers exactly reverse excision.
No accessibility premise enters either direction.

Root inspected original cote105 scan052 right manuscript17 and scan053
manuscript18. The full span quantifier and fibred totalization are visible;
the second page's corollary uses total f. The crowded first glyph on052
is not declared unambiguous. The printed formulation fixes total f,
and the alternative fa has the explicit empty/point countercontrol.
The inherited working key was removed from the printed prose.

For A6, root read A34_reduction.tex paragraphs846–864: the inherited T
is explicitly the cofiber-defined stable localizing closure, equivalently
generated by actual aspherical suspension spectra. This identifies the
convention in the current stable-defect theorem. Its phrase Part A.1
refers to the original question, not to the independent span proposition
also numbered A.1; the explicit equality and P∈RT(W_S)\\W_S are fully
proved. The old prompt itself has not been recovered in this pass.

Exact inherited decisions: A1, A3, A5, A6. The old REVLOC Nul macro
and the stronger zero-finite-part question are not thereby decided.
''')
receipt={'at_utc':now,'new_index_decisions':list(mapping),'new_printed_statements':2,'expanded_existing_statement':label2,
    'indexed_decisions':sum(r['source']=='index' and bool(r['status']) for r in inv),
    'printed_statements':sum(r['source']!='index' and bool(r['status']) and r['printed_label']!='not printed' for r in inv),
    'source_sha256':{'span_axioms':sha(w/'AXIOM_CROSSWALK.tex'),'basechange_delta':sha(d/'BASECHANGE_COUNTERCONTROL.tex')},
    'production_status':'pending final checkpoint04 build'}
(b/'records/SPAN_AND_BASECHANGE_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
