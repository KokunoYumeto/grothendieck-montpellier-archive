"""Place six separately read classical statements without reprinting known proofs."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION';P=R.parent/'records/C2/KNOWN_STACKS_FINAL6'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat();SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode';WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=json.loads((C/'CURRENT_STATE.json').read_text());assert(state['printed_occurrences'],state['printed_units'])==(405,253)
assert not(C/'UNIT_MANIFEST_KNOWN_FINAL6.json').exists()
seal=json.loads((P/'ROOT_PACKET_01.seal.json').read_text())
for x in seal['files']:
 p=P/x['file'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
specs=json.loads((P/'ROOT_ADMISSION_PROPOSAL_01.json').read_text())['rows'];ids={x['row_id'] for x in specs};csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open() as f:raw={x['eid']:x for x in csv.DictReader(f,delimiter='\t') if x['eid'] in ids}
assert len(raw)==6
for x in specs:assert hashlib.sha256(raw[x['row_id']]['text'].encode()).hexdigest()==x['source_text_sha256']
_,iv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in iv};assert all(not im[i]['status'] and im[i]['printed_label']=='not printed' for i in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');assert not ids&{x['row_id'] for x in ad}
web={'09XI':['turn493287208view0','mathematics24–92;comments97–170'],'0AFS':['turn493287208view1','23–24'],'0AH2':['turn493287208view2','24–35'],'0EC0':['turn800738630view0','23–42'],'0APE':['turn800738630view1','23–45'],'0APF':['turn800738630view2','22–25']}
checks={
'09XI':'All five equivalent conditions, Jacobson radical, finite and integral algebras separately, and unique root in1+I are retained. Exact polynomial degree and n>=1 verified. Entire displayed proof read, with its expressly omitted details still omitted. Gabber and Raynaud originals were not opened; attribution is via Stacks.',
'0AFS':'Noetherian local hypothesis, finite global dimension equivalence and all prime localizations. Entire short published proof read; the three referenced dependency proofs are not recursively claimed as read. No global finite-dimensional assertion for arbitrary regular Noetherian rings.',
'0AH2':'Any ideal of a G-ring, with flatness and Noetherian geometrically regular fibres. Full displayed proof and exact G-ring/regular-map definitions read. Matsumura original is not represented as opened.',
'0EC0':'Both directions for a Noetherian characteristic-p ring; no finite Frobenius hypothesis. Entire displayed proof read. Kunz original not opened, credit via the actual Stacks source.',
'0APE':'Source-square cartesian convention and both identity and cocycle equations, with exact source-target orientation, morphisms and displayed pair construction. Full displayed source proof read; its three explicit omitted verifications are not claimed independently filled.',
'0APF':'Arbitrary morphism and equivalence with descent data, not effectivity. Exact cocycle and morphisms read in023V. Complete displayed short proof depends on0APE, also read.'}
body=['# Distinct source review: final six assigned Stacks occurrences','','Author: '+WHO+'.','Actual completion: '+NOW+'.','','PASS for the six exact known human scopes under Condition3. The complete4364-byte derivative and3702-byte root review, all six original indexed statement blocks and their full payload hashes, and all six official mathematical statements and displayed proofs were actually read or checked. No claim is made of recursively reading cited dependencies or unopened original papers.','',
'Additional context read in this review:09XE23–46 (turn615101532view0);07GH21 (turn615101532view1);07BZ22–26 (turn615101532view2);0APD21–24 (turn615101532view3);023V23–35 (turn615101532view4). These are actual primary definitions, not inferred conventions.','',
'Existing manuscript tag searches and bounded comparison found only special uses of09XI in05_henselian.tex, not its full five-clause statement; the six new exact scopes have distinct labels. No existing proof is removed. The classification of groupoid descent is categorical and makes no new effectivity claim.','',
'| Exact occurrence | Actual source read | Scope and limits |','|---|---|---|']
for x in specs:body.append('| '+x['row_id']+' | '+x['url']+'; '+str(web[x['tag']])+' | '+checks[x['tag']]+' |')
body+=['','The known statements are placed respectively with henselian inputs, regularity/completion inputs, and descent/groupoid conventions. Only statements, citations and the useful displayed construction are printed; full known proofs remain cited. No fresh independent proof, human expert review, formal certificate, mathematical novelty or NewFindings entry is claimed. Exact new PDF gates are pending.','']
review=C/'KNOWN_FINAL6_DISTINCT_REVIEW.md';review.write_text('\n'.join(body));review.chmod(0o444)
dump(review.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'sha256':sha(review),'ids':sorted(ids),'web':web,'status':'PASS exact known scopes','independent_reproof':False})
t=(P/'KNOWN_FINAL6.tex').read_text();pat=re.compile(r'\\begin\{lemma\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{lemma\}',re.S)
matches=list(pat.finditer(t));assert len(matches)==6
chunks={}
for i,m in enumerate(matches):
 stop=matches[i+1].start() if i+1<len(matches) else len(t);chunks[m[1]]=t[m.start():stop].split('\\subsection{',1)[0].strip()+'\n'
chapters={};staged={}
def stage(rel,text):
 p=R/rel;staged[rel]=(p.read_text() if p.exists() else '',text)
def append(rel,text):stage(rel,(R/rel).read_text()+'\n'+text)
append('chapters/05_known_etale.tex','\\subsection{Henselian pairs}\n\n'+chunks['known-henselian-pair-characterizations'].replace(' etale',r" \'etale"));chapters['09XI']='05_known_etale.tex'
regular='\\subsection{Regular rings and their completions}\n\n'
for tag in ['0AFS','0AH2','0EC0']:
 x=next(x for x in specs if x['tag']==tag);regular+=chunks[x['proposed_label']]+'\n';chapters[tag]='07_known_formal_geometry.tex'
append('chapters/07_known_formal_geometry.tex',regular)
groupoid='\\subsection{Cartesian groupoids and descent data}\n\n'+chunks['known-cartesian-groupoid-pairs']+'\n'+chunks['known-cech-groupoid-descent-data'].replace('Cech',r'\v{C}ech')
p=R/'chapters/06_natural_bundles.tex';old=p.read_text();anchor='\\section{Principal parts';assert old.count(anchor)==1
stage('chapters/06_natural_bundles.tex',old.replace(anchor,groupoid+'\n'+anchor));chapters['0APE']=chapters['0APF']='06_natural_bundles.tex'
for rel,(a,b) in staged.items():
 (R/rel).write_text(b);(C/('KNOWN_FINAL6_'+Path(rel).stem+'.diff')).write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
ep=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(ep.read_text());manifest=[];bindings=[]
for x in specs:
 rid=x['row_id'];tag=x['tag'];label=x['proposed_label'];chapter=chapters[tag];text=(R/'chapters'/chapter).read_text();statement=next(m[2].strip() for m in pat.finditer(text) if m[1]==label)
 key='C2KnownFinal6'+tag;cluster='C2 known FINAL6:'+tag;assert key not in extra['sources']
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':x['credit'].split('; ',1)[1]+'; Tag'+tag+'; '+x['url'],
 'actual_reader':SIGN+'; TOME_I_A; /root; '+WHO,'actual_scope_read':checks[tag],'access_boundary':'Root source review '+seal['sealed_at_utc']+'; distinct review '+NOW+'. Exact reading limits in '+str(review.relative_to(R))+'.'}
 extra['sources'][key]=component
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':checks[tag],
 'proof_record':'chapters/'+chapter,'comparison_record':str(review.relative_to(R)),'credited_to':x['credit']+'. Known human result, no novelty or independent proof claimed.',
 'human_source_placement':'Tier(a): '+component['locator'],'remaining_admission_work':'Exact known scope admitted; new exact PDF gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none',
 'printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_FINAL6:'+rid,'proof_sha256':sha(R/'chapters'/chapter),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Exact known human statement, separately read and cited.','checked_scope':statement,'human_source_keys':key,
 'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact inspected human theorem; no priority claim.',
 'evidence':str(review.relative_to(R))+'; KNOWN_FINAL6_EXACT_BINDINGS.json','original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_STACKS_FINAL6/ROOT_SCOPE_REVIEW.md','printed_label':label})
 manifest.append([label,chapter,[cluster],[rid]]);bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'original_text_sha256':x['source_text_sha256'],'statement_at':raw[rid]['statement_at'],'proof_at':raw[rid]['proof_at'],'scope':checks[tag]})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(ep,extra);dump(C/'UNIT_MANIFEST_KNOWN_FINAL6.json',manifest)
links=';'.join(x['proposed_label'] for x in specs)
events=[]
for when,actor,evidence in [(seal['sealed_at_utc'],'/root','../records/C2/KNOWN_STACKS_FINAL6/ROOT_SCOPE_REVIEW.md'),(NOW,'/root/integrate_tome_a',str(review.relative_to(R)))]:
 events.append({'statement_id':specs[0]['proposed_label'],'date':when,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS exact known human scopes','scope':'Six complete known statements, exact original variants and bounded primary text reads; omitted proofs and unreopened dependencies remain explicit.','evidence':evidence,'independence':'Source-aware Condition3 review, not a fresh proof.','linked_statement_ids':links})
write(C/'KNOWN_FINAL6_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_FINAL6_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[405,253],'expected_after':[411,259],'new_inventory_rows':0,'new_occurrences':6,'new_units':6,'new_events':2,'bindings':bindings,'all_source_payload_hashes_verified':True,'new_findings':False,'pdf_gate':'pending exact pair'})
print(json.dumps({'at':NOW,'expected_after':[411,259],'review_sha256':sha(review)}))
