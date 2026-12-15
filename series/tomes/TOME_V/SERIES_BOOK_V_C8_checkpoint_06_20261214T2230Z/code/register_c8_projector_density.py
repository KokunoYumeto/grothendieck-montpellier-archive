"""Register the fully checked arbitrary-projector density classification once."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, io, json, re

B=Path('/workspace/scratch/296bc080f52a'); R=B/'work/TOME_V'; A=B/'agent_work'; W=R/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'
chapter='chapters/04_period_comparison.tex'
eid='E:POLISH_TOPOLOGY_PERIODS:prop:projector-frobenius-density'
originals=['BV-E-003544','BV-A-004113']
files=['INVENTORY','CHECK_EVENTS','PROVENANCE_ACCESS','PROVENANCE','LIBRARY_LINKS','VERDICTS','SOURCE_FINDINGS','LITERATURE','GLOSSARY']
tables={}; staged={}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for name in files:
    with (R/(name+'.tsv')).open(newline='') as f:
        rd=csv.DictReader(f,delimiter='\t'); tables[name]=(rd.fieldnames,list(rd))
def rows(name): return tables[name][1]
def add(name,data,key):
    fields, rr=tables[name]
    assert set(data)<=set(fields),(name,set(data)-set(fields))
    assert not any(x[key]==data[key] for x in rr),(name,data[key])
    rr.append({k:data.get(k,'') for k in fields})
def stage_text(path,text): staged[path]=text
baseline={n:len(rows(n)) for n in files}
expected={'INVENTORY':5613,'CHECK_EVENTS':2014,'PROVENANCE_ACCESS':463,'PROVENANCE':817,'LIBRARY_LINKS':321,'VERDICTS':285,'SOURCE_FINDINGS':110,'LITERATURE':370,'GLOSSARY':156}
assert baseline==expected,(baseline,expected)
assert any(x['finding_id']=='BV-SF-0110' for x in rows('SOURCE_FINDINGS'))
assert any(x['identifier']=='PeriodTangCycles2017v3' for x in rows('LITERATURE'))
assert sha(A/'projector_density_reproof.md')=='03b11b7cb5e6fdc4deb31cd4abb2808955a3cfebaa59b0567c027778ea1841a7'
assert sha(A/'projector_density_exposure.json')=='1c6efe503172b9682d1e09a57dee9bf9e23cfbb8b711894c6d614f66236cad4e'
fragment=(A/'projector_density_publication.tex').read_text()
assert fragment.count('\\begin{proof}')==fragment.count('\\label{proof:')==fragment.count('\\textbf{Proof outline.}ङ'.replace('ङ',''))==4
assert '$' not in fragment and '\\tag{' not in fragment
specs=[
(463,'prop:period-projector-semilinear-formula','proposition','Every rank-one idempotent is transported by the displayed basis map and inverse; semilinear conjugation gives exactly C=0 and A sigma(h)+B=hD.'),
(464,'lem:period-projector-weighted-base-change','lemma','Faithful crystalline base change gives both directions of fixedness; the sum of local degrees multiplies numerator and denominator by [M:L], with only finite-place O(1) changes.'),
(465,'thm:period-projector-density-classification','theorem','For arbitrary number field and arbitrary rank-one projector, the full weighted limit is zero for a finite fixed set and one half for an infinite fixed set. Infinite fixity forces Hodge preservation, a lifted nonscalar Frobenius endomorphism, and its imaginary-quadratic spectral projector. Absolute coefficient Frobenius fixes it at split primes and exchanges complementary projectors at inert primes. Exact base-change weights and unconditional Chebotarev give the limit.'),
(466,'cor:period-projector-original-density-bound','corollary','The complete original E/A assertion is proved at its literal arbitrary-field and arbitrary-projector scope: its lower weighted density equals the computed full limit and is at most one half, hence at most three quarters. The original local equation is retained through the arbitrary-projector coordinate proposition. No CM or Hodge-kernel hypothesis is introduced.')]
statements={}
for number,label,env,reason in specs:
    assert '\\label{'+label+'}' in fragment
    match=next(m for m in re.finditer(r'\\begin\{'+env+r'\}(?:\[[^\]]*\])?.*?\\end\{'+env+r'\}',fragment,re.S) if '\\label{'+label+'}' in m.group())
    statements[label]=match.group()
    assert not any(x['row_id']==f'BV-CURRENT-{number:04d}' for x in rows('INVENTORY'))
path=R/chapter; text=path.read_text()
assert not any('\\label{'+label+'}' in text for _,label,_,_ in specs)
anchor='\\subsection{CM and the ordinary theta correction}'
assert text.count(anchor)==1
stage_text(path,text.replace(anchor,fragment+'\n\n'+anchor,1))
root_record=W/'c8_projector_density_root_comparison.md'
assert root_record.exists() and (A/'projector_density_postfreeze_comparison.md').exists()

human='Pierre Berthelot; Arthur Ogus; William Messing; Barry Mazur; Alexander Grothendieck with Jean Dieudonné; Joseph H. Silverman; Jesse Thorner; Asif Zaman'
source_keys='PeriodBerthelotOgusCrystalline1978; PeriodMessingCrystals1972; PeriodMazurMessingUniversal1974; PeriodEGAIII1; C3EllipticSilverman2009; PeriodThornerZamanChebotarev2018v3'
locators='Original main.tex context800–902, complete statement837–851/proof852–862; complete companion JSONL physical70; U01174; result400.20. BO7.4–7.5 and7.26.2–3; MessingV.1.10 pp157–158; MM I.4.1.1p44,I.4.1.4–4.2.1pp46–49,II.1.5–1.6pp65–66; EGAIII1 5.4.1–2pp156–157; SilvermanIII.4.12pp74–75,VI.5.1.1–5.2pp173–174; Thorner–Zaman2018v3Theorem1.1p2. Exact actor-specific scopes are retained in the root/worker comparisons.'
record_paths='records/work_in_progress/c8_projector_density_root_comparison.md; records/work_in_progress/c8_projector_density_postfreeze_comparison.md; records/work_in_progress/c8_projector_density_exposure.json; records/work_in_progress/c8_projector_density_postfreeze_exposure.json'
checks={}
for number,label,env,reason in specs:
    for actor,kind,outcome in [
        ('/root/projector_density_reproof','independent re-proof','Complete primary-publication-assisted reconstruction frozen before native target, companion or neighboring project proof exposure at2026-12-14T21:42:24.262401Z;33171bytes;SHA25603b11b7cb5e6fdc4deb31cd4abb2808955a3cfebaa59b0567c027778ea1841a7. Complete post-freeze native comparison and all source/incidental exposure recorded. '+reason+' No numerical proof evidence, human expert review or proof-assistant certification is claimed.'),
        ('/root','targeted proof check','Root read the complete frozen proof, full publication, four outlines, entire post-freeze comparison and compact post-freeze ledger. Whole mathematical chain, all actual maps/inverses and exact original scope checked. Bounded native/extracted primary reading is recorded by actor in c8_projector_density_root_comparison.md; no whole-book or full returned-registry reading is claimed. '+reason)]:
        event=dict(statement_id=label,date=now,who=credit+'; '+actor,type=kind,outcome=outcome)
        rows('CHECK_EVENTS').append(event)
        checks.setdefault(label,[]).append(dict(event,record_at=f"CHECK_EVENTS.tsv:{len(rows('CHECK_EVENTS'))+1}"))
    refs='; '.join(x['record_at'] for x in checks[label])
    current=f'BV-CURRENT-{number:04d}'
    add('INVENTORY',dict(row_id=current,source='paper',source_id=label,kind=env,statement=statements[label],place=chapter,printed_label=label,status='proved',checks=json.dumps(checks[label],ensure_ascii=False),credited_to=human+'; supplied AI statement separately credited; current derivation: '+credit,reason=reason,assessment_state='assessed',source_core_eid=eid if number==466 else '',current_statement_ids=current,source_record_refs=record_paths,assessment_note='Complete new printed statement with labeled proof. Original E/A disposition belongs only to CURRENT0466. No priority claim.'),'row_id')
    add('PROVENANCE_ACCESS',dict(statement_id=label,tier='d',origin='Complete current proof assembled from the cited human inputs and explicit current maps; supplied AI target provenance remains separate.',statement_faithfulness=reason,formal_or_ai_check=refs,human_expert_review='None newly recorded.',source_locators=locators,page='Awaiting the next matching full build.'),'statement_id')
    add('PROVENANCE',dict(statement=label,role='uses',names=human,sources=source_keys+'; C3EllipticOriginal2026AI; PeriodTangCycles2017v3 (original-route comparison only, not a proof input)',locators=locators,new_and_whose='Complete exact-map reconstruction by '+credit+'; no priority claim.',read=record_paths,checked_by=credit+'; /root; /root/projector_density_reproof',checked_at=now),'statement')
cor=specs[-1][1]; cor_reason=specs[-1][3]
protected={}
for row in rows('INVENTORY'):
    if row['row_id'] in originals:
        assert not row['status'].strip()
        protected[row['row_id']]={k:v for k,v in row.items() if k.startswith('source_') or k in ['historical_check_refs','source','source_id','kind','row_id']}
        row.update(statement=statements[cor],place=chapter,printed_label=cor,status='proved',checks=json.dumps(checks[cor],ensure_ascii=False),credited_to=human+'; original AI provenance retained; current proof '+credit,reason=cor_reason,assessment_state='assessed',current_statement_ids='BV-CURRENT-0466',assessment_note='Complete original arbitrary-L/arbitrary-projector assertion retained in source_statement. The lower bound and local formula are proved without CM/kernel restrictions. CURRENT0463–0465 are separate new printed results; only CURRENT0466 carries this E/A disposition.')
        assert all(row[k]==v for k,v in protected[row['row_id']].items())
assert set(protected)==set(originals)
refs='; '.join(x['record_at'] for x in checks[cor])
add('VERDICTS',dict(unit='U01174',item=eid,statement=statements[cor],verdict='IN_PAPER',paper='TOME_V',label=cor,reason='/'.join(originals)+'; '+cor_reason,source_opened=locators,check=refs),'unit')
add('LIBRARY_LINKS',dict(eid=eid,library_number='400.20',tome='TOME_V',label=cor),'eid')

bibpath=R/'TOME_references.bib'; bt=bibpath.read_text(); entries=(A/'projector_density_bibliography.bib').read_text()
newkeys=re.findall(r'@\w+\{([^,]+),',entries)
assert newkeys==['PeriodBerthelotOgusCrystalline1978','PeriodThornerZamanChebotarev2018v3']
assert all('{'+key+',' not in bt for key in newkeys)
assert '{PeriodTangCycles2017v3,' in bt
stage_text(bibpath,bt+'\n'+entries)
add('LITERATURE',dict(identifier=newkeys[0],authors='Pierre Berthelot; Arthur Ogus',title='Notes on Crystalline Cohomology',date='1978',used_for='Natural crystalline–de Rham comparison, functoriality, reduction and complete-base comparison in the full projector-density classification.',reading_scope=credit+'; /root: complete indexed Cor7.4/proof,Remark7.5/naturality diagram,pp7.4–7.5, and7.26.2–3/proof,pp7.33–7.34; no native-page or whole-PDF inspection/hash claimed. /root/projector_density_reproof: pre-freeze7.4–7.5; post-freeze7.25–7.26.3/proof and governing complete-DVR hypotheses. Incidental excerpts and failed HTTP503 downloads are recorded with exact extract hashes in the retained ledgers. Root unrelated AppendixB erratum search exposure is not used and receives no finding.',address='https://math.bu.edu/people/yangzhe/BO_Crystalline.pdf#page=1',local_source_sha256=''),'identifier')
add('LITERATURE',dict(identifier=newkeys[1],authors='Jesse Thorner; Asif Zaman',title='A Unified and Improved Chebotarev Density Theorem',date='27 October 2018, arXiv version3',used_for='Unconditional quadratic split/inert prime counts; the precise weighted partial summation is proved in the current text.',reading_scope=credit+'; /root: complete extracted§1.1 and Theorem1.1, native printedp2. /root/projector_density_reproof: returned§1.1p1 and Theorem1.1p2, with incidental followingp3 discussion/corollaries. No whole-paper reading claimed. The possible exceptional-zero contribution is lower order for the fixed field; no zero hypothesis is used.',address='https://arxiv.org/pdf/1803.02823',local_source_sha256='3c019952ee21660631da1b51811c1fbc034e613f8415b84ddc360557bd5a7695'),'identifier')
updates={
'PeriodMessingCrystals1972':'/root: native150,151,157,158,171,172,173. /root/projector_density_reproof: V§1setup and admissible filtrations150–151; entireV.1.10proof157–158; V2.1excerpts,V2.3,V3.2–3.4 and Appendix1.2–1.3 excerpts as precisely logged. The given-lift Hom criterion is the input; hypotheses are verified.',
'PeriodMazurMessingUniversal1974':'/root: full-body native44,46,47,48,49,65,66; this additional body reading supplements without rewriting the earlier introductory-only record. /root/projector_density_reproof: IntroductionIII,I4.1.1p44,I4.1.4–4.2.1pp46–49,IIintrop60 andII§1pp62–66. Exact Cech maps and duality variance are printed. Full-body SHA25654486ccb86cad19118bfdb9d1e56386b18a45c63529254f1a1f7b7d110ca5eee.',
'PeriodEGAIII1':'/root: native156,157,158; PDF SHA2563ed59fe81da07f1ab685ddc54a93128a364419d4ddafbc7affcd8abc8b401605. /root/projector_density_reproof: original French5.4.1 complete proof and5.4.2pp156–157; separately fetched source bytes and hash in the exposure ledger. The complete-noetherian/proper/separated finite-type hypotheses are checked for the actual existing scheme.',
'C3EllipticSilverman2009':'/root: native74,75,173,174. /root/projector_density_reproof: returnedIII4.12and quotient construction74–75,VI5.1.1–5.2pp173–174; incidentalVI5.3–5.5pp175–176 and metadata/theorem-search matches are logged. General uniformization references cited by Silverman were not separately read; the present text proves its complex Lie-flow and inverse-integral construction.',
'PeriodBerthelotMessingCrystalline1979':'/root: actual native27,31,32,33,34; PDF SHA2566859a7622a276a2bffb80b8bcc02ab643ff8f15bfcab847f072ac98ea2626a45. Density worker did not directly reread this source; its direct dual-universal-extension route uses Mazur–Messing, and its post-freeze link to the integrated Hom theorem retains that theorem\'s attributed sources.',
'PeriodTangCycles2017v3':'/root/projector_density_reproof: before freeze, Definition2.3.1p7,Lemma2.1.3/proofpp4–5,Theorem2.3.5proofp8,Section5.2 including completeCor5.2.3proofp23; author-hosted same passage also read. /root: native4,23 and extracted3,7, as separately recorded. No Tang corollary is load-bearing here; source-finding110 has its own exact intermediate-claim scope and no full-corollary verdict.',
'C3EllipticOriginal2026AI':'Supplied AI provenance remains separate from human mathematical inputs. /root and /root/projector_density_reproof read the complete native context800–902,target837–862,and full companion JSONLrecord70 only after the density worker\'s full freeze. Root additionally read worklistU01174; worker received its identifier then checked the complete target inventory rows. Original source fields and historical credit are retained.'}
for row in rows('LITERATURE'):
    if row['identifier'] in updates: row['reading_scope']+='\n\nC8 projector-density comparison, '+now+': '+updates[row['identifier']]+' Exact actor receipts: '+record_paths+'.'
add('GLOSSARY',dict(french='densité pondérée de fixité cristalline',english='weighted crystalline-Frobenius fixedness density',notation=r'\(\delta(e)\)',meaning='The residue-characteristic-cutoff fixed-place sum weighted by [L_v:Q_p] log(p)/(p-1), divided by [L:Q] times the corresponding rational-prime sum. For an elliptic rank-one projector its full limit is zero or one half.',defined_tome='thm:period-projector-density-classification',notes='The finite-extension numerator and denominator acquire the same degree factor. Absolute coefficient Frobenius is retained.'),'english')

for src in ['projector_density_reproof.md','projector_density_freeze.json','projector_density_exposure.json','projector_density_postfreeze_comparison.md','projector_density_postfreeze_exposure.json','projector_density_publication.tex','projector_density_bibliography.bib']:
    stage_text(W/('c8_'+src),(A/src).read_text())
summary='CURRENT0463–0466 print the exact arbitrary-projector semilinear equation, full finite-extension weight identity, complete zero-or-one-half density classification, and original three-quarter corollary. Only CURRENT0466 decides BV-E-003544/BV-A-004113, U01174, result400.20. All four complete proofs and all source-exposure scopes are retained. No CM or kernel restriction and no zero hypothesis is added; no source finding beyond Tang110 is created.'
for name in ['NEW_FINDINGS.md','PROGRESS_LEDGER.md','TOME_PLAN.md']:
    p=R/name;stage_text(p,p.read_text()+'\n\n## Complete projector-density classification — '+now+'\n\n'+summary+'\n')
p=R/'TOME.tex'; t=p.read_text(); mark='source finding~\\ref{source-finding:109}.'
assert mark in t
pos=t.index('\\end{enumerate}',t.index(mark))
item=r'''\item For an arbitrary rank-one de Rham projector on an elliptic curve
 over any number field, the complete weighted Frobenius-fixity limit is
 zero or one half.  We give the exact semilinear equation, all scalar
 extension maps and the original three-quarter bound;
 Theorem~\ref{thm:period-projector-density-classification} and
 Corollary~\ref{cor:period-projector-original-density-bound},
 pp.~\pageref{thm:period-projector-density-classification}--\pageref{cor:period-projector-original-density-bound}.
'''
stage_text(p,t[:pos]+item+t[pos:])
p=R/'PLAN_OF_TOME.tex';t=p.read_text();mark='the non-CM absolute Frobenius obstruction at every unramified good place'
assert mark in t
stage_text(p,t.replace(mark,mark+', the complete weighted density classification for arbitrary rank-one projectors',1))
statepath=W/'c8_current_state.json';state=json.loads(statepath.read_text());state['utc']=now
for name in files:
    if name!='GLOSSARY':state['counts'][name]=len(rows(name))
state['counts']['blank_status']=sum(not x['status'].strip() for x in rows('INVENTORY'))
state['counts']['current_statements']=sum(x['row_id'].startswith('BV-CURRENT-') for x in rows('INVENTORY'))
state['counts']['bib_entries']=len(re.findall(r'@\w+\s*\{',bt+'\n'+entries))
state['original_rows_decided_this_session']+=2;state['current_results_added_this_session']+=4;state['provenance_tiers']['d']+=4
state['active_work']=[x for x in state['active_work'] if 'weighted-density projector' not in x.lower()]
state['projector_density']=summary
stage_text(statepath,json.dumps(state,ensure_ascii=False,indent=2)+'\n')
assert len(rows('SOURCE_FINDINGS'))==110
for name,(fields,rr) in tables.items():
    if name=='SOURCE_FINDINGS':continue
    out=io.StringIO(newline='');wr=csv.DictWriter(out,fieldnames=fields,delimiter='\t');wr.writeheader();wr.writerows(rr)
    stage_text(R/(name+'.tsv'),out.getvalue())
receipt={'utc':now,'credit':credit,'currents':[f'BV-CURRENT-{n:04d}' for n,_,_,_ in specs],'originals':originals,'original_mapping':'BV-CURRENT-0466 only','baseline':baseline,'counts':state['counts'],'glossary_rows':len(rows('GLOSSARY')),'checks':checks,'publication':{'lines':len(fragment.splitlines()),'bytes':len(fragment.encode()),'sha256':hashlib.sha256(fragment.encode()).hexdigest()},'frozen_proof_sha256':sha(A/'projector_density_reproof.md'),'frozen_exposure_sha256':sha(A/'projector_density_exposure.json'),'root_comparison':{'path':str(root_record.relative_to(R)),'sha256':sha(root_record)},'worker_comparison_sha256':sha(A/'projector_density_postfreeze_comparison.md'),'source_findings_added':0,'new_bibliography_entries':newkeys,'source_fields_preserved':True,'no_compilation_performed':True,'raw_sources_excluded':['projector_density_exposure_raw.json','projector_density_postfreeze_web_raw.json','projector_sources/'],'registration_script_sha256':sha(Path(__file__))}
stage_text(W/'c8_projector_density_registration.json',json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
stage_text(W/'c8_projector_density_delivery.md','# Final projector-density delivery\n\nCredit: '+credit+'.\n\n'+summary+'\n\nThe final publication has '+str(len(fragment.splitlines()))+' lines and SHA256 `'+receipt['publication']['sha256']+'`. Root reported its complete 700-line reading, all four outlines, complete post-freeze comparison and exposure check, and authorized this single integration after Tang released canonical writes. The independent proof and pre-freeze exposure hashes remain unchanged. The exact actor-specific primary reading remains in the unmodified root comparison and copied worker ledgers. No compilation was performed.\n\nRegistration UTC: '+now+'.\n')
# All checks and all content generation precede this single mutation pass.
for p,content in staged.items():
    tmp=p.with_name(p.name+'.projector-density-tmp');tmp.write_text(content);tmp.replace(p)
print(json.dumps(receipt,ensure_ascii=False,indent=2))
