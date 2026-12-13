"""Place eight separately read classical statements without reprinting known proofs."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1];C=R/'records/C2_INTEGRATION';P=R.parent/'records/C2/KNOWN_STACKS_DERIVED_ETALE'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat();SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode';WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:
  d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=json.loads((C/'CURRENT_STATE.json').read_text());assert(state['printed_occurrences'],state['printed_units'])==(397,245)
assert not(C/'UNIT_MANIFEST_KNOWN_DERIVED_ETALE8.json').exists()
seal=json.loads((P/'ROOT_PACKET_01.seal.json').read_text())
for x in seal['files']:
 p=P/x['file'];assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
specs=json.loads((P/'ROOT_ADMISSION_PROPOSAL_01.json').read_text())['rows'];ids={x['row_id'] for x in specs};csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open() as f:raw={x['eid']:x for x in csv.DictReader(f,delimiter='\t') if x['eid'] in ids}
assert len(raw)==8
for x in specs:assert hashlib.sha256(raw[x['row_id']]['text'].encode()).hexdigest()==x['source_text_sha256']
_,iv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in iv};assert all(not im[i]['status'] and im[i]['printed_label']=='not printed' for i in ids)
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');assert not ids&{x['row_id'] for x in ad}
web={'0911':['turn897615215view0','23–26;comments31–45'],'091D':['turn897615215view1','22–39'],'0921':['turn897615215view2','22–32;comments37–43'],'0G2X':['turn327189711view0','23–27'],'0GMT':['turn327189711view1','23–25'],'08SP':['turn327189711view2','20–36'],'0A44':['turn180737225view0','21–32'],'0A50':['turn180737225view1','22–33']}
checks={
'0911':'Uniform positive shift for each positive degree, finite A-module and Noetherian ring. This strengthens the dependence on the index compared with the already printed direct pro-zero corollary when its coefficient is finite over A; that corollary also permits finite B-coefficients and is retained unchanged. Both Artin–Rees and dimension-shift source arguments read. Quillen9.9 is a source credit in Stacks, not a newly opened original.',
'091D':'All five clauses in the exact variable-ring module category, with A the inverse limit and ring-linear transitions. Unbounded derived functor, degree0/1 product complex, ML vanishing, acyclic replacement and termwise-acyclic computation are retained. The source proof is by the abelian-group result07KW, separately read in full.',
'0921':'Canonical pro-isomorphism in D(A), not merely pro-homology; negative cohomological degrees and exact power transition maps included, with the full factorization footnote. Earlier coefficientwise Koszul pro-zero proof in01_local_algebra remains intact and has distinct broader coefficient notation. The source triangle has an inconsistent m/n index; the statement here uses the consistent augmentation.',
'0G2X':'The pro-category definition already printed does not state the covariant-functor characterization. The direction Nat(A_G,A_F) is retained. Colimits are explicitly over the opposite indexing categories, consistent with the earlier definition; the source omits the reverse construction, and no new proof is claimed.',
'0GMT':'All commutative ring maps and unbounded derived categories, without flatness. The published proof consists of two references; their full proofs were not newly read. The complete adjunction and both categories are stated.',
'08SP':'Full square-zero extension setup, fixed c:I→N and identified B-module kernel N; isomorphisms fix both N and B. Ext2 obstruction, Ext1 torsor and Ext0 automorphism group retained. The complete92.16 setup/proof was read; reversed A/A-prime notation in its parenthesis is not copied.',
'0A44':'Both the canonically normalized mu_n class and untwisted Hom(mu_n(k),Z/n) form, with field-map and automorphism compatibility. n is positive and invertible. The integral power-map torsor mentioned by the source is not asserted to be etale at primes dividing n.',
'0A50':'Complete long exact sequence, functoriality and restriction-difference maps for arbitrary schemes and abelian etale sheaves. Both published routes to injective-sheaf surjectivity read. The existing special Mayer–Vietoris application is replaced only by a local citation, not deleted.'}
body=['# Distinct source review: eight derived and étale inputs','','Author: '+WHO+'.','Actual completion: '+NOW+'.','','PASS for these eight exact known human occurrences under Condition3. The entire7074-byte derivative and4432-byte author review were read, along with all eight original indexed mathematical statements and all eight full official published statements and displayed proofs/arguments. The source payload and author-seal hashes were individually checked. The first large proposal display truncated part of its duplicate metadata; the actual original statements were separately displayed and read, and JSON fields were checked programmatically. No unread text receives proof-reading credit.','',
'Additional actual readings: full08SM setup/proof and comments (turn606310206view0,18–53); full07KW statement/proof and displayed comments (turn606310206view1,22–56);0CQC introduction and module conventions (turn606310206view2,18–39), with no claim of complete reading of that183-line section; full0BKC setup (turn180737225view2,22–25). Other transitive dependencies are not recursively reread. No fresh statement-blind proof, human expert review, certificate or novelty claim is made.','',
'Bounded manuscript comparison read01_local_algebra.tex lines1–110, all of05_known_limits.tex, the integral-normalization application and Mayer–Vietoris use in05_henselian.tex, and the opening conventions of05_known_etale.tex. These distinguish the exact full new scopes from existing applications. All pre-existing proofs are retained.','',
'| Exact occurrence | Actual primary read | Scope and disposition |','|---|---|---|']
for x in specs:body.append('| '+x['row_id']+' | '+x['url']+'; '+str(web[x['tag']])+' | '+checks[x['tag']]+' |')
body+=['','The pro-category statement is placed beside its existing definition; the Tor and Koszul statements beside completion; the derived limit and scalar adjunction in the derived chapter; the deformation obstruction beside transitivity; and the two etale facts in the etale-input section. Known proofs remain cited, with short mechanisms only. No NewFindings entry is justified by these eight known results. New exact PDF gates remain pending.','']
review=C/'KNOWN_DERIVED_ETALE8_DISTINCT_REVIEW.md';review.write_text('\n'.join(body));review.chmod(0o444)
dump(review.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'sha256':sha(review),'ids':sorted(ids),'web':web,'status':'PASS exact known scopes','independent_reproof':False})
t=(P/'KNOWN_DERIVED_ETALE.tex').read_text();pat=re.compile(r'\\begin\{lemma\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}(.*?)\\end\{lemma\}',re.S)
matches=list(pat.finditer(t));assert len(matches)==8
chunks={}
for i,m in enumerate(matches):
 stop=matches[i+1].start() if i+1<len(matches) else len(t);chunks[m[1]]=t[m.start():stop].split('\\subsection{',1)[0].strip()+'\n'
chapters={};staged={}
def stage(rel,text):
 p=R/rel;staged[rel]=(p.read_text() if p.exists() else '',text)
def append(rel,text):stage(rel,(R/rel).read_text()+'\n'+text)
completion='\\section{Tor transitions and derived Koszul towers}\n\\label{sec:known-completion-towers}\n\\emph{Methods: Artin--Rees, dimension shifting and truncation in the\nderived category.}\n\n'
for tag in ['0911','0921']:
 x=next(x for x in specs if x['tag']==tag);completion+=chunks[x['proposed_label']]+'\n';chapters[tag]='01_known_completion.tex'
stage('chapters/01_known_completion.tex',completion)
derived='\\section{Derived inverse limits and scalar adjunction}\n\\label{sec:known-derived-limits}\n\\emph{Methods: the two-term product complex, acyclic resolutions and\nderived extension--restriction adjunction.}\n\n'
for tag in ['091D','0GMT']:
 x=next(x for x in specs if x['tag']==tag);derived+=chunks[x['proposed_label']]+'\n';chapters[tag]='08_known_derived_limits.tex'
stage('chapters/08_known_derived_limits.tex',derived)
pro=chunks['known-pro-objects-covariant-functors'].replace('\\varinjlim_i',r'\varinjlim_{i\in\mathcal I^{\mathrm{op}}}').replace('\\varinjlim_j',r'\varinjlim_{j\in\mathcal J^{\mathrm{op}}}')
p=R/'chapters/05_known_limits.tex';old=p.read_text();anchor='\\begin{lemma}[Sections in an inverse limit]';assert old.count(anchor)==1
stage('chapters/05_known_limits.tex',old.replace(anchor,pro+'\n'+anchor));chapters['0G2X']='05_known_limits.tex'
append('chapters/08_known_cotangent.tex','\\subsection{Square-zero extension problems}\n\n'+chunks['known-cotangent-square-zero-obstruction']);chapters['08SP']='08_known_cotangent.tex'
etale='\\subsection{Canonical classes and open-cover cohomology}\n\n'+chunks['known-etale-gm-normalized-class']+'\n'+chunks['known-etale-mayer-vietoris'].replace('[Etale Mayer',r"[\'Etale Mayer")
append('chapters/05_known_etale.tex',etale);chapters['0A44']=chapters['0A50']='05_known_etale.tex'
p=R/'chapters/05_henselian.tex';old=p.read_text();anchor=r'Mayer--Vietoris \citep[Tag~0A50]{Stacks} consequently gives';assert old.count(anchor)==1
stage('chapters/05_henselian.tex',old.replace(anchor,r'Mayer--Vietoris (Lemma~\ref{known-etale-mayer-vietoris}) consequently gives'))
p=R/'TOME.tex';old=p.read_text();stage('TOME.tex',old.replace('\\input{chapters/01_local_algebra.tex}\n','\\input{chapters/01_local_algebra.tex}\n\\input{chapters/01_known_completion.tex}\n').replace('\\input{chapters/08_known_cotangent.tex}\n','\\input{chapters/08_known_derived_limits.tex}\n\\input{chapters/08_known_cotangent.tex}\n'))
for rel,(a,b) in staged.items():
 (R/rel).write_text(b);(C/('KNOWN_DERIVED_ETALE8_'+Path(rel).stem+'.diff')).write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=rel+' before',tofile=rel+' after')))
ep=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(ep.read_text());manifest=[];bindings=[]
for x in specs:
 rid=x['row_id'];tag=x['tag'];label=x['proposed_label'];chapter=chapters[tag];text=(R/'chapters'/chapter).read_text();statement=next(m[2].strip() for m in pat.finditer(text) if m[1]==label)
 key='C2KnownDerivedEtale'+tag;cluster='C2 known DERIVED_ETALE:'+tag;assert key not in extra['sources']
 component={'tier':'a','full_source':'The Stacks Project Authors, The Stacks Project.','locator':x['credit'].split('; ',1)[1]+'; Tag'+tag+'; '+x['url'],
 'actual_reader':SIGN+'; TOME_I_A; /root; '+WHO,'actual_scope_read':checks[tag],'access_boundary':'Root source review '+seal['sealed_at_utc']+'; distinct review '+NOW+'. Exact reading limits in '+str(review.relative_to(R))+'.'}
 extra['sources'][key]=component
 ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':checks[tag],
 'proof_record':'chapters/'+chapter,'comparison_record':str(review.relative_to(R)),'credited_to':x['credit']+'. Known human result, no novelty or independent proof claimed.',
 'human_source_placement':'Tier(a): '+component['locator'],'remaining_admission_work':'Exact known scope admitted; new exact PDF gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none',
 'printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_DERIVED_ETALE8:'+rid,'proof_sha256':sha(R/'chapters'/chapter),'comparison_sha256':sha(review)})
 human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Exact known human statement, separately read and cited.','checked_scope':statement,'human_source_keys':key,
 'human_exact_locations':json.dumps({key:component['locator']},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact inspected human theorem; no priority claim.',
 'evidence':str(review.relative_to(R))+'; KNOWN_DERIVED_ETALE8_EXACT_BINDINGS.json','original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_STACKS_DERIVED_ETALE/ROOT_SCOPE_REVIEW.md','printed_label':label})
 manifest.append([label,chapter,[cluster],[rid]]);bindings.append({'row_id':rid,'printed_label':label,'statement':statement,'original_text_sha256':x['source_text_sha256'],'statement_at':raw[rid]['statement_at'],'proof_at':raw[rid]['proof_at'],'scope':checks[tag]})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(ep,extra);dump(C/'UNIT_MANIFEST_KNOWN_DERIVED_ETALE8.json',manifest)
links=';'.join(x['proposed_label'] for x in specs)
events=[]
for when,actor,evidence in [(seal['sealed_at_utc'],'/root','../records/C2/KNOWN_STACKS_DERIVED_ETALE/ROOT_SCOPE_REVIEW.md'),(NOW,'/root/integrate_tome_a',str(review.relative_to(R)))]:
 events.append({'statement_id':specs[0]['proposed_label'],'date':when,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS exact known human scopes','scope':'Eight complete known statements, exact original variants and bounded primary text reads; omitted proofs and unreopened dependencies remain explicit.','evidence':evidence,'independence':'Source-aware Condition3 review, not a fresh proof.','linked_statement_ids':links})
write(C/'KNOWN_DERIVED_ETALE8_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_DERIVED_ETALE8_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'before':[397,245],'expected_after':[405,253],'new_inventory_rows':0,'new_occurrences':8,'new_units':8,'new_events':2,'bindings':bindings,'all_source_payload_hashes_verified':True,'new_findings':False,'pdf_gate':'pending exact pair'})
print(json.dumps({'at':NOW,'expected_after':[405,253],'review_sha256':sha(review)}))
