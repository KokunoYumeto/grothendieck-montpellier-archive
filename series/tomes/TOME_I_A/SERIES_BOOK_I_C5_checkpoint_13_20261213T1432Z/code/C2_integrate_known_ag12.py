"""Place twelve individually reviewed classical AG occurrences, without known proof reprinting."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1]; C=R/'records/C2_INTEGRATION'; P=R.parent/'records/C2/KNOWN_AG_BASIC_01'; Q=R.parent/'records/C2/KNOWN_AG_BASIC_02/batch01'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat(); SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode'; WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
if (C/'KNOWN_AG01_A_DISTINCT_REVIEW.receipt.json').exists():
 NOW=json.loads((C/'KNOWN_AG01_A_DISTINCT_REVIEW.receipt.json').read_text())['at']
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=json.loads((C/'CURRENT_STATE.json').read_text());assert(state['printed_occurrences'],state['printed_units'])==(421,260)
assert not(C/'UNIT_MANIFEST_KNOWN_AG12.json').exists()
seal=json.loads((P/'ROOT_PACKET_01.seal.json').read_text())
for x in seal['files']:
 p=P/x['path'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
a=json.loads((P/'ROOT_ADMISSION_PROPOSAL_01.json').read_text())['rows'];b=json.loads((Q/'OCCURRENCE_PROPOSALS_BATCH01.json').read_text())['proposals']
assert sha(Q.parent/'ROOT_DISTINCT_REVIEW_BATCH01.md')=='060094348f853506ae5b86ac18150f500b261c12154ec62bd0a4e1dcc7a8e655'
source=Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
assert sha(source)=='855e0ecf54c8f6d4793f16a4085c8a1b66794f94d0258ccdaf0a57ca5e60c6b6'
wanted={x['source_id']:x for x in a+b}; found={}
with source.open() as f:
 for n,line in enumerate(f,1):
  o=json.loads(line)
  if o.get('id') not in wanted:continue
  x=wanted[o['id']];assert hashlib.sha256(o['statement'].encode()).hexdigest()==x['original_statement_sha256']
  fields=x['original_input'].get('read_fields')
  if fields:
   assert n==x['original_input']['source_line'];assert all(o.get(k)==v for k,v in fields.items())
   assert hashlib.sha256(line.rstrip('\n').encode()).hexdigest()==x['original_input']['source_line_sha256'] or hashlib.sha256(line.encode()).hexdigest()==x['original_input']['source_line_sha256']
  else:assert n==x['original_input']['source_jsonl_line']
  found[x['row_id']]={'source_line':n,'original_statement_sha256':x['original_statement_sha256']}
assert len(found)==12
ids=set(found);csv.field_size_limit(10000000)
_,iv=read(R/'INVENTORY.tsv'); im={x['row_id']:x for x in iv}
assert all(not im[i]['status'] and im[i]['printed_label']=='not printed' for i in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');assert not ids&{x['row_id'] for x in ad}
review=C/'KNOWN_AG01_A_DISTINCT_REVIEW.md'
findings={
'known-ag-proper-formal-completion':'The proper Noetherian complete-base equivalence is for coherent compatible systems, not arbitrary systems. All p>=0 and the topological formal-functions comparison are retained. The exponent shift n+1 is only reindexing.',
'known-ag-pure-flat-descent':'Purity means universal injectivity as R-modules. Complete module effective descent and flatness descent combine, with the displayed cocycle orientation correct. No scheme-theoretic radicial substitution or flatness hypothesis on S/R.',
'known-ag-cech-refinement-colimit':'Cohomology maps are independent of refinement choices. Pairwise intersection refinements give filteredness; removing repeated open members gives the stated set-sized cofinal family. No acyclicity or comparison isomorphism in higher degree claimed.',
'known-ag-cech-degree-zero':'The sheaf gluing axiom identifies every covering H0 with global sections, naturally and compatibly with refinements and module scalars. Tag09V1 is not used as an H0 source.',
'known-ag-reduction-functorial':'Factorization of a reduced source through the target reduction is unique; uniqueness gives identities and composition. No reducedness of the original source required.',
'known-ag-locally-constant-definition':'The word constant refers to a sheaf, not a presheaf. The site definition specializes to open neighbourhoods; no local connectedness hypothesis.',
'known-ag-quasi-affine-modules':'Quasi-compact open U has a finite principal cover. The canonical global-module map and localization criterion agree with the entire 0EHM assertion and associated-module formulas. No affineness of U is inferred.',
'known-ag-finite-etale-split-fibre':'Flat, proper, finite presentation, nonempty geometrically connected reduced fibres and connected base are retained. The exact split-fibre criterion is in the complete 0C0J proof. Uniqueness is of the pair with its descent isomorphism, not of an unmarked cover.'}
lines=['# Distinct review of eight known AG occurrences','', 'Author: '+WHO+'.','Actual completion: '+NOW+'.','','PASS for the eight exact known-human scopes. The complete5865-byte derivative, entire7764-byte root scope review, all eight original statement/citation payloads and all six sealed payloads were compared. Historical proof fields were not displayed or used. This is a source-aware Condition3 comparison, not an independent reproof or a novelty claim.','',
'Primary text was actually reread from the serialized official Stacks responses outside the authored tree. Reading scope: 088C22–29 complete statement/proof;02OC23–34 complete theorem/proof/footnote;08XA24–32 complete theorem/proof and its correction comments;08XD23–54 complete theorem/proof;08WE22–99 and154–258, including module-purity conventions53–58 and standing assumption184;09UY18–39 definition/refinement, and only the following lemma start40–50;01EG23–33 complete lemma/proof;035622–24 and01HP23–27 complete statements/displayed proofs;0EHM23–28 complete lemma/proof;093Q21–26 complete definition;01I722–28 and01I923–32 complete statements/proofs;004S22–25 connected/nonempty convention;0EHN18–109 including complete formal-system definition, affine equivalence and completion functor, but not the rest of that section;0880 equation17;0C0J22–41 complete proposition/proof. These are bounded primary-text readings, not a claim to have opened every linked dependency or historical original. The 08WE context response contains line gaps and is not described as a whole-section read.','',
'The cached search snippets preceding09UY were displayed but are not used as evidence. No source body is copied into the authored book or records. Cache hashes are hashes of serialized tool responses, not downloaded HTML/PDF bytes. No published page-image collation is claimed. EGA/FAC/FGA/Mesablishvili and Montpellier references present in original metadata remain unclaimed as newly opened in this review.','',
'| Label | Exact comparison |','|---|---|']
for x in a:lines.append('| '+x['proposed_label']+' | '+findings[x['proposed_label']]+' |')
lines+=['','All statements are printed with exact primary citations, not their known proofs. The separate four-entry AG02 review completed11:09:10 and root distinct review11:11:10 are also favorable. Their full French-transcription and Dieudonne/01S4 reading limits remain in their own immutable receipts. No mathematical statement is changed by the permitted shortening of the Jacobson commentary. New exact build/visual gates remain pending.','']
if review.exists():assert review.read_text()=='\n'.join(lines)
else:review.write_text('\n'.join(lines));review.chmod(0o444)
cachebase=source.parent
if not review.with_suffix('.receipt.json').exists():dump(review.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'sha256':sha(review),'ids':[x['row_id'] for x in a],'status':'PASS exact known scopes','historical_proof_fields_read':False,'independent_reproof':False,'cache_hashes':{p.name:sha(p) for p in sorted(cachebase.glob('AG_known_*.json'))},'root_packet_seal_sha256':sha(P/'ROOT_PACKET_01.seal.json')})
pat=re.compile(r'\\begin\{(proposition|lemma|definition|theorem)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
def getchunks(t):
 ms=list(pat.finditer(t));out={}
 for i,m in enumerate(ms):
  stop=ms[i+1].start() if i+1<len(ms) else len(t)
  out[m[2]]=t[m.start():stop].split('\\subsection{',1)[0].strip()+'\n'
 return out
chunks=getchunks((P/'KNOWN_AG_BASIC_01.tex').read_text())|getchunks((Q/'KNOWN_AG_BASIC_02_BATCH01.tex').read_text());assert len(chunks)==12
for k in chunks:chunks[k]=chunks[k].replace('Cech',r'\v{C}ech').replace(' etale',r" \'etale")
chunks['c2agbasic02:jacobson-neighbourhood']=chunks['c2agbasic02:jacobson-neighbourhood'].replace('The stated radical is the Jacobson radical:\nthe source explicitly uses that \\(V(I)\\) contains every maximal ideal.\nIt does not replace this hypothesis by containment in the nilradical.','The set \\(V(I)\\) contains every maximal ideal.')
staged={};chapters={}
def stage(rel,text):
 p=R/rel;staged[rel]=(p.read_text() if p.exists() else '',text)
def append(rel,heading,labels):
 old=staged.get(rel,((R/rel).read_text(),''))[1] if rel in staged else (R/rel).read_text()
 stage(rel,old+'\n'+heading+'\n\n'+'\n'.join(chunks[k] for k in labels))
 for k in labels:chapters[k]=Path(rel).name
append('chapters/01_known_completion.tex','\\subsection{Coherent modules on proper completions}',['known-ag-proper-formal-completion'])
specslabels=['c2agbasic02:spec-up-to-units','c2agbasic02:jacobson-neighbourhood']
stage('chapters/01_known_spectra.tex',r'''\section{Two elementary properties of spectra}
\noindent\textbf{Methods.} Unit invariance of vanishing sets and the maximal-ideal criterion for a closed subset to be nonempty.

'''+ '\n'.join(chunks[k] for k in specslabels))
for k in specslabels:chapters[k]='01_known_spectra.tex'
toplabels=['c2agbasic02:paracompact','known-ag-locally-constant-definition','known-ag-cech-refinement-colimit','known-ag-cech-degree-zero']
stage('chapters/02_known_topology.tex',r'''\section{Topological and sheaf-theoretic conventions}
\noindent\textbf{Methods.} Locally finite refinements, local sheaf identifications, and the refinement maps in \v{C}ech cohomology.

'''+ '\n'.join(chunks[k] for k in toplabels))
for k in toplabels:chapters[k]='02_known_topology.tex'
append('chapters/03_known_geometry.tex','\\subsection{Reduction and quasi-affine modules}',['known-ag-reduction-functorial','c2agbasic02:reduced-morphism-properties','known-ag-quasi-affine-modules'])
append('chapters/05_known_etale.tex',r'\subsection{Descent from one split geometric fibre}',['known-ag-finite-etale-split-fibre'])
rel='chapters/06_natural_bundles.tex';old=(R/rel).read_text();anchor='\\section{Principal parts';assert old.count(anchor)==1
stage(rel,old.replace(anchor,'\\subsection{Pure descent of flat modules}\n\n'+chunks['known-ag-pure-flat-descent']+'\n'+anchor));chapters['known-ag-pure-flat-descent']='06_natural_bundles.tex'
assert (R/'TOME_WITH_HIS_TEXT.tex').read_text().strip().endswith('\\input{TOME.tex}')
for stem in ['TOME']:
 p=R/(stem+'.tex');t=p.read_text()
 for before,after in [('01_known_completion','01_known_spectra'),('02_networks','02_known_topology')]:
  anchor='\\input{chapters/'+before+'.tex}';assert t.count(anchor)==1
  t=t.replace(anchor,anchor+'\n\\input{chapters/'+after+'.tex}')
 stage(stem+'.tex',t)
bp=R/'TOME_BIBLIOGRAPHY.tex';bt=bp.read_text();bib=(Q/'BIBLIOGRAPHY_BATCH01.tex').read_text();assert 'C2AGBasic02EGAI' not in bt
assert bt.count('\\end{thebibliography}')==1
stage('TOME_BIBLIOGRAPHY.tex',bt.replace('\\end{thebibliography}',bib+'\n\\end{thebibliography}'))
before=C/'KNOWN_AG12_BEFORE';before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:(before/name).write_bytes((C/name).read_bytes())
(before/'INVENTORY.tsv').write_bytes((R/'INVENTORY.tsv').read_bytes())
for rel,(old,new) in staged.items():
 p=R/rel;p.write_text(new);(C/('KNOWN_AG12_'+p.stem+'.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
ep=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(ep.read_text());manifest=[];bindings=[]
for x in a+b:
 isroot=x in a;rid=x['row_id'];label=x.get('proposed_label',x.get('label'));chapter=chapters[label];t=(R/'chapters'/chapter).read_text();statement=next(m[3].strip() for m in pat.finditer(t) if m[2]==label)
 scope=findings[label] if isroot else x['reason'];key='C2KnownAG12_'+label.replace(':','_').replace('-','_');cluster='C2 known AG12:'+rid;assert key not in extra['sources']
 localreview=review if isroot else C/'KNOWN_AG02_BATCH01_A_DISTINCT_REVIEW.md'
 rootreview='../records/C2/KNOWN_AG_BASIC_01/ROOT_SCOPE_REVIEW.md' if isroot else '../records/C2/KNOWN_AG_BASIC_02/ROOT_DISTINCT_REVIEW_BATCH01.md'
 loc='; '.join(x['urls']) if isroot else '; '.join(x['source_locators'])
 component={'tier':'a','full_source':x['credit'],'locator':loc,'actual_reader':SIGN+'; TOME_I_A; /root and /root/integrate_tome_a'+(' and /root/fresh_full_boundary' if not isroot else ''),'actual_scope_read':scope,'access_boundary':'Bounded primary readings only; exact scopes and source versions in '+str(localreview.relative_to(R))+' and '+rootreview+'. Historical AG proof field not read.'}
 extra['sources'][key]=component
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':scope,'proof_record':'chapters/'+chapter,'comparison_record':str(localreview.relative_to(R)),'credited_to':x['credit']+'. Known human result; no novelty or independent proof claimed.','human_source_placement':'Tier(a): '+loc,'remaining_admission_work':'Exact known scope admitted; new PDF gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_AG12:'+rid,'proof_sha256':sha(R/'chapters'/chapter),'comparison_sha256':sha(localreview)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Complete exact known human statement, separately read and cited.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:loc},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Individually inspected exact primary scope; no priority claim.','evidence':str(localreview.relative_to(R))+'; KNOWN_AG12_EXACT_BINDINGS.json','original_reader':component['actual_reader'],'root_approval_record':rootreview,'printed_label':label})
 manifest.append([label,chapter,[cluster],[rid]]);bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'source':found[rid],'scope':scope,'known_proof_reprinted':False})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(ep,extra);dump(C/'UNIT_MANIFEST_KNOWN_AG12.json',manifest)
events=[]
def event(rows,when,actor,evidence):
 labels=[x.get('proposed_label',x.get('label')) for x in rows]
 events.append({'statement_id':labels[0],'date':when,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS exact known human scopes','scope':str(len(rows))+' complete classical statements and bounded source/citation comparisons; no historical proof fields read.','evidence':evidence,'independence':'Source-aware Condition3 review; no independent reproof.','linked_statement_ids':';'.join(labels)})
event(a,seal['sealed_at_utc'],'/root','../records/C2/KNOWN_AG_BASIC_01/ROOT_SCOPE_REVIEW.md');event(a,NOW,'/root/integrate_tome_a',str(review.relative_to(R)))
event(b,b[0]['review_completed_utc'],'/root/fresh_full_boundary','../records/C2/KNOWN_AG_BASIC_02/batch01/SOURCE_AWARE_REVIEW_BATCH01.md')
event(b,'2026-12-11T11:11:10.061632+00:00','/root','../records/C2/KNOWN_AG_BASIC_02/ROOT_DISTINCT_REVIEW_BATCH01.md')
event(b,'2026-12-11T11:09:10.577606+00:00','/root/integrate_tome_a','records/C2_INTEGRATION/KNOWN_AG02_BATCH01_A_DISTINCT_REVIEW.md')
write(C/'KNOWN_AG12_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_AG12_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[421,260],'expected_after':[433,272],'new_inventory_rows':0,'new_occurrences':12,'new_units':12,'new_events':5,'bindings':bindings,'all_original_statement_hashes_verified':True,'historical_proof_fields_read':False,'new_findings':False,'pdf_gate':'pending exact pair'})
print(json.dumps({'at':NOW,'expected_after':[433,272],'review_sha256':sha(review),'staged_files':list(staged)}))
