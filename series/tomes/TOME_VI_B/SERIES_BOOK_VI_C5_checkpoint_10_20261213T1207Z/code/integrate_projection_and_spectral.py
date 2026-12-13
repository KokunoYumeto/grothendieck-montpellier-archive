"""Integrate nine fully reviewed statements; production admission stays separate."""
from pathlib import Path
import csv,datetime,hashlib,json,re,shutil,subprocess,sys
b=Path(__file__).resolve().parents[1]
w=Path('/workspace/scratch/09f3b1492ff9/work')
f=w/'derivator_projection_next';n=w/'supplementary/nul'
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; root'
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rs):
    with p.open('w',newline='') as out:
        z=csv.DictWriter(out,fieldnames=list(rs[0]),delimiter='\t');z.writeheader();z.writerows(rs)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (b/'records/PROJECTION_SPECTRAL_INTEGRATION.json').exists()
packets=[(f/'base_change_projection.tex','projection_formulas',2,10,'236ffd716b00dbb674860d63f9976a295df87a2de457d48695dca6698abde23e'),
 (n/'CONNECTIVE_SPECTRAL_NULLIFICATION.tex','spectral_nullification',5,34,'2c9a82fd55e8e0ff2455efbe2ef43028d11ed7a6e0eb94410c26f90e0f12440f'),
 (n/'PRIMARY_INFINITE_LOOP_CHAIN.tex','primary_chain',5,35,'c77a628f88e58199dd7a1de4e18418a7681ee74be0181170bb2d771d11e9485e')]
facts={}
for p,stem,ch,start,h in packets:
    assert sha(p)==h,(p,sha(p));s=p.read_text();s=s[s.index('\\section'):]
    for k,m in enumerate(re.finditer(r'\\begin\{(theorem|proposition|corollary)\}\[([^\]]+)\]\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',s,re.S)):
        kind,title,label,statement=m.groups();facts[label]={'kind':kind,'title':title,'statement':statement.strip(),'number':f'{ch}.{start+k}','chapter':ch,'stem':stem}
    (b/'chapters'/f'{stem}.tex').write_text(s)
assert len(facts)==9
reasons={
 'thm:smooth-proper-universal-base-change':'Both strict comparison maps, both sufficient hypotheses for each, and both universal converses with space-valued coefficients are proved with the exact presheaf variance and whole-adjunction conjugacy.',
 'prop:smooth-left-projection-formula':'The smooth internal formula follows on strict fibers, the locally constant formula uses the actual coherent comma map, and the unrestricted external formula is separate cocontinuity.',
 'prop:internal-projection-counterexample':'The terminal endpoint gives an empty-to-point comparison for spaces and a zero-to-nonzero comparison for complexes, proving the inherited negative assertion.',
 'prop:right-projection-formula-restrictions':'Global dualizability gives the exact Yoneda comparison; proper base change reduces to the specified fiber limits; stable homotopy-finite shapes suffice; explicit infinite matrices and a finite space diagonal disprove the unrestricted formula.',
 'prop:internal-hom-and-exchange-mates':'All three internal-Hom formulas and the whole-adjoint exchange are proved by natural Hom bijections, with the smoothness hypothesis exactly where used and coherence from fixed units and counits.',
 'prop:opposition-and-kan-directions':'Both Kan-opposition identities, the smooth/proper exchange, the distinction between index and coefficient opposition, and the failure of opposite-tensor cocontinuity are established explicitly.',
 'prop:primary-spectral-nullification-truncation':'The primary nullification tower has the stated Eilenberg–Mac Lane fibers. Orthogonality against the next stage avoids any compactness assumption and identifies the unit as the Postnikov truncation on the generated stable localizing class.',
 'prop:primary-infinite-loop-chain':'The unit–counit retract, proper Moore bar construction, spectral truncation and nullification-unit cofiber prove the common stable class, descending chain and recurrence. Lee’s theorem in Yuan’s reproof proves the zero finite part. The suspended reversible test is retained.',
 'cor:zero-stable-class-and-finite-free-example':'The integral minimum gives the zero-stable-part assertion. The proved primary chain gives an accessible nonzero stable class with zero finite part; no conclusion about being fixed by the stable closure operation is inferred.'}
cross={r['eid']:[r['proposed_label']] for r in tab(f/'EID_CROSSWALK.tsv')}
cross.update({'E:DER_LOCALIZERS:A31':['cor:zero-stable-class-and-finite-free-example'],
 'E:REVLOC:D.2.9':['prop:primary-spectral-nullification-truncation','prop:primary-infinite-loop-chain','prop:eilenberg-maclane-suspension-tests'],
 'E:REVLOC:D.2.6':['prop:primary-infinite-loop-chain','cor:accessible-reversible-closure-and-separator']})
assert len(cross)==9
inv=tab(b/'INVENTORY.tsv')
for label,q in facts.items():
    r={k:'' for k in inv[0]};r.update(row_id=f'B-PRINTED-CH{q["chapter"]}-{q["number"].split(".")[1]}',source='printed statement',source_id=label,kind=q['kind'],statement=q['statement'],place=f'Chapter {q["chapter"]}',printed_label=label,status='proved',checks='Distinct-worker complete proof and primary-source review '+now,credited_to='Human inputs and separately credited inherited/current AI contributions in PROVENANCE.tsv',reason=reasons[label],processing_state='mathematically checked; production delta pending',source_title=q['title'],printed_components=label);inv.append(r)
bylabel={r['printed_label']:r for r in inv if r['source']=='printed statement'}
originals={r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/ENTRIES_TOME.tsv'))}
for eid,labels in cross.items():
    r=next(x for x in inv if x['source']=='index' and x['source_id']==eid);assert not r['status'],eid
    r.update(statement='\n\n'.join(bylabel[l]['statement'] for l in labels),place=f'Chapter {facts[labels[0]]["chapter"]}',printed_label=labels[0],status='proved',checks='Full original indexed statement and all mathematical clauses checked '+now,credited_to='Human inputs and inherited/current AI lineage in PROVENANCE.tsv',reason=reasons[labels[0]],processing_state='decided at exact original scope; production delta pending',printed_components=';'.join(labels))
    if eid=='E:REVLOC:D.2.6':r['reason']='The general formula for the stable class of a one-generator reversible minimum is proved inside the primary-chain proof and is applied with the actual generator \\(K(\\mathbb F_p,2)\\). One-generator accessibility and Lee–Yuan duality give all remaining clauses, without identifying this minimum with the first infinite-loop-generated localizer.'
write(b/'INVENTORY.tsv',inv)
lib={r['eid']:r for r in tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/LIBRARY.tsv'))}
for eid,ls in cross.items():
    label=ls[0];q=facts[label];p=b/'chapters'/f'{q["stem"]}.tex';s=p.read_text();start=s.index('\\label{'+label+'}');end=s.index('\\end{'+q['kind']+'}',start)+len('\\end{'+q['kind']+'}')
    if eid in lib:
        l=lib[eid];s=s[:end]+'\n'+r'\resultslibrary{'+l['library_number']+'}{'+l['url'].replace('#',r'\#')+'}'+s[end:];p.write_text(s)
prov=tab(b/'PROVENANCE.tsv')
for r in tab(f/'PROVENANCE.tsv'):
    label=r['statement'].split(' / ')[0];q=facts[label]
    r['statement']=q['kind'].capitalize()+' '+q['number']+' ('+q['title']+') ['+label+']'
    r['role']='uses';r['names']=';'.join(x.strip().split()[-1] for x in r['names'].split(';'))
    r['read']+=' Distinct root direct reads and their limits are recorded in records/projection_formulas/ROOT_PRIMARY_READS.jsonl. Root additionally read Ponto–Shulman Lemma 7.2 and its full local proof.'
    r['checked_by']=who+'; complete distinct proof and source review; no human expert review';r['checked_at']=now;prov.append(r)
spectral_sources={
 'prop:primary-spectral-nullification-truncation':('Bousfield','Bousfield1996ULP','Section 2, pp.36–38; Theorem 2.6 p.37; Theorem 2.10 and proof pp.37–38'),
 'prop:primary-infinite-loop-chain':('Bousfield;May;Lee;Yuan;Schlank','Bousfield1996ULP;May1975Classifying;Yuan2022Semiadditive','Bousfield Theorem 2.10 pp.37–38; May Section 7 pp.31–37, especially Proposition 7.1 and Theorem 7.6/Corollary 7.7, and Lemma 14.3 p.84; Yuan arXiv v1 Corollary 1.4.1 p.3 and its construction/proof pp.4–11. Lee is credited through Yuan’s reproof and Schlank for the conceptual proof credited there.'),
 'cor:zero-stable-class-and-finite-free-example':('Hatcher;Bousfield;Lee;Yuan','Hatcher2002;Bousfield1996ULP;Yuan2022Semiadditive','The already admitted integral-minimum proof and primary-chain proposition; Yuan Corollary 1.4.1 p.3 and full internal proof pp.4–11; finite-spectrum biduality by the printed finite-cell induction.')}
for label,(names,sources,locators) in spectral_sources.items():
    q=facts[label];r={k:'' for k in prov[0]};r.update(statement=q['kind'].capitalize()+' '+q['number']+' ('+q['title']+') ['+label+']',role='uses',names=names,sources=sources,locators=locators,new_and_whose='Inherited AI scopes A31, D.2.9 and D.2.6 are retained as lineage. Current complete proof assembly: GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; supplementary_nul_continuation. No priority claim. '+reasons[label],read='Root read the complete candidate and all original indexed statements. Exact direct primary readings and limits are recorded in records/spectral_chain/ROOT_REVIEW.md. Original Lee and external proofs cited by Yuan were not independently read; the directly read primary reproof is used. The old missing D_nullification proof is not claimed read.',checked_by=who+'; complete distinct proof and source review',checked_at=now);prov.append(r)
pr={k:'' for k in prov[0]};pr.update(statement='paper',role='rests_on',names='Fausk;Hu;May;Lee;Yuan',sources='FauskHuMay2003;Yuan2022Semiadditive',locators='Fausk–Hu–May Proposition 3.2 pp.112–113 and formal comparisons pp.111–114; Lee’s theorem re-proved in Yuan Corollary 1.4.1 p.3 with construction pp.4–11',new_and_whose='Known projection duality and stable cohomotopy are primary inputs; the current applications are separately proved and carry no novelty claim.',read='Both exact primary loci and full local proofs read directly by root; original Lee article not newly opened.',checked_by=who,checked_at=now);prov.append(pr)
write(b/'PROVENANCE.tsv',prov)
tiers=tab(b/'SOURCE_TIERS.tsv');events=tab(b/'CHECK_EVENTS.tsv')
for label,q in facts.items():
    tiers.append(dict(zip(tiers[0],[label,'d','whole current printed statement','a: exact primary human inputs directly read at the recorded loci','Compound formulation or application proved from named human results; no inspected human proof is claimed to cover this entire wording','records/projection_formulas/SCOPE_REVIEW.md; records/projection_formulas/ROOT_REVIEW.md' if q['chapter']==2 else 'records/spectral_chain/PRIMARY_INFINITE_LOOP_CHAIN_READING.md; records/spectral_chain/ROOT_REVIEW.md'])))
    r={k:'' for k in events[0]};r.update(statement_id=label,date=now,who=who,type='distinct-worker full proof and primary-source review',outcome='PASS. '+reasons[label],original_statement_id=';'.join(e for e,ls in cross.items() if label in ls));events.append(r)
write(b/'SOURCE_TIERS.tsv',tiers);write(b/'CHECK_EVENTS.tsv',events)
for dest,src in [(b/'records/projection_formulas',f),(b/'records/spectral_chain',n)]:
    dest.mkdir(parents=True,exist_ok=True)
    for p in src.iterdir():
        if p.is_file() and (src==f or p.name.startswith(('CONNECTIVE_SPECTRAL','PRIMARY_INFINITE_LOOP','ROOT_SPECTRAL'))):shutil.copy2(p,dest/p.name)
shutil.copy2(n/'ROOT_SPECTRAL_CHAIN_REVIEW.md',b/'records/spectral_chain/ROOT_REVIEW.md')
# Merge only genuinely absent bibliography entries.
bp=b/'TOME_references.bib';bib=bp.read_text()
for p in [f/'references.bib',n/'PRIMARY_INFINITE_LOOP_CHAIN_REFERENCES.bib']:
    for block in re.split(r'(?=^@)',p.read_text(),flags=re.M):
        m=re.match(r'@\w+\{([^,]+),',block)
        if m and not re.search(r'@\w+\{'+re.escape(m[1])+',',bib):bib+='\n'+block.strip()+'\n'
bp.write_text(bib)
t=(b/'TOME.tex').read_text();anchor=r'\input{chapters/open_closed_recollement}'
assert anchor in t;t=t.replace(anchor,anchor+'\n'+r'\input{chapters/projection_formulas}')
anchor=r'\input{chapters/gem_suspension}';t=t.replace(anchor,anchor+'\n'+r'\input{chapters/spectral_nullification}'+'\n'+r'\input{chapters/primary_chain}')
t=t.replace("claims. Groth's Kan-extension calculus", "claims. Groth's and Maltsiniotis's Kan-extension calculus",1)
t=t.replace('include Pr\\"ufer generators. Exact hypotheses and source credits are retained.', "include Pr\\\"ufer generators. Fausk--Hu--May give projection duality; Lee's theorem,\nre-proved by Yuan, gives a nonzero stable class without finite spectra.")
intro="""Maltsiniotis's lifting criteria and Groth--Ponto--Shulman's exactness
theorem give the two smooth/proper base-change formulas and their universal
space-valued converses. Fausk--Hu--May's duality theorem gives the right
projection formula, with Ponto--Shulman's finite-shape preservation theorem
providing its stable fiber criterion. Bousfield's primary tower identifies
spectral nullification with a Postnikov truncation on its stable localizing
class. Lee's stable-cohomotopy theorem, used through Yuan's primary reproof,
gives a nonzero common stable class with no nonzero finite spectra for the
successive infinite-loop generators; their strictness and the stronger
stable-closure question remain separate.
"""
t=t.replace('The topological mechanisms are known.',intro+'The topological mechanisms are known.',1)
t=t.replace('These are the proved deductions and constructions supplied in this text.',r'''The smooth/proper comparisons and projection formulas are
Theorem~\ref{thm:smooth-proper-universal-base-change} through
Proposition~\ref{prop:opposition-and-kan-directions}.
The spectral truncation and common-stable-class chain are
Propositions~\ref{prop:primary-spectral-nullification-truncation}
and~\ref{prop:primary-infinite-loop-chain}, followed by
Corollary~\ref{cor:zero-stable-class-and-finite-free-example}.
These are the proved deductions and constructions supplied in this text.''',1)
(b/'TOME.tex').write_text(t)
# Put the now verified human authorship before the two existing statements.
for file,label,sentence in [('total_asphericity','prop:fork-final-presheaf',r"Grothendieck's appendix states the following terminal representable pushout and circle comma category; the proof expands its pointwise calculation and finality interpretation \cite[manuscript pp.~10--12]{GrothendieckDerivateursAppendix}."),('cofibrations','cor:corner-comma-categories',r"Grothendieck explicitly lists these five comma categories, two arrow categories and three singletons, each with an initial object \cite[appendix, manuscript p.~14]{GrothendieckDerivateursAppendix}. We give their coordinates in the fixed grid.")]:
    p=b/'chapters'/f'{file}.tex';s=p.read_text();j=s.rfind('\\begin{',0,s.index('\\label{'+label+'}'));s=s[:j]+sentence+'\n\n'+s[j:];p.write_text(s)
sp=b/'code/build_statement_status.py';s=sp.read_text();j=s.index('\n"""',s.index('DECISIONS = r"""')+20)
origins={'thm:smooth-proper-universal-base-change':'r','prop:smooth-left-projection-formula':'o','prop:internal-projection-counterexample':'o','prop:right-projection-formula-restrictions':'r','prop:internal-hom-and-exchange-mates':'r','prop:opposition-and-kan-directions':'r','prop:primary-spectral-nullification-truncation':'o','prop:primary-infinite-loop-chain':'o','cor:zero-stable-class-and-finite-free-example':'o'}
s=s[:j]+''.join('\n'+label+'|'+origins[label]+'|'+reasons[label] for label in facts)+s[j:];sp.write_text(s)
subprocess.run([sys.executable,str(sp)],check=True)
receipt={'at_utc':now,'new_printed_statements':9,'new_original_decisions':list(cross),'printed_total':109,'inventory_rows':len(inv),'indexed_rows_with_current_status':sum(r['source']=='index' and bool(r['status']) for r in inv),'chapter_counts':[18,15,27,13,36],'production_status':'pending build and visual admission','writer_hashes':{str(p):h for p,_,_,_,h in packets}}
(b/'records/PROJECTION_SPECTRAL_INTEGRATION.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
