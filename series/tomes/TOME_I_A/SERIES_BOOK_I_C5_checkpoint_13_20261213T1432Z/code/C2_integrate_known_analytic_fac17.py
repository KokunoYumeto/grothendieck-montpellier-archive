"""Integrate 17 separately reviewed known AG scopes; preserve two documentary holds."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION';P=R.parent/'records/C2'
Q2=P/'KNOWN_AG_BASIC_02/batch02';Q3=P/'KNOWN_AG_BASIC_03';Q4=P/'KNOWN_AG_BASIC_04'
SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode';WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat();csv.field_size_limit(10000000)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_text())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=j(C/'CURRENT_STATE.json');assert(state['printed_occurrences'],state['printed_units'])==(434,273)
assert state['current_exact_pair_visual_ready']
assert not(C/'UNIT_MANIFEST_KNOWN_ANALYTIC_FAC17.json').exists()
gates=j(C/'KNOWN_ANALYTIC_FAC17_ROOT_GATES.json')
assert set(gates)=={'ag02','ag03','ag04'}
for name,g in gates.items():
 assert g['status']=='PASS',name
 assert sha(R.parent/g['review_path'])==g['sha256'],name
rootgate=gates
for d,n in [(Q2,'READ_ONLY_SEAL_BATCH02.json'),(Q3,'PACKET_SEAL.json'),(Q4/'batch01','READ_ONLY_SEAL_BATCH01.json'),(Q4/'batch02','READ_ONLY_SEAL_BATCH02.json')]:
 for x in j(d/n)['files']:
  p=d/x.get('path',x.get('name'));assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
rows2=j(Q2/'OCCURRENCE_PROPOSALS_BATCH02.json')['proposals']
all3=j(Q3/'ADMISSION_PROPOSAL.json')['rows'];rows3=all3[:5];assert all3[5]['row_id']=='AG:modules-lemma-coherent-change-rings'
rows4=sum([j(Q4/b/('OCCURRENCE_PROPOSALS_'+b.upper()+'.json'))['proposals'] for b in ['batch01','batch02']],[])
groups={'ag02':rows2,'ag03':rows3,'ag04':rows4};allrows=rows2+rows3+rows4;assert len(allrows)==17
for group,rr in groups.items():assert sorted(rootgate[group]['approved_ids'])==sorted(x['row_id'] for x in rr),group
source=Path('/tmp/series_book_i_c2/recovery/selected_sources/AG_KNOWN_SOURCE_REVIEW_01/STACKS_INTEGRATION.jsonl')
assert sha(source)=='855e0ecf54c8f6d4793f16a4085c8a1b66794f94d0258ccdaf0a57ca5e60c6b6'
wanted={x['source_id']:x for x in allrows};found={}
for n,line in enumerate(source.open(),1):
 o=json.loads(line)
 if o.get('id') in wanted:
  x=wanted[o['id']];h=hashlib.sha256(o['statement'].encode()).hexdigest();assert h==x['original_statement_sha256'];found[x['row_id']]={'line':n,'original_statement_sha256':h}
assert len(found)==17
_,inv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in inv}
assert all(im[x['row_id']]['printed_label']=='not printed' and not im[x['row_id']]['status'] for x in allrows)
holds=['AG:modules-lemma-coherent-change-rings','AG:sheaves-lemma-locally-constant-irreducible']
holdbefore={x:im[x].copy() for x in holds}
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv')
assert not set(found)&{x['row_id'] for x in ad}
own={'ag02':C/'KNOWN_AG02_BATCH02_A_DISTINCT_REVIEW.md','ag03':C/'KNOWN_AG03_A_DISTINCT_REVIEW.md','ag04':C/'KNOWN_AG04_A_DISTINCT_REVIEW.md'}
ownhash={'ag02':'cd00e2254d177e6ddb86495353c5acfe6de09925ddd73b781016c77fb74719cf','ag03':'a6ff86a61ec797475cd06be74033ae41d52729c51500dbfaa63c15e83eee0b89','ag04':'b91cbe370a49b80e5d831f5eaac138359ef313ab1bec76c7d05ecda771f8c661'}
for k,p in own.items():assert sha(p)==ownhash[k]
addendum=C/'KNOWN_AG02_BATCH02_CITATION_ADDENDUM.md';assert sha(addendum)=='f4d8389dd6266fe2bb764ddcdfc8436a1c4884c83cb9beef613b91ec3fbb240a'
pat=re.compile(r'\\begin\{(proposition|lemma|definition|theorem|remark)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
def chunks(t):
 ms=list(pat.finditer(t));out={}
 for i,m in enumerate(ms):out[m[3]]=t[m.start():ms[i+1].start() if i+1<len(ms) else len(t)].strip()+'\n'
 return out
q2text=(Q2/'KNOWN_AG_BASIC_02_BATCH02.tex').read_text()
old='This is the stalk formula in Serre, GAGA, \\S3, no.~9,\nformula~(1), together with its natural morphism\n\\cite{C2AGBasic02GAGA}, or the general pullback-stalk formula in\nStacks, Lemma~6.26.4, Tag~0098 \\cite{C2AGBasic02Stacks0098}.'
new='Taking stalks in Serre, GAGA, \\S3, no.~9, Definition~2\nand its canonical morphism gives this identification\n\\cite{C2AGBasic02GAGA}; the explicit general pullback-stalk\nformula is Stacks, Lemma~6.26.4, Tag~0098\n\\cite{C2AGBasic02Stacks0098}.'
assert q2text.count(old)==1;q2text=q2text.replace(old,new)
blocks=chunks(q2text)
for b in ['batch01','batch02']:blocks.update(chunks((Q4/b/('KNOWN_AG_BASIC_04_'+b.upper()+'.tex')).read_text()))
fac=(Q3/'FAC_CONDITION3_FRAGMENT.tex').read_text()
para=re.compile(r'\\paragraph\{([^}]+)\}\s*\\label\{([^}]+)\}\s*',re.S)
matches=list(para.finditer(fac));assert len(matches)==6
cuts=['These statements are the construction','This is\n\\cite','These are the construction','See \\cite','This is \\cite']
for i,m in enumerate(matches[:5]):
 body=fac[m.end():matches[i+1].start()].strip();at=body.index(cuts[i]);math=body[:at].strip();cite=body[at:].strip()
 if i==3:
  math=math.replace('Let $(X,\\mathcal A)$ be a ringed space.', 'Let $(X,\\mathcal A)$ be a ringed space with a sheaf of unital rings $\\mathcal A$, not necessarily commutative.')
 if i==1:
  # Preserve the complete consequence before the source sentence.
  assert 'independent of the' in math
 blocks[m[2]]='\\begin{proposition}['+m[1].rstrip('.')+']\n\\label{'+m[2]+'}\n'+math+'\n\\end{proposition}\n\n'+cite+'\n'
 blocks[m[2]]=blocks[m[2]].replace('c2ag03FAC','C2AGBasic02FAC')
intro=fac[fac.index('\\subsection'):matches[0].start()]
start=intro.index('The final statement on coherent quotients');intro=intro[:start]
intro=intro.replace('c2ag03FAC','C2AGBasic02FAC').replace('Cited facts on \\v{C}ech cohomology and coherent quotients','Operators and comparisons for \\v{C}ech cohomology')
staged={};chapter={}
def stage(rel,new):staged[rel]=((R/rel).read_text() if (R/rel).exists() else '',new)
top='chapters/02_known_topology.tex';old=(R/top).read_text()
toplabels=['c2agbasic02:irreducible-open-cover']+[x['label'] for x in rows3]
stage(top,old+'\n\\subsection{Irreducibility and open coverings}\n\n'+blocks[toplabels[0]]+'\n'+intro+'\n'+'\n'.join(blocks[x] for x in toplabels[1:]))
for x in toplabels:chapter[x]=Path(top).name
analytic='chapters/03_known_analytic_geometry.tex'
labels4=[x['label'] for x in rows4];labels2=[x['label'] for x in rows2 if x['label']!='c2agbasic02:irreducible-open-cover']
stage(analytic,'\\section{Analytic spaces and modules}\n\\noindent\\textbf{Methods.} Local holomorphic charts, induced sheaves of functions, and pullback of modules along a morphism of locally ringed spaces.\n\n'+'\n'.join(blocks[x] for x in labels4)+'\n\\subsection{Analytic modules and analytification}\n\n'+'\n'.join(blocks[x] for x in labels2))
for x in labels4+labels2:chapter[x]=Path(analytic).name
t=(R/'TOME.tex').read_text();anchor='\\input{chapters/03_known_geometry.tex}';assert t.count(anchor)==1
stage('TOME.tex',t.replace(anchor,anchor+'\n\\input{chapters/03_known_analytic_geometry.tex}'))
bib=(Q2/'BIBLIOGRAPHY_BATCH02.tex').read_text()
bib=bib.replace('DOI: 10.5802/aif.59. \\S1, no.~3, and \\S3, no.~9.','DOI: 10.5802/aif.59. \\S1, nos.~1--4, and \\S3, no.~9, Definition~2.')
bib=bib.replace('II, \\S1, no.~30, pp.~223--224.','I, \\S3, nos.~18--23, pp.~212--216; I, \\S4, nos.~27--28, pp.~219--221; II, \\S1, no.~30, pp.~223--224.')
bt=(R/'TOME_BIBLIOGRAPHY.tex').read_text();keys=re.findall(r'\\bibitem\{([^}]+)\}',bib);assert not any('\\bibitem{'+k+'}' in bt for k in keys)
stage('TOME_BIBLIOGRAPHY.tex',bt.replace('\\end{thebibliography}',bib+'\n\\end{thebibliography}'))
# All proposed edits are now concrete; remaining checks are before mutation.
assert len(chapter)==17
for k,fn in chapter.items():assert sum(m[3]==k for m in pat.finditer(staged['chapters/'+fn][1]))==1
before=C/'KNOWN_ANALYTIC_FAC17_BEFORE';assert not before.exists();before.mkdir()
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:(before/name).write_bytes((C/name).read_bytes())
dump(before/'AFFECTED_INVENTORY_ROWS.json',{'printed_candidates':{x:im[x] for x in found},'holds':holdbefore,'inventory_sha256':sha(R/'INVENTORY.tsv')})
for rel,(old,new) in staged.items():
 (R/rel).write_text(new);(C/('KNOWN_ANALYTIC_FAC17_'+Path(rel).stem+'.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
extra=j(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json');manifest=[];bindings=[]
for group,rr in groups.items():
 for x in rr:
  rid=x['row_id'];label=x['label'];fn=chapter[label];t=(R/'chapters'/fn).read_text();statement=next(m[4].strip() for m in pat.finditer(t) if m[3]==label)
  if group=='ag03':credit='Jean-Pierre Serre, Faisceaux algébriques cohérents, Annals of Mathematics61 (1955),197–278';loc=x['locator'];scope=x['qualification']
  else:credit=x['credit'];loc='; '.join(x['source_locators']);scope=x['reason']
  if label=='c2agbasic02:analytification-stalks':
   loc='Serre, GAGA §3 no.9, Definition2 and canonical morphism; explicit pullback stalk formula: Stacks Lemma6.26.4, Tag0098'
   scope+=' The unsupported numbered locator formula(1) is replaced by Definition2 plus the explicit Stacks stalk lemma; exact source metadata remains frozen.'
  key='C2KnownAnalyticFAC17_'+label.replace(':','_').replace('-','_');assert key not in extra['sources']
  cluster='C2 known analytic FAC17:'+rid;rootreview='../'+rootgate[group]['review_path']
  full=[]
  if group=='ag03' or 'FAC' in loc:full.append('Jean-Pierre Serre, Faisceaux algébriques cohérents, Annals of Mathematics, second series,61(1955),197–278')
  if 'GAGA' in loc:full.append('Jean-Pierre Serre, Géométrie algébrique et géométrie analytique, Annales de l’Institut Fourier6(1956),1–42, DOI10.5802/aif.59')
  if 'SGA1' in loc:full.append('Alexander Grothendieck and collaborators, Revêtements étales et groupe fondamental(SGA1), Lecture Notes in Mathematics224, Springer1971; recomposed edition Documents Mathématiques3, SMF2003; ExposéXII by Mme M.Raynaud from unpublished notes of A.Grothendieck')
  if 'Stacks' in loc:full.append('The Stacks Project Authors, The Stacks Project, https://stacks.math.columbia.edu')
  assert full,label
  component={'tier':'a','full_source':'; '.join(full),'locator':loc,'actual_reader':SIGN+'; TOME_I_A; /root, /root/integrate_tome_a and '+('/root/fresh_substack_04tu' if group=='ag03' else '/root/fresh_full_boundary'),'actual_scope_read':scope,'access_boundary':'Only bounded primary readings recorded in '+str(own[group].relative_to(R))+'; historical proof fields not displayed. Shared BASIC04 source session counted once.'}
  extra['sources'][key]=component
  evidence=str(own[group].relative_to(R))+('; '+str(addendum.relative_to(R)) if group=='ag02' else '')
  ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':scope,'proof_record':'chapters/'+fn,'comparison_record':evidence,'credited_to':credit+'. Known human result; no novelty or independent reproof claimed.','human_source_placement':'Tier(a): '+loc,'remaining_admission_work':'Exact known scope admitted; new exact-pair build/visual gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_ANALYTIC_FAC17:'+rid,'proof_sha256':sha(R/'chapters'/fn),'comparison_sha256':sha(own[group])})
  human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Complete exact known human statement, separately read and cited.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:loc},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Individual primary scope and exact original statement compared; no priority claim.','evidence':evidence+'; KNOWN_ANALYTIC_FAC17_EXACT_BINDINGS.json','original_reader':component['actual_reader'],'root_approval_record':rootreview,'printed_label':label})
  manifest.append([label,fn,[cluster],[rid]]);bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'source':found[rid],'scope':scope,'known_proof_reprinted':False})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json',extra);dump(C/'UNIT_MANIFEST_KNOWN_ANALYTIC_FAC17.json',manifest)
events=[]
def event(group,when,actor,evidence):
 labels=[x['label'] for x in groups[group]]
 events.append({'statement_id':labels[0],'date':when,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS exact known human scopes','scope':str(len(labels))+' complete known assertions and exact primary source comparison; no historical proof field read. '+('The sixth coherent-quotient occurrence remains HOLD.' if group=='ag03' else ''),'evidence':evidence,'independence':'Source-aware Condition3 review; no independent reproof.','linked_statement_ids':';'.join(labels)})
for group in groups:
 event(group,rootgate[group]['at'],'/root','../'+rootgate[group]['review_path'])
 event(group,j(own[group].with_suffix('.receipt.json'))['at'],'/root/integrate_tome_a',str(own[group].relative_to(R))+('; '+str(addendum.relative_to(R)) if group=='ag02' else ''))
event('ag02',rows2[0]['review_completed_utc'],'/root/fresh_full_boundary','../records/C2/KNOWN_AG_BASIC_02/batch02/SOURCE_AWARE_REVIEW_BATCH02.md')
event('ag03',j(Q3/'PACKET_SEAL.json')['sealed_utc'],'/root/fresh_substack_04tu','../records/C2/KNOWN_AG_BASIC_03/SOURCE_AWARE_REVIEW.md')
event('ag04',j(Q4/'batch02/OCCURRENCE_PROPOSALS_BATCH02.json')['review_completed_utc'],'/root/fresh_full_boundary','../records/C2/KNOWN_AG_BASIC_04/batch01/SOURCE_AWARE_REVIEW_BATCH01.md; ../records/C2/KNOWN_AG_BASIC_04/batch02/SOURCE_AWARE_REVIEW_BATCH02.md; one shared source-reading session')
write(C/'KNOWN_ANALYTIC_FAC17_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_ANALYTIC_FAC17_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[434,273],'expected_after':[451,290],'new_inventory_rows':0,'new_occurrences':17,'new_units':17,'new_events':9,'bindings':bindings,'holds_unchanged':holdbefore,'all_original_statement_hashes_verified':True,'historical_proof_fields_read':False,'new_findings':False,'pdf_gate':'pending exact new pair','bibliography_correction_addendum':str(addendum.relative_to(R))})
for name in ['C2_ADJUDICATIONS.tsv','C2_HUMAN_ENTRY_CENSUS.tsv','C2_EXTRA_HUMAN_SOURCE_KEYS.json']:
 (C/('KNOWN_ANALYTIC_FAC17_'+name+'.diff')).write_text(''.join(difflib.unified_diff((before/name).read_text().splitlines(True),(C/name).read_text().splitlines(True),fromfile=name+' before',tofile=name+' after')))
print(json.dumps({'at':NOW,'expected_after':[451,290],'events':9,'changed_sources':list(staged)}))
