#!/usr/bin/env python3
"""One source-aware human-provenance proposal; no central status writer."""
from pathlib import Path
from datetime import datetime, timezone
import argparse, csv, hashlib, json, re, os

ROOT=Path('/workspace/scratch/318630248380')
B=ROOT/'SERIES_BOOK_I/TOME_I_B'
REC=B/'records'
WORK=ROOT/'work/tome_b_picard_provenance/tau_degree_two_01'
PREFIX='HUMAN_PICARD_TAU_DEGREE_TWO_01'
EID='PAPER:6f7f53825a85:ques-p09-degree'
CREDIT='GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; reasoning effort not exposed by the session'
PAPER=ROOT/'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/papers/paper_09/VOL_III_C_PICARD_papers_09.tex'
PROOF=REC/'independent/TAU_DEGREE_TWO_SECOND_REVIEW/FINAL.md'
HISTORY_IDS=['INPUT:55b892be3883102fedd7','INPUT:5def209f29a4296eedc7','INPUT:73cd7f419aba8b569001']
ZERO={'root_approved':False,'accepted_placements':0,'mathematical_verdicts':0,'new_independent_credit':0,'current_check_events_added':0,'strict_movement':0,'printed_statements':0,'chapters':0}
def now():return datetime.now(timezone.utc).isoformat()
def digest(b):return hashlib.sha256(b).hexdigest()
def binding(p):
 p=Path(p);b=p.read_bytes()
 return {'path':str(p.resolve()),'bytes':len(b),'sha256':digest(b)}
def span(p,a,b):
 p=Path(p);lines=p.read_bytes().splitlines(keepends=True);payload=b''.join(lines[a-1:b])
 return {'path':str(p.resolve()),'line_start':a,'line_end':b,'bytes':len(payload),'sha256':digest(payload),'rule':'inclusive physical lines; original line endings retained'}
def dump(name,obj):
 p=REC/(PREFIX+'_'+name+'.json')
 if p.exists():raise RuntimeError('Refusing to overwrite '+str(p))
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 return p
def approved_union():
 files=[];rows={}
 for p in sorted(REC.glob('APPROVED_HUMAN*.json')):
  j=json.loads(p.read_text())
  if not j.get('root_approval'):continue
  files.append(binding(p))
  for e in j.get('human_placements',[]):
   eid=e.get('eid',e.get('row_id'))
   if eid:rows[eid]=e.get('human_tier')
 return rows,files
def source_card(key,title,url,locator,text_pages,visual_pages,route,limits,extra=None):
 j=json.loads((WORK/(key+'.fetch.json')).read_text())
 assert j.get('success') is True
 pages=json.loads((WORK/(key+'.pages.json')).read_text())
 card={'source_key':key,'full_source':title,'primary_url':url,'exact_locator':locator,
       'human_source':True,'access':'a: actual primary text and/or original page images opened',
       'actual_reader':CREDIT,'source_body_in_deliverable':False,
       'current_capture':j,'local_files':[binding(WORK/(key+'.pdf')),binding(WORK/(key+'.pages.json')),binding(WORK/(key+'.fetch.json'))],
       'actual_text_read_pdf_pages':text_pages,'actual_visual_read_pdf_pages':visual_pages,
       'read_text_page_bindings':[{'pdf_page_1based':n,'text_sha256':digest(pages[n-1]['text'].encode()),'characters':len(pages[n-1]['text'])} for n in text_pages],
       'viewed_image_bindings':[binding(WORK/(key+('_pdf%03d.png'%n))) for n in visual_pages],
       'printed_proof_boundary':route,'access_and_scope_boundary':limits,
       'recursive_all_references_read':False,'reading_confirmed_as_of_utc':now(),
       'clock_boundary':'Actual confirmation time after the displayed readings; no invented per-page starting time.'}
 if extra:card.update(extra)
 return card

def build():
 if (REC/(PREFIX+'_FREEZE.json')).exists():raise RuntimeError('Packet already frozen; use --verify-frozen')
 rows,approvals=approved_union()
 assert len(rows)==178, ('Reconcile the actual approval union before building',len(rows))
 assert EID not in rows
 assert {t:sum(v==t for v in rows.values()) for t in ['a','b','c','d']}=={'a':15,'b':0,'c':0,'d':163}
 paper=PAPER.read_text()
 assert digest(PAPER.read_bytes())=='6f7f53825a8552777a83696be532afedf2312ec130f9febd278039d8fdd247fe'
 statement=re.search(r'\\begin\{question\}\\label\{ques-p09-degree\}.*?\\end\{question\}',paper,re.S).group()
 assert len(statement)==299
 assert digest(statement.encode())=='e20de7af0a0f16d8ccc3e3978253e13db75331e0d4ec9ce982340d58a849989e'
 assert digest(PROOF.read_bytes())=='45131697f6328ae40d6bc76fbc057fda85986d8404f2335c53ca2512e75e294e'
 paper_registry=[]
 p=REC/'PAPER_STATEMENTS.jsonl'
 for n,line in enumerate(p.read_text().splitlines(),1):
  j=json.loads(line)
  if EID in j.get('row_ids',[]):
   paper_registry.append({'registry':binding(p),'registry_line':n,'record':j})
 assert len(paper_registry)==1
 source_files=[ROOT/'inputs/TOME_I_B'/s for s in paper_registry[0]['record']['source_paths']]
 assert len(source_files)==2 and all(digest(s.read_bytes())==digest(PAPER.read_bytes()) for s in source_files)
 history=[]
 with (REC/'INPUT_CHECKS.tsv').open(newline='') as f:
  for n,row in enumerate(csv.DictReader(f,delimiter='\t'),2):
   if row['input_check_id'] in HISTORY_IDS:
    assert EID in json.loads(row['source_row_ids'])
    history.append({'registry':str((REC/'INPUT_CHECKS.tsv').resolve()),'registry_line':n,
                    'exact_fields':row,'recorded_event_utf8_sha256':digest(row['recorded_event'].encode()),
                    'event_object':json.loads(row['recorded_event'])})
 assert {h['exact_fields']['input_check_id'] for h in history}==set(HISTORY_IDS)
 old=[]
 for p in sorted(REC.glob('HUMAN_PICARD_*')):
  if p.is_file() and not p.name.startswith(PREFIX+'_'):old.append(binding(p))
 dump('PRESERVATION_BASELINE',{'recorded_at_utc':now(),'old_picard_files':old,'policy':'Read-only bindings. No prior packet file is written by this program.'})
 selection={'packet':PREFIX,'recorded_at_utc':now(),'reader':CREDIT,'selected_ids':[EID],
   'current_approved_union':{'occurrences':len(rows),'tiers':{'a':15,'b':0,'c':0,'d':163},'approval_file_bindings':approvals},
   'selected_approved_overlap':[],'raw_statement_registry':paper_registry,'raw_input_file_bindings':[binding(p) for p in source_files],
   'raw_statement_binding':{'characters':len(statement),'sha256_utf8':digest(statement.encode()),'line_start':1362,'line_end':1367,'raw_body_copied_into_deliverable':False},
   'task_boundary':'One exact question and its supplied degree-two answer. No inherited placement from the other paper09 rows.',
   'prior_union_159_not_used':True,**ZERO}
 dump('SELECTION',selection)
 relevant_spans=[span(PAPER,105,140),span(PAPER,715,771),span(PAPER,772,905),span(PAPER,1362,1367),span(PAPER,1374,1408)]
 proof_spans=[span(PROOF,1,53),span(PROOF,54,100),span(PROOF,101,174),span(PROOF,175,238),
              span(PROOF,239,311),span(PROOF,312,383),span(PROOF,384,399),span(PROOF,400,496)]
 old_receipt=ROOT/'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/checks/paper09_root_full_read_receipt.json'
 old_referee=ROOT/'inputs/TOME_I_B/volumes/VOL_III_C_PICARD/REFEREE_09.md'
 bibliography=PAPER.with_name('VOL_III_C_PICARD_papers_09_bibliography.tex')
 imported_exposure=PROOF.with_name('EXPOSURE.json')
 history_doc={'packet':PREFIX,'recorded_at_utc':now(),'reader':CREDIT,'exact_historical_events':history,
   'historical_event_count':3,'counting_rule':'Three preserved registry occurrences of a historical proof-aware referee record; not three independent proofs and not answers to the minimum question.',
   'raw_input_check_registry':binding(REC/'INPUT_CHECKS.tsv'),
   'old_receipt':{'binding':binding(old_receipt),'exact_record':json.loads(old_receipt.read_text()),'read_entire':True},
   'old_referee':{'binding':binding(old_referee),'read_lines':[1,87],'whole_read':True,'current_reperformance':False},
   'old_version_boundary':'The old receipt names source SHA 5d6f6642e7093f9f1964485989df3e30b2a4b7b9d6de2402080b1ec21b0d11a7 and 1283 lines. The restored current manuscript has a different SHA and 1408 lines. Its historical reading is not silently upgraded to the current bytes.',
   'current_input_read_spans':relevant_spans,'current_bibliography_read':binding(bibliography),
   'supplied_proof':{'binding':binding(PROOF),'read_lines':[1,496],'all_lines_read':True,'spans':proof_spans,
                    'seal_binding':binding(PROOF.with_name('FINAL.seal.json')),
                    'seal_record':json.loads(PROOF.with_name('FINAL.seal.json').read_text()),
                    'exposure_binding':binding(imported_exposure),'exposure_record':json.loads(imported_exposure.read_text())},
   'supplied_proof_qualification':'The present reader was given the conclusion and complete frozen proof. This comparison is source-aware. Earlier statement-only claims belong to the incoming author record and create no independent credit here.',
   **ZERO}
 dump('HISTORICAL_BINDINGS',history_doc)
 sources=[
 source_card('Raynaud1979','Michel Raynaud, « p-torsion » du schéma de Picard, Astérisque 64 (1979), pp.87–148.',
  'https://numdam.org/item/AST_1979__64__87_0.pdf',
  'Introductory ring conventions p.87 (PDF2); Lemmas4.2.1–4.2.2, Propositions4.2.3–4.2.4, Lemma4.2.5 and Remark4.2.6, pp.135–139 (PDF50–54); reference17 p.148 (PDF63).',
  [2,45,47,48,50,51,52,53,54,63],[50,51,52,53,54],
  r'The full construction in §§4.2.1–4.2.3 and its finite Picard application through Remark4.2.6 were read. The proof uses three contragredient regular representations, the free quotient, and sufficiently high powers of a norm line bundle. The general group-scheme extension of the Serre method is explicitly human.',
  r'This is an exact antecedent for the Heisenberg family, including \(p=2\), \(e=1\), and the relative finite-flat construction over \(W(k)\). It gives no quadratic bound or least positive degree. The norm pulls back to \(\mathcal O(8)\) in the rank-eight instance; choosing its higher powers does not supply the stable quadratic system of the transmitted answer. Context pages45,47–48 were read but no result there is claimed newly checked.',
  {'source_proof_form':'Printed complete local argument, with SGA3 quotient and earlier finite-flat-group imports identified; all recursive imports not re-read.'}),
 source_card('BombieriMumford1976','Enrico Bombieri and David Mumford, Enriques’ Classification of Surfaces in Char. p, III, Inventiones mathematicae 35 (1976), pp.197–232.',
  'https://www.dam.brown.edu/people/mumford/alg_geom/papers/1976e--EnriquesIII-Bombieri-GT.pdf',
  'End of §3, pp.222–223 (PDF27–28); bibliography and authors p.232 (PDF37).',
  [],[1,27,28,37],
  r'The original two-page construction is fully read on scans. It gives three invariant quadrics in \(\mathbf P^5\), a free length-two action, and a smooth Enriques quotient; the twelve quadrics define the quotient map and the fixed locus is avoided by a general section. Reid’s idea and its adaptation of Serre are explicitly credited.',
  r'The displayed degeneration and calculations are in characteristic two; the representation has dimension six, not twenty-four. No rank-eight Heisenberg action or minimum over \(W(\overline{\mathbf F}_2)\) is stated. The cited Serre1961 article itself was not obtained through the web CAPTCHA page; no unseen contents are attributed to it.',
  {'source_proof_form':'Printed original construction and proof route; no OCR was available. The page images, not empty extracted text, are the actual reading evidence.'}),
 source_card('EnriquesOne2024','François Cossec, Igor Dolgachev and Christian Liedtke, Enriques Surfaces I, author manuscript dated19April2024.',
  'https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf',
  'Examples1.6.6–1.6.8, Lemma1.6.7 and Remark1.6.9, printed pp.247–249 (PDF263–265).',
  [],[263,264,265],
  r'The group of length two is set up over a complete local noetherian ring; the actual example of generic invariant quadrics is then specialized to an algebraically closed field. Remark1.6.9 discusses equicharacteristic deformations over \(k[[u]]\). Assertions remain accessible human statements even where the proof is not printed.',
  r'This does not state the rank-eight minimum. A literal mixed-characteristic sign error in Lemma1.6.7 is recorded separately: under the displayed action its final cross-term needs a minus sign. No claim is made that the proof of the incoming rank-eight construction uses that erroneous formula.',
  {'source_proof_form':'Accessible stated lemma with attribution to Bombieri–Mumford; example and deformation discussion. The absence of an expanded proof does not lower its access tier.',
   'web_screenshots':'The web screenshot responses were unusable placeholders. Actual local PDF renderings263–265 were later fully viewed.',
   'sign_qualification_key':'SIGN-01'}),
 source_card('Liedtke2015','Christian Liedtke, Arithmetic Moduli and Lifting of Enriques Surfaces, arXiv:1007.0787v2 (16July2013), J. reine angew. Math.706 (2015), pp.35–65.',
  'https://arxiv.org/pdf/1007.0787',
  '§3.3, Lemma3.6, Proposition3.7 and Remark3.8, PDF16–18; §4.3 Theorem4.7 and §4.4 Theorems4.9–4.10/Remark4.11, PDF22–24.',
  [16,17,18,22,23,24],[17,23],
  r'The full displayed arguments in these ranges were read. Proposition3.7 treats a formal Enriques family with a Cossec–Verra polarization and finite-flat tau-part of length two. The polarized lifting theorem distinguishes nonsupersingular lifting over \(W(k)\) from supersingular lifting over \(W(k)[\sqrt2]\).',
  r'No corresponding conclusion for every Enriques surface over \(W(k)\), or for the rank-eight target, is imported. Lemma3.6 refers to Bombieri–Mumford rather than printing a new proof and repeats the plus-sign issue. Its statement remains human; that literal formula is qualified. The other hypotheses and the argument cannot be transferred merely by replacing six coordinates with twenty-four.',
  {'source_proof_form':'Proposition and lifting proofs printed; Lemma3.6 uses a citation-only proof.',
   'held_attached_source_binding':binding(ROOT/'inputs/TOME_I_B/library/arXiv_1007.0787/1007.0787.tex'),
   'held_attached_read_spans':[span(ROOT/'inputs/TOME_I_B/library/arXiv_1007.0787/1007.0787.tex',1488,1645)],
   'title_metadata_read':'PDF1 title and initial abstract/intro excerpt; official arXiv abstract and submission history separately opened.',
   'sign_qualification_key':'SIGN-01'}),
 source_card('Serre1956','Jean-Pierre Serre, Sur la topologie des variétés algébriques en caractéristique p, Mexico symposium contribution (1956; proceedings cited as1958 by Bombieri–Mumford), pp.24–53.',
  'https://csg.igrothendieck.org/wp-content/uploads/2024/05/serremex.pdf',
  '§20, Proposition15 and full proof, printed pp.50–51, concluding projective-quotient remark p.52 (PDF27–29). Title/introduction p.24 (PDF1); bibliography pp.52–53 (PDF29–30).',
  [],[1,26,27,28,29,30],
  r'The full Proposition15 proof and its quotient remark were read on original scans. It uses a sufficient number of regular representations and an invariant Veronese subring, then general linear sections of the quotient. Serre explicitly credits the classical construction to Godeaux.',
  r'The group here is a finite abstract group over an algebraically closed field, not the given non-étale finite-flat family. No minimum quadratic degree is asserted. The special cyclic example assumes \(p\ge5\). The preceding material on page49 was read as context; it is not a new imported theorem.',
  {'source_proof_form':'Printed full argument, including the stated omission of the quotient-embedding verification; cited foundational results are identified but not all recursively re-read.'})
 ]
 dump('SOURCE_RECEIPTS',{'packet':PREFIX,'recorded_at_utc':now(),'reader':CREDIT,'source_count':len(sources),'sources':sources,
  'source_body_policy':'Full PDFs, extracted text and rendered source pages remain exclusively in work/. Metadata only in the deliverable.',
  'raw_source_copies_in_deliverable':0,'source_access_counts':{'a':5,'b':0,'c':0},
  'generic_import_boundary':'The eighteen general imports are named in the incoming FINAL §15; root reported a separate full rereading at13:05:08.711074UTC. This reader read the whole table, not all eighteen external proofs again. No second access certificate is manufactured.',
  **ZERO})
 scope=r'For \(R=W(\overline{\mathbf F}_2)\) and the exact rank-eight Heisenberg group and three-regular-representation action of paper09, the supplied answer is \(d_{\min}=2\): a \(G\)-stable rank-twenty-one direct summand of quadratic equations cuts out a free relative complete intersection in \(\mathbf P_R^{23}\), with smooth projective geometrically connected surface quotient. Degree one is impossible. Individual invariance of all twenty-one equations is not required.'
 entry={'eid':EID,'label':'ques-p09-degree','proposed_human_tier':'d','checked_scope_latex':scope,
  'human_credits':'Jean-Pierre Serre; Michel Raynaud; Enrico Bombieri and David Mumford, explicitly crediting Miles Reid; Christian Liedtke; François Cossec and Igor Dolgachev. Godeaux is credited as the classical antecedent stated by Serre, without claiming a new reading of Godeaux.',
  'source_keys':[s['source_key'] for s in sources],
  'scope_comparison':r'The exact group family, regular-representation framework and free complete-intersection quotient method have primary human antecedents in Raynaud and Serre. The quadratic length-two construction and its restricted lifting theory have primary human antecedents in Bombieri–Mumford–Reid and Liedtke. The transmitted answer supplies the rank-eight integral stable quadratic system, its two base/evaluation loci, uniform jet and incidence estimates, and the lower bound for this exact action. No opened human source states this exact minimum over \(W(\overline{\mathbf F}_2)\). This is a bounded search finding, not a claim of universal novelty.',
  'access_reason':'d is a true assembly and exact-scope extension. It is not imposed because an accessible human statement lacks a printed proof, and it is not tier c for an unsuccessful search.',
  'exact_question_human_attribution':False,
  'exact_question_origin':'Restored AI manuscript; no named human source is credited with posing this exact optimization problem.',
  'answer_credit':'Supplied frozen FINAL of TAU_DEGREE_TWO_SECOND_REVIEW, GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort unexposed. Candidate conclusion was supplied to that worker, whose declared prior degree-eight exposure is retained in HISTORICAL_BINDINGS.',
  'raw_statement_binding':selection['raw_statement_binding'],'raw_input_file_bindings':selection['raw_input_file_bindings'],
  'argument_bindings':relevant_spans+proof_spans,'inherited_check_events':HISTORY_IDS,
  'inherited_event_binding_rule':'All three exact historical event objects and original clocks/actors/exposures are preserved; no independent-proof interpretation or answer is added.',
  'limits':[r'This packet does not adjudicate \(d_{\min}=2\). It is a provenance comparison of a supplied proof.',
            r'The answer concerns a stable equation space, not a system of twenty-one individually invariant quadrics.',
            r'The cover \(Y/R\) is not asserted smooth; \(Y\to X\) includes an infinitesimal central torsor.',
            r'No explicit numerical tuple of twenty-one equations is certified by this packet; finite checks in the incoming proof are not proofs of its uniform claims.',
            r'The length-two Enriques results and their Witt lifting conditions cannot be promoted to the rank-eight theorem.',
            'SIGN-01 qualifies the mixed-characteristic formula in the two modern human sources.',
            'The general eighteen-import table is inherited from the supplied proof and separately reviewed by root, not a new complete external rereading here.'],
  'current_mathematical_status':'No verdict by this packet. Original question and supplied proposed answer kept distinct.',
  'root_approved':False,'new_independent_credit':0,'strict_movement':0,'printed_in_current_tome':False,'reader':CREDIT}
 assert '\\\\(' not in entry['checked_scope_latex'] and '\\\\)' not in entry['checked_scope_latex']
 dump('ENTRY_MAP',{'packet':PREFIX,'recorded_at_utc':now(),'reader':CREDIT,'entries':[entry],'proposed_occurrence_count':1,
                   'proposed_tiers':{'a':0,'b':0,'c':0,'d':1},**ZERO})
 exposure={'packet':PREFIX,'recorded_at_utc':now(),'reader':CREDIT,'type':'source-aware human-provenance comparison',
  'given_conclusion_before_reading':r'\(d_{\min}=2\)','full_target_proof_supplied':True,'proof_read_in_entirety':binding(PROOF),
  'other_isolated_proofs_opened':False,'statement_only_independence_claimed':False,'subagents_spawned':0,
  'direct_AI_material_read':[{'kind':'restored AI paper09 exact question, action, construction and closing credits','binding':binding(PAPER)},
     {'kind':'historical proof-aware referee and receipt','bindings':[binding(old_referee),binding(old_receipt)]},
     {'kind':'supplied current FINAL, seal and exposure record','bindings':[binding(PROOF),binding(PROOF.with_name('FINAL.seal.json')),binding(imported_exposure)]}],
  'earlier_session_exposure':'This continuing agent prepared Picard human-provenance packets01–09, including the paper09 family, and retains those exposures. It was not a fresh reader for this task.',
  'indirect_AI_material':'The incoming FINAL and EXPOSURE describe their author’s prior degree-eight proof and statement-only packet. Those earlier proof files were not opened by this reader.',
  'web_snippet_exposures':['An Emergent Mind result for arXiv:1007.0787 appeared among search results; treated as an AI/automated-aggregator lead only and not opened or used as human provenance.',
    'ResearchGate, MaRDI, MathOverflow, Scribd, Studylib, Scirate, Wikipedia, ATLAS and other third-party search snippets appeared. Their snippets are retained in raw web responses; no mathematical claim relies on them.',
    'Recent2026 named-author results on fake quadrics and other topics were not promoted to human sources; no author-name inference established their provenance.'],
  'incoming_root_messages':['Parent supplied the Enriques-book locator and described its own prior text reading and failed download.',
     'Parent reported rereading all eighteen generic imports and reproducing code/diff/twenty bindings at2026-12-10T13:05:08.711074UTC. This is an incoming root attestation, not this reader’s computation.',
     'Parent approved packet09 and stated the current human union178 at2026-12-10T13:10:47.876497UTC; the actual approval union is rechecked by this program.'],
  'outgoing_findings':'The sign issue SIGN-01 was promptly communicated to root. No defect in the supplied FINAL follows from that unrelated literal source formula.',
  **ZERO}
 dump('AI_EXPOSURE',exposure)
 search={'packet':PREFIX,'recorded_at_utc':now(),'reader':CREDIT,
   'actual_order':'The input question/action, its Raynaud credit and the supplied proof were read; the parent’s precise Enriques-book lead was opened directly; the restored attached library was searched and its Liedtke TeX read/identified; focused primary-web follow-ups then checked Raynaud, original Bombieri–Mumford, Liedtke and Serre. This records the actual sequence and does not invent an exhaustive attached-library examination before the supplied lead.',
   'attached_search':{'path':str(WORK/'attached_library_search.txt'),'binding':binding(WORK/'attached_library_search.txt'),'pattern':'Arithmetic Moduli and Lifting|Enriques Surfaces I|p-torsion.*sch.ma|Enriques.*III|Godeaux.Serre|Serre.s construction','scope':'Restored inputs/TOME_I_B/library .txt and .tex files;25 file matches. Search hits alone are not full readings.'},
   'attachment_limit':'The restored work tree contains TOME_I_B and its library. The other originally attached books and their full human LIBRARY_INDEX were not all rematerialized for this task. No universal negative result is inferred.',
   'misleading_index_boundary':'inputs/TOME_I_B/index/LIBRARY.tsv is an AI entry-to-library crosswalk, not the human LIBRARY_INDEX. It was inspected as metadata only and supplies no human authority.',
   'web_response_bindings':[binding(p) for p in sorted(WORK.glob('web_*.json'))],
   'first_pre_compaction_queries_observed':['Bombieri Mumford Enriques surfaces three quadrics Reid characteristic 2 regular representation finite group rank eight','Witt Enriques quadrics'],
   'first_pre_compaction_result_status':'The earlier displayed results are retained as session observations in the continuation summary, not reconstructed as raw capture bytes. The decisive primary PDFs were subsequently fetched and read afresh.',
   'queries_and_outcomes':[
    {'queries':['Christian Liedtke Arithmetic moduli and lifting Enriques surfaces pdf quadrics W(k)','Raynaud 1979 contre exemple Picard tau groupe diédral 4.2.6'],'outcome':'Located the exact primary arXiv and Numdam sources; third-party snippets excluded from evidence.'},
    {'queries':['Raynaud quadrics Picard','Godeaux quadrics group eight','dihedral complete intersection Witt'],'outcome':'No retrieved opened source gave the exact rank-eight quadratic minimum; unrelated recent results not relied upon.'},
    {'queries':['Serre1961 Exemples variétés projectives caractéristique p non relevables47 108109 pdf','Serre Sur la topologie variétés algébriques caractéristique p1958 numéro20 pdf','Liedtke Lemma3.6 invariant erratum'],'outcome':'Serre1961 metadata and a CAPTCHA wall; primary Serre symposium scan later obtained. No primary correction of the sign formula was found in this bounded search.'},
    {'queries':['Serre Sur la topologie filetype:pdf','Exemples de variétés projectives Serre pdf'],'outcome':'Institutional bibliography led to a complete original symposium scan; §20 was read directly.'},
    {'queries':['group scheme quadrics eight','dihedral quadrics characteristic2','twenty-one quadrics group'],'outcome':'No exact target statement located; unrelated pencil/del Pezzo/fake-quadric results excluded.'}],
   'negative_result_scope':r'Only the sources and queries actually recorded here were searched. No located primary human text states the exact minimum over \(W(\overline{\mathbf F}_2)\). This is not a priority theorem.',
   'tier_c_proposals':0,**ZERO}
 dump('SEARCH_RECORDS',search)
 print(json.dumps({'prepared_at_utc':now(),'proposal_count':1,'proposed_tiers':{'d':1},'approved_union':len(rows),'human_source_cards':len(sources),'old_files_bound':len(old),'next':'Write and inspect SCOPE_COMPARISON, then --freeze.'},indent=2))

def all_bindings(obj):
 if isinstance(obj,dict):
  if isinstance(obj.get('path'),str) and 'sha256'in obj and 'bytes'in obj:yield obj
  for v in obj.values():yield from all_bindings(v)
 elif isinstance(obj,list):
  for v in obj:yield from all_bindings(v)
def validate(enforce_current_unplaced=True):
 failures=[];checked=0
 for p in REC.glob(PREFIX+'_*.json'):
  if p.name.endswith('_FREEZE.json') or p.name.endswith('_VALIDATION.json'):continue
  for b in all_bindings(json.loads(p.read_text())):
   pp=Path(b['path'])
   try:
    if 'line_start'in b:
     data=b''.join(pp.read_bytes().splitlines(keepends=True)[b['line_start']-1:b['line_end']])
    else:data=pp.read_bytes()
    assert len(data)==b['bytes'] and digest(data)==b['sha256']
    checked+=1
   except Exception as e:failures.append({'binding':b,'error':repr(e)})
 rows,ap=approved_union()
 em=json.loads((REC/(PREFIX+'_ENTRY_MAP.json')).read_text())
 assert len(em['entries'])==1 and em['entries'][0]['eid']==EID
 if enforce_current_unplaced:assert EID not in rows
 selection=json.loads((REC/(PREFIX+'_SELECTION.json')).read_text())
 snapshot_ids=set()
 for f in selection['current_approved_union']['approval_file_bindings']:
  for e in json.loads(Path(f['path']).read_text()).get('human_placements',[]):
   if e.get('eid'):snapshot_ids.add(e['eid'])
 assert len(snapshot_ids)==178 and EID not in snapshot_ids
 assert em['proposed_tiers']=={'a':0,'b':0,'c':0,'d':1}
 text=(REC/(PREFIX+'_SCOPE_COMPARISON.md')).read_text()
 assert 'SIGN-01'in text and '45131697f6328ae40d6bc76fbc057fda85986d8404f2335c53ca2512e75e294e'in text
 own_scope=em['entries'][0]['checked_scope_latex']
 assert '\\\\('not in own_scope and '\\\\)'not in own_scope
 assert not failures, failures
 return {'packet':PREFIX,'validated_at_utc':now(),'administrative_only':True,'result':'PASS',
  'file_and_span_bindings_checked':checked,'approved_union_at_validation':len(rows),
  'selected_union_overlap':sorted(set([EID])&set(rows)),'frozen_selection_union_overlap':[],
  'live_unplaced_gate_enforced':enforce_current_unplaced,'exact_occurrences':1,'proposed_tiers':{'a':0,'b':0,'c':0,'d':1},
  'historical_event_occurrences_preserved':3,'human_primary_source_cards':5,
  'finite_mathematical_tests_run':0,'mathematical_verification_claimed':False,'source_copies_in_deliverable':0,
  'no_original_or_central_file_writer':True,**ZERO}
def freeze():
 p=REC/(PREFIX+'_FREEZE.json')
 if p.exists():raise RuntimeError('Freeze already exists')
 v=validate();dump('VALIDATION',v)
 paths=sorted(REC.glob(PREFIX+'_*'))
 paths.extend([B/'code/picard_tau_degree_two_01.py',B/'code/picard_tau_degree_two_sources_01.py'])
 obj={'packet':PREFIX,'frozen_at_utc':now(),'reader':CREDIT,'status':'Unapproved one-row source-aware human-provenance proposal',
      'proposed_tiers':{'a':0,'b':0,'c':0,'d':1},'approved_union_at_freeze':178,
      'artifacts':[binding(q) for q in paths if q.is_file()],'validation':v,**ZERO}
 p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 for q in paths+[p]:q.chmod(q.stat().st_mode & ~0o222)
 print(json.dumps({'freeze':binding(p),'validated':v},indent=2))
def verify():
 p=REC/(PREFIX+'_FREEZE.json');j=json.loads(p.read_text())
 for b in j['artifacts']:assert binding(b['path'])==b
 v=validate(enforce_current_unplaced=False)
 print(json.dumps({'verify_at_utc':now(),'freeze':binding(p),'result':'PASS','validation_now':v},indent=2))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--freeze',action='store_true');ap.add_argument('--verify-frozen',action='store_true');ns=ap.parse_args()
 if ns.verify_frozen:verify()
 elif ns.freeze:freeze()
 else:build()
