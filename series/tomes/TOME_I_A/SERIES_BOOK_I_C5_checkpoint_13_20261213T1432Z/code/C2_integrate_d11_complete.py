"""One-time integration of the fully reviewed D11 section; preserve source seals."""
from pathlib import Path
import csv, datetime, difflib, hashlib, json, re, shutil

R = Path(__file__).resolve().parents[1]
C = R / 'records/C2_INTEGRATION'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/integrate_tome_a'
CHAPTER = R / 'chapters/01_closed_relations.tex'
assert not CHAPTER.exists(), 'One-time integration already executed.'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
    with p.open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t');return rd.fieldnames,list(rd)
def write(p,fields,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)

state=json.loads((C/'CURRENT_STATE.json').read_text())
assert (state['printed_occurrences'],state['printed_units'])==(306,156)
assert state['current_exact_pair_visual_ready']
prior_pair={n:sha(R/n) for n in ['TOME.pdf','TOME_WITH_HIS_TEXT.pdf']}
original_chapter_hash=sha(R/'chapters/01_presentations.tex')
assert original_chapter_hash=='9de41be59e92da3b422ea15eb4df4d158bbc41f224731bf9933725d5e20ae3f6'
own=C/'D11_COMPLETE_A_DISTINCT_REVIEW.md'
assert sha(own)=='9d4b5474a54beb1ada3077ce419f503253242dff7c5c4e35e5e71bdc4e9338ac'
root=C/'D11_COMPLETE_ROOT_FINAL_REVIEW.md'
assert sha(root)=='b6d783265fac4774237a86b186e867f56278431a5cb5a4cebf0225eda5072804'
source=C/'FRESH_D11_COMPLETE/BOOK_SECTION_CLOSED_RELATIONS_COMPLETE.tex'
assert sha(source)=='a726ad7437d3b41a99d081bda0873953df9c00be269414fd4d61bdabe457f345'
frozen=source.read_text();book=frozen
old='''The following source-aware construction was developed in the
coordinating GPT-6 Astra reconstruction and separately checked
on 11 December 2026 \\citep{AstraFiniteBranch2026}. It uses'''
new='''The following construction, by GPT-6 Astra (OpenAI), ChatGPT Pro mode,
is dated 11 December 2026. It uses'''
assert old in book;book=book.replace(old,new)
book=book.replace('\\subsection{Finite branches with an infinite socle}',
                  '\\subsection{Finite branches and a non-finitely-generated closure}')
old='''\\label{proposition-d11-monomial-obstruction}
The ideal \\(J_n\\) needs exactly \\(n+1\\) generators.'''
new='''\\label{proposition-d11-monomial-obstruction}
The assertion that the classes \\(X_iT^i\\) are
\\(B\\)-linearly independent in \\(J_n/TJ_n\\) is false in general.
The corrected assertion is that the ideal \\(J_n\\) needs exactly
\\(n+1\\) generators.'''
assert old in book;book=book.replace(old,new)
anchor='\\subsection{A precise criterion for ordinary algebraization}'
addition=r'''For a finitely generated ideal, the general reduction-and-completeness
lemma is \citep[Tag~09B8]{Stacks}. The finite free cover in the proof
above permits the arbitrary ideal stated here.

'''
assert book.count(anchor)==1;book=book.replace(anchor,addition+anchor)
CHAPTER.write_text(book)
(C/'D11_COMPLETE_BOOK_EDITORIAL_DIFF.patch').write_text(''.join(difflib.unified_diff(
 frozen.splitlines(True),book.splitlines(True),fromfile=str(source.relative_to(R)),
 tofile=str(CHAPTER.relative_to(R)))))
proof_pattern=re.compile(r'\\begin\{proof\}(?:\[[^\n]*\])?(.*?)\\end\{proof\}',re.S)
old_proofs=proof_pattern.findall(frozen);new_proofs=proof_pattern.findall(book)
assert old_proofs==new_proofs, 'Every complete proof body must remain byte-identical.'
pattern=re.compile(r'\\begin\{(lemma|proposition|corollary)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
statements={m[1]:m[2].strip() for m in pattern.findall(book)}

specs=[
 ('E:DOSSIER_EGA_SGA:D11-51036','lemma-d11-finite-cover-bound','known-and-cited','a'),
 ('E:DOSSIER_EGA_SGA:D11-51033','proposition-d11-monomial-obstruction','false as stated, with the counterexample and the corrected statement','d'),
 ('C2:SUPPLEMENT:d11-canonical-reductions','lemma-d11-canonical-reductions','proved','d'),
 ('C2:SUPPLEMENT:d11-dense-relations','proposition-d11-dense-relations','proved','d'),
 ('C2:SUPPLEMENT:d11-separated-realization','corollary-d11-separated-realization','proved','d'),
 ('C2:SUPPLEMENT:d11-decaying-ideals','proposition-d11-decaying-ideals','proved','d'),
 ('C2:SUPPLEMENT:d11-finite-branches','proposition-d11-finite-branches','proved','d'),
]
assert set(statements)=={x[1] for x in specs}
source_components={
 'C2D11FiniteCover':{'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':'Lemma10.23.2, Tag00EO, part(2) and its lifted-generator proof.','actual_reader':WHO,'actual_scope_read':'Complete displayed statement and proof read in this review; counting the chosen numerators gives the exact sum p_i and mp bound.','access_boundary':'Actual current primary webpage; no prior finite generation or noetherian hypothesis.'},
 'C2D11CompleteModules':{'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':'Lemma10.98.2, Tag09B8; Lemma10.96.10, Tag031A.','actual_reader':WHO,'actual_scope_read':'Both complete displayed statements/proofs read.09B8 assumes a finitely generated ideal;031A identifies completeness of a quotient with closedness of its kernel.','access_boundary':'The arbitrary-ideal finite-free-cover lemma is proved in full here and is not misattributed to a broader human statement.'},
 'C2D11FormalModules':{'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':'Section17.11, Tag01BM, Definition17.11.1 and Lemmas17.11.2–7; Section87.2, Tag0AHY, displayed lines54–78.','actual_reader':WHO,'actual_scope_read':'Ordinary local finite-presentation definition and displayed proofs read; formal spectrum, inverse-limit structure sheaf and standard-open sections read.','access_boundary':'The first combined open returned only a truncation marker; successful separate reopens supply the stated reads. No full226-line0AHY page reading is claimed.'},
 'C2D11MatlisPoonen':{'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project, with stated attribution to Eben Matlis and Bjorn Poonen.','locator':'Lemma10.96.3, Tag05GG; page credits Matlis Theorem15 and Poonen email5November2016.','actual_reader':WHO,'actual_scope_read':'Entire displayed mathematical statement and proof read; finite generation of the ideal checked.','access_boundary':'The original Matlis article and Poonen email were not newly read; the attribution is taken from the inspected primary Stacks page.'},
 'C2D11FinitePresentationKernel':{'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':'Tag0315, finite presentation; split fiber-product/Schanuel kernel comparison.','actual_reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root, as recorded in D11_COMPLETE_ROOT_FINAL_REVIEW.md.','actual_scope_read':'Root records its full0315 statement/proof read; the full explicit split-fiber-product argument is independently checked in this section.','access_boundary':'Root source reading is preserved as root reading, not relabelled as a new direct page read by the integrator.'},
}
by_label={
 'lemma-d11-finite-cover-bound':['C2D11FiniteCover'],
 'proposition-d11-monomial-obstruction':['C2D11FinitePresentationKernel'],
 'lemma-d11-canonical-reductions':['C2D11CompleteModules','C2D11FinitePresentationKernel'],
 'proposition-d11-dense-relations':['C2D11CompleteModules','C2D11FinitePresentationKernel'],
 'corollary-d11-separated-realization':['C2D11CompleteModules'],
 'proposition-d11-decaying-ideals':['C2D11CompleteModules','C2D11FinitePresentationKernel'],
 'proposition-d11-finite-branches':['C2D11CompleteModules','C2D11FormalModules','C2D11MatlisPoonen','C2D11FinitePresentationKernel'],
}
extra_path=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(extra_path.read_text())
assert not(set(extra['sources'])&set(source_components));extra['sources'].update(source_components);dump(extra_path,extra)
credits=('Human inputs: The Stacks Project Authors; Matlis/Poonen at the inspected completion lemma where used; Grothendieck historical D11 questions. '
 'Earlier uniform-presentation theorem and diagonal construction retain their original chapter credits. '
 'Shrinking-ideal construction: GPT-6 Astra (OpenAI, ChatGPT Pro mode) and Gemini 4 Neon (Google, extra high effort),9December2026 v1. '
 'Fresh reconstruction, complete exposition, finite-branch construction and distinct checks: GPT-6 Astra (OpenAI), ChatGPT Pro mode,11December2026; exact worker/root/integrator chronology in the reviews. No human-review or priority claim.')
fields,ad=read(C/'C2_ADJUDICATIONS.tsv');assert not({s[0] for s in specs}&{x['row_id'] for x in ad})
hf,hum=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');assert not({s[0] for s in specs}&{x['row_id'] for x in hum})
inv_fields,inv=read(R/'INVENTORY.tsv');invmap={x['row_id']:x for x in inv}
raw_path=Path('/tmp/series_book_i_c2/recovery/selected_sources/d11/D11_RELEASED_INDEX_RECORDS.json')
assert sha(raw_path)=='8d0cfbe51924d9057ee47b7b42c7d884eddae34a65af0bacf91305d4a3252d5c'
raw={x['eid']:x for x in json.loads(raw_path.read_text())['rows']}
manifest=[];bindings=[]
for rid,label,status,tier in specs:
    cluster='C2 D11 exact: '+label
    new_entry=rid.startswith('C2:')
    if new_entry:
        assert rid not in invmap
        row={k:'' for k in inv_fields};row.update({'row_id':rid,'source':'SERIES_BOOK_I_C2','source_id':label,'kind':'supplementary proved result','statement':statements[label],'place':str(CHAPTER.relative_to(R)),'printed_label':label,'status':status,'checks':'Actual C2 checks in D11_COMPLETE_CHECK_EVENTS.tsv.','credited_to':credits,'reason':'New exact-scope supplementary result; not an invented original occurrence.'})
        inv.append(row);invmap[rid]=row
    else:
        assert rid in invmap and not invmap[rid]['status']
        assert rid in raw
    relation=('New C2 supplementary exact scope; related historical MP compounds remain open.' if new_entry else
     'Exact complete original D11 payload compared. The false B-independence correction already belongs to the old source index; no C2 discovery claim.' if rid.endswith('D11-51033') else
     'Exact finite-cover mp scope in the complete original payload; levelwise bound does not assert compatible generators.')
    ad.append(dict(zip(fields,['']*len(fields)))|{'row_id':rid,'cluster':cluster,'mathematical_status':status,'checked_scope':statements[label],
     'relation_to_input':relation,'proof_record':str(CHAPTER.relative_to(R)),'comparison_record':str(own.relative_to(R)),
     'credited_to':credits,'human_source_placement':('Tier(a): inspected human lifted-generators proof at Stacks00EO.' if tier=='a' else 'Tier(d): explicit checked assembly from the exact named human algebra/completion/formal-spectrum inputs; no novelty claim.'),
     'remaining_admission_work':'Exact unit admitted; two historical MP compounds and whole-tome gates remain open. Current new PDF gates are separate.',
     'who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,
     'event_id':'C2:D11:ADMISSION:'+rid,'proof_sha256':sha(CHAPTER),'comparison_sha256':sha(own)})
    comps={k:source_components[k] for k in by_label[label]}
    hum.append(dict(zip(hf,['']*len(hf)))|{'row_id':rid,'whole_entry_tier':tier,'placement_status':'Individually placed and exact-scope admitted in C2; whole inventory remains incomplete.',
     'checked_scope':statements[label],'human_source_keys':'; '.join(comps),'human_exact_locations':json.dumps({k:v['locator'] for k,v in comps.items()},ensure_ascii=False),
     'human_component_tiers':json.dumps(comps,ensure_ascii=False),'whole_statement_search':'Exact inspected Stacks statements/proofs and historical payload compared; complete compound proof printed. No exhaustive priority search, model-memory provenance, or claim that the AI construction is a human source.',
     'evidence':str(own.relative_to(R))+'; records/C2_INTEGRATION/D11_COMPLETE_EXACT_BINDINGS.json','original_reader':WHO,
     'root_approval_record':str(root.relative_to(R)),'printed_label':label})
    manifest.append([label,CHAPTER.name,[cluster],[rid]])
    bindings.append({'row_id':rid,'label':label,'status':status,'tier':tier,'new_authored_entry':new_entry,'relation':relation,
      'original_text_sha256':hashlib.sha256(raw[rid]['text'].encode()).hexdigest() if rid in raw else None,
      'original_locator':raw[rid].get('statement_at') if rid in raw else None,'statement':statements[label]})
open_rows=[]
for short in ['MP-D11-3026','MP-D11-3028']:
    rid='E:DOSSIER_EGA_SGA:'+short;row=invmap[rid]
    assert not row['status'] and row['printed_label']=='not printed'
    reduction=('The corrected monomial system has no ordinary finitely presented realization because its relation counts grow unboundedly. Its historical sheaf-category(a/b/c) comparison is not identified or closed by this algebraic result.' if short.endswith('3026') else
     'Uniform presentation bounds imply an ordinary finitely presented realization by the existing general theorem. The canonical limit and any separated realization need not be finitely presented. The exact proposed historical sheaf-category(a/b/c) equivalence and its draft hypotheses remain unresolved here.')
    row['checks']='Actual bounded C2 proof/source review: records/C2_INTEGRATION/D11_COMPLETE_A_DISTINCT_REVIEW.md; whole compound remains open.'
    row['reason']=reduction
    open_rows.append({'row_id':rid,'whole_status_preserved':'open/unadjudicated','printed_label_preserved':'not printed','proved_reduction':reduction,
      'original_text_sha256':hashlib.sha256(raw[rid]['text'].encode()).hexdigest(),'original_locator':raw[rid]['statement_at']})
write(C/'C2_ADJUDICATIONS.tsv',fields,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,hum);write(R/'INVENTORY.tsv',inv_fields,inv)
dump(C/'UNIT_MANIFEST_D11_COMPLETE.json',manifest)
dump(C/'D11_COMPOUND_OPEN_REDUCTIONS.json',{'at':NOW,'who':WHO,'rows':open_rows,'not_new_original_occurrences':True})

bibkey='AstraNeonUniform2026v1'
bibitem=r'''\bibitem[GPT-6 Astra and Gemini 4 Neon, 2026]{AstraNeonUniform2026v1}
GPT-6 Astra (OpenAI, ChatGPT Pro mode) and
Gemini 4 Neon (Google, extra high effort).
\emph{Uniform presentation bounds characterize ordinary
finite-presentation effectivity on countable surjective ring towers}.
Hexagon 2612.00979, version 1, 9 December 2026.
\url{https://hexagonmath.org/pdf/2612.00979v1}.
'''
bib=(R/'TOME_BIBLIOGRAPHY.tex').read_text();assert '{'+bibkey+'}' not in bib
(R/'TOME_BIBLIOGRAPHY.tex').write_text(bib.replace('\\end{thebibliography}',bibitem+'\n\\end{thebibliography}'))
dump(C/'D11_COMPLETE_BIBITEMS.json',{bibkey:bibitem})
tome=(R/'TOME.tex').read_text();anchor='\\input{chapters/01_presentations.tex}\n';assert tome.count(anchor)==1
tome=tome.replace(anchor,anchor+'\\input{chapters/01_closed_relations.tex}\n')
front=r'''The relation module makes the distinction precise:
Proposition~\ref{proposition-d11-dense-relations},
p.~\pageref{proposition-d11-dense-relations}, characterizes ordinary
finite presentation by a finite dense submodule.
Corollary~\ref{corollary-d11-separated-realization} identifies the
additional separatedness requirement.
The shrinking-ideal and finite-branch constructions are
Propositions~\ref{proposition-d11-decaying-ideals}
and~\ref{proposition-d11-finite-branches}.

'''
anchor='The ordinary power-series differential obstruction'
assert tome.count(anchor)==1;tome=tome.replace(anchor,front+anchor);(R/'TOME.tex').write_text(tome)
assert sha(R/'chapters/01_presentations.tex')==original_chapter_hash

all_labels=';'.join(x[1] for x in specs)
events=[
 {'statement_id':'lemma-d11-finite-cover-bound','date':'2026-12-11T08:54:48.749338+00:00','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/fresh_d11_presentations','type':'independent reproof','outcome':'PASS the sealed exact core; general nonlocal existence remained PARTIAL in this phase','scope':'Finite-cover bound; canonical reductions; dense finite relation criterion; separated-realization criterion. The rediscovered diagonal example and semilocal method retain their own scope without new counts.','evidence':'records/C2_INTEGRATION/FRESH_D11_SEALED/FINAL.md; FINAL.seal.json; SOURCE_LOG.md; INITIAL_to_FINAL.diff','independence':'Statement-only INITIAL and human-source FINAL before target release08:55:47; no whole general-existence independent claim.','linked_statement_ids':';'.join([specs[i][1] for i in [0,2,3,4]])},
 {'statement_id':specs[0][1],'date':'2026-12-11T09:09:57.505285+00:00','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root/fresh_d11_presentations','type':'source-aware proof comparison','outcome':'PASS exact complete derivative','scope':'Complete target comparison, monomial correction, shrinking-ideal construction and finite-branch alternative; all source and independent methods retained.','evidence':'records/C2_INTEGRATION/FRESH_D11_COMPLETE/COMPLETE_INTEGRATION.seal.json; COMPARISON_SUPPLEMENT_COMPLETE.md; records/C2_INTEGRATION/FRESH_D11_CP06/COMPARISON.md','independence':'Post-target source-aware comparison; FINAL is unchanged.','linked_statement_ids':all_labels},
 {'statement_id':specs[0][1],'date':'2026-12-11T09:12:02.417392+00:00','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; /root','type':'distinct proof review','outcome':'PASS exact seven mathematical units; historical compounds stay open','scope':'Complete mathematical body covered by full prior section plus full actual verified diff; new examples and bibliography read.','evidence':str(root.relative_to(R))+'; D11_COMPLETE_ROOT_FINAL_REVIEW.receipt.json','independence':'Source-aware distinct root review, not a fresh blind proof.','linked_statement_ids':all_labels},
 {'statement_id':specs[0][1],'date':'2026-12-11T09:16:45.721023+00:00','who':WHO,'type':'distinct proof and source review','outcome':'PASS exact seven units; both MP compounds remain open with strict reductions','scope':'Full883-line derivative, complete freshFINAL, source log, exact payloads and named current primary pages; no proof shortening.','evidence':str(own.relative_to(R))+'; D11_COMPLETE_A_DISTINCT_REVIEW.receipt.json','independence':'Distinct source-aware reading; no statement-blind credit.','linked_statement_ids':all_labels},
]
# Correct evidence locators against the actual copied authored package.
comparison_candidates=list(C.glob('FRESH_D11*/COMPARISON.md'))
assert comparison_candidates
events[1]['evidence']=events[1]['evidence'].replace('records/C2_INTEGRATION/FRESH_D11_CP06/COMPARISON.md',str(comparison_candidates[0].relative_to(R)))
write(C/'D11_COMPLETE_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
copied=[]
worker=Path('/tmp/series_book_i_c2/fresh_d11_presentations')
for name in ['NATIVE_BACKUP_VERIFICATION.json','NATIVE_FINAL_BACKUP_RECEIPT.json','NATIVE_BACKUP_MANIFEST.json']:
    p=worker/name
    if p.exists():
        q=C/'FRESH_D11_COMPLETE'/name
        if q.exists(): assert sha(q)==sha(p)
        else: shutil.copy2(p,q);q.chmod(0o444)
        copied.append({'name':name,'sha256':sha(q),'bytes':q.stat().st_size})
dump(C/'D11_COMPLETE_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'preintegration_census':[306,156],'new_expected_census':[313,163],
 'prior_exact_pdf_pair':prior_pair,'prior_visual_receipt':state['matching_visual_receipt'],'bindings':bindings,'open_compounds':open_rows,
 'frozen_source_sha256':sha(source),'book_sha256':sha(CHAPTER),'unchanged_original_chapter_sha256':original_chapter_hash,
 'full_original_proofs_preserved_byte_identically':len(old_proofs),'proof_hashes':[hashlib.sha256(x.encode()).hexdigest() for x in old_proofs],
 'editorial_diff':'records/C2_INTEGRATION/D11_COMPLETE_BOOK_EDITORIAL_DIFF.patch','root_review_sha256':sha(root),'distinct_review_sha256':sha(own),
 'historical_check_dates_preserved':True,'old_correction_not_rediscovered':True,'shared_diagonal_not_counted_twice':True,
 'native_receipts_copied':copied,'new_build_and_visual':'pending; prior exact pair pass not reused','whole_volume_complete':False})
print(json.dumps({'at':NOW,'expected_occurrences':313,'expected_units':163,'added_inventory_rows':5,'added_original_occurrences':2,
 'new_current_math_events':len(events),'chapter_bytes':CHAPTER.stat().st_size,'chapter_sha256':sha(CHAPTER),'complete_proof_bodies_unchanged':len(old_proofs)}))
