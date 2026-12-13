"""Place the exact known torsion-injectivity occurrence after bounded primary review."""
from pathlib import Path
import csv,datetime,difflib,hashlib,json,re
R=Path(__file__).resolve().parents[1]; C=R/'records/C2_INTEGRATION'; P=R.parent/'records/C2/KNOWN_SGA2_LOCAL_COHOMOLOGY_01'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat();SIGN='GPT-6 Astra (OpenAI), ChatGPT Pro mode';WHO=SIGN+'; TOME_I_A; /root/integrate_tome_a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def read(p):
 with p.open(newline='') as f:d=csv.DictReader(f,delimiter='\t');return d.fieldnames,list(d)
def write(p,fields,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
state=json.loads((C/'CURRENT_STATE.json').read_text());assert(state['printed_occurrences'],state['printed_units'])==(433,272)
assert not(C/'UNIT_MANIFEST_KNOWN_SGA2_010.json').exists()
seal=json.loads((P/'PACKET_SEAL.json').read_text())
for n,v in seal['files'].items():assert (P/n).stat().st_size==v['bytes'] and sha(P/n)==v['sha256']
assert sha(P/'ROOT_DISTINCT_REVIEW.md')=='26202810438f4598a4b13f42afc74b465d41fc62666a9ad44f3ded333af8035e'
rid='E:DOSSIER_EGA_SGA:C-SA23-analysis_curves-010'; label='known-sga2-torsion-injectivity';cluster='C2 known SGA2 IV2.1–2.2'
binding=next(x for x in json.loads((P/'EXACT_INPUT_BINDINGS.json').read_text())['records'] if x['eid']==rid)
csv.field_size_limit(10000000)
with Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/ENTRIES_TOME.tsv').open() as f:raw=next(x for x in csv.DictReader(f,delimiter='\t') if x['eid']==rid)
assert hashlib.sha256(raw['text'].encode()).hexdigest()==binding['full_original_text_field_sha256']
assert raw['statement_at']==binding['statement_at_metadata_only']
assert hashlib.sha256(binding['full_stored_statement'].encode()).hexdigest()==binding['full_stored_statement_sha256']
_,iv=read(R/'INVENTORY.tsv');im={x['row_id']:x for x in iv};assert not im[rid]['status'] and im[rid]['printed_label']=='not printed'
holds=seal['held_original_rows'];beforeheld={i:im[i] for i in holds}
rawroot=Path('/tmp/series_book_i_c2/fresh_substack_04tu/source_aware_sga2/sources_raw');manifest=json.loads((P/'RAW_SOURCE_MANIFEST.json').read_text())
actual=[]
for n in ['SGA2_math0511279v1.pdf']+[f'SGA2_pdf_page_{k:03}.txt' for k in range(41,46)]+['SGA2_pdf_page_044.png','SGA2_pdf_page_045.png','french_transcription/21_scan012.tex','french_transcription/21_scan014.tex']:
 p=rawroot/n;v=manifest['files']['sources_raw/'+n];assert p.stat().st_size==v['bytes'] and sha(p)==v['sha256'];actual.append({'path':str(p),'sha256':sha(p),'access':'integrity only, not whole PDF read' if n.endswith('.pdf') else 'actually read/displayed'})
review=C/'KNOWN_SGA2_010_A_DISTINCT_REVIEW.md'
review.write_text('\n'.join(['# Distinct review of the SGA2 torsion-injectivity occurrence','','Author: '+WHO+'.','Actual completion: '+NOW+'.','','PASS for the complete exact original -010 occurrence only, under Condition3. I read the complete1143-byte fragment, complete proposal and5065-byte root review, the author review introduction and exact -010 section and concluding limitations, and the entire source-access account. Fourteen sealed authored payloads and the exact original3358-byte stored field hash were verified. No historical proof_at target was opened.','',
'I read the extracted text of all five physical PDF pages41–45 (reedition33–37), including the ambient commutative Noetherian convention, finite versus arbitrary module categories, torsion representability and the entire IV2.1–2.2 argument. I separately displayed and inspected the primary page images44–45: the original marginal pagination47–48 and the complete extension argument and corollary are visible. This is the2005 recomposed arXivv1 edition, not a separately opened1968 scan. The full source PDF hash is an integrity check, not a whole-volume reading claim.','',
'The criterion tests exactness of contravariant Hom on finite modules killed by some I-power, while H is an arbitrary elementwise I-torsion module. The Artin–Rees/Krull induced-topology step turns a map from finite N⊂M into one on N/(N∩I^kM), so the torsion-category extension implies injectivity in all A-modules. The converse and the identification Hom(M,Gamma_I(K))=Hom(M,K) on the finite torsion category give the full stated equivalence and consequence. No common exponent, finite-generation condition on H/K, or noncommutative generality is introduced. I=0 and I=A also agree with the exact statement. These are checks of the known published proof, not an independent reconstruction.','',
'The complete supplied French scans012 and014 were also read. Scan014 literally writes N intersection I^mN in the Krull sentence while its following display and the published proof use N intersection I^mM. I preserve this as a supplied-transcription discrepancy only: the manuscript image was not seen, so no manuscript error is asserted. Adjacent012 associated-prime and014 globalization material was visible but is not admitted here.','',
'The six other original IDs retain their unchanged inventory rows and individual publication-scope holds. I have not searched exhaustively for their sources or judged them false. The known criterion and corollary stay in one exact unit; no narrower replacement row, novelty or additional independent check is invented. Only a complete English statement and precise primary citation are printed. The new PDF pair still needs its own build and visual checks.','']))
review.chmod(0o444);dump(review.with_suffix('.receipt.json'),{'at':NOW,'who':WHO,'status':'PASS exact original -010 scope','review_sha256':sha(review),'actual_primary_reads':actual,'held_rows_unchanged_before':beforeheld,'independent_reproof':False})
fragment=(P/'SGA2_010_CONDITION3_FRAGMENT.tex').read_text();fragment=fragment[fragment.index('\\begin{proposition}') :]
# Keep bibliographic prose outside the mathematical environment; statement content is unchanged.
attribution='These are Grothendieck\'s torsion-injectivity criterion and its corollary\nin SGA~2, Expos\\\'e~IV, Proposition~2.1 and Corollary~2.2\n\\cite[pp.~36--37 of the 2005 reedition; original pp.~47--48]{c2sga2:SGA2}.\n'
assert attribution in fragment
fragment=fragment.replace(attribution,'').replace('\\end{proposition}','\\end{proposition}\n'+attribution)
chapter='07_known_local_algebra.tex';p=R/'chapters'/chapter;old=p.read_text();new=old+'\n\\subsection{Injective torsion modules}\n\n'+fragment;p.write_text(new)
(C/'KNOWN_SGA2_010_chapter.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=chapter+' before',tofile=chapter+' after')))
bp=R/'TOME_BIBLIOGRAPHY.tex';oldbib=bp.read_text();assert 'c2sga2:SGA2' not in oldbib
wrapper=(P/'SGA2_010_PRINTABLE.tex').read_text();bib=wrapper.split('\\begin{thebibliography}{1}\n',1)[1].split('\\end{thebibliography}',1)[0]
newbib=oldbib.replace('\\end{thebibliography}',bib+'\n\\end{thebibliography}');bp.write_text(newbib)
(C/'KNOWN_SGA2_010_bibliography.diff').write_text(''.join(difflib.unified_diff(oldbib.splitlines(True),newbib.splitlines(True),fromfile='TOME_BIBLIOGRAPHY before',tofile='TOME_BIBLIOGRAPHY after')))
statement=re.search(r'\\label\{known-sga2-torsion-injectivity\}(.*?)\\end\{proposition\}',fragment,re.S)[1].strip()
af,ad=read(C/'C2_ADJUDICATIONS.tsv');hf,human=read(C/'C2_HUMAN_ENTRY_CENSUS.tsv');assert rid not in {x['row_id'] for x in ad}
key='C2KnownSGA2IV21_22';loc='SGA2, Expose IV, Proposition2.1 and Corollary2.2;2005 reedition pp36–37, original marginal pp47–48; https://arxiv.org/abs/math/0511279v1'
component={'tier':'a','full_source':'Alexander Grothendieck, SGA2 (1968); recomposed and annotated edition by Yves Laszlo (2005).','locator':loc,'actual_reader':SIGN+'; TOME_I_A; /root, /root/fresh_substack_04tu and /root/integrate_tome_a','actual_scope_read':'Complete criterion/corollary and local proofs; exact ambient conventions; distinct primary images44–45 and text41–45.','access_boundary':'Read limits and supplied-transcription discrepancy in KNOWN_SGA2_010_A_DISTINCT_REVIEW.md; no separate1968 scan or archival image read.'}
ep=C/'C2_EXTRA_HUMAN_SOURCE_KEYS.json';extra=json.loads(ep.read_text());assert key not in extra['sources'];extra['sources'][key]=component;dump(ep,extra)
ad.append({k:'' for k in af}|{'row_id':rid,'cluster':cluster,'mathematical_status':'known, cited','checked_scope':statement,'relation_to_input':'Both original assertions, exact Noetherian torsion scope; known primary proof cited.','proof_record':'chapters/'+chapter,'comparison_record':str(review.relative_to(R)),'credited_to':'Alexander Grothendieck; SGA2 IV2.1–2.2. Known human result.','human_source_placement':'Tier(a): '+loc,'remaining_admission_work':'Exact known scope admitted; new exact PDF gates remain separate.','who':WHO,'human_expert_review':'none recorded','formal_certificate':'none','printed_label':label,'recorded_at':NOW,'event_id':'C2:KNOWN_SGA2_010:'+rid,'proof_sha256':sha(p),'comparison_sha256':sha(review)})
human.append({k:'' for k in hf}|{'row_id':rid,'whole_entry_tier':'a','placement_status':'Complete known human criterion and corollary, one original occurrence.','checked_scope':statement,'human_source_keys':key,'human_exact_locations':json.dumps({key:loc},ensure_ascii=False),'human_component_tiers':json.dumps({key:component},ensure_ascii=False),'whole_statement_search':'Exact inspected published counterpart; no priority claim.','evidence':str(review.relative_to(R)),'original_reader':component['actual_reader'],'root_approval_record':'../records/C2/KNOWN_SGA2_LOCAL_COHOMOLOGY_01/ROOT_DISTINCT_REVIEW.md','printed_label':label})
write(C/'C2_ADJUDICATIONS.tsv',af,ad);write(C/'C2_HUMAN_ENTRY_CENSUS.tsv',hf,human);dump(C/'UNIT_MANIFEST_KNOWN_SGA2_010.json',[[label,chapter,[cluster],[rid]]])
events=[]
for when,actor,evidence in [('2026-12-11T11:09:18.098561+00:00','/root/fresh_substack_04tu','../records/C2/KNOWN_SGA2_LOCAL_COHOMOLOGY_01/SOURCE_AWARE_REVIEW.md'),('2026-12-11T11:13:43.479390+00:00','/root','../records/C2/KNOWN_SGA2_LOCAL_COHOMOLOGY_01/ROOT_DISTINCT_REVIEW.md'),(NOW,'/root/integrate_tome_a',str(review.relative_to(R)))]:
 events.append({'statement_id':label,'date':when,'who':SIGN+'; TOME_I_A; '+actor,'type':'used and rechecked in this run','outcome':'PASS exact known human scope -010 only','scope':'Torsion injectivity criterion and Gamma_I of injectives; bounded published/source comparison; six other whole rows remain held.','evidence':evidence,'independence':'Source-aware Condition3; no independent reconstruction.','linked_statement_ids':label})
write(C/'KNOWN_SGA2_010_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome','scope','evidence','independence','linked_statement_ids'],events)
dump(C/'KNOWN_SGA2_010_EXACT_BINDINGS.json',{'at':NOW,'who':WHO,'row_id':rid,'printed_label':label,'original':binding,'before':[433,272],'expected_after':[434,273],'new_original_rows':0,'known_proof_reprinted':False,'held_rows_unchanged_before':beforeheld,'review_sha256':sha(review),'actual_primary_hash_checks':actual})
print(json.dumps({'at':NOW,'expected_after':[434,273],'review_sha256':sha(review)}))
