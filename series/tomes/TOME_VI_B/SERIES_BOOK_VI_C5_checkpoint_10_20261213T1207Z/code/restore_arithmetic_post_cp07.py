"""Restore the exact surviving root revisions after their source recheck.

This restores already made decisions; it claims no new review movement.
"""
from pathlib import Path
import csv,datetime,hashlib,json,re,shutil,subprocess,sys
B=Path(__file__).resolve().parents[1]
W=Path('/workspace/scratch/09f3b1492ff9/work/supplementary/arithmetic_sources')
S=Path('/tmp/SERIES_BOOK_VI/source_b')
REC=B/'records/arithmetic_recovery'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rr):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rr[0]),delimiter='\t');w.writeheader();w.writerows(rr)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
spec=[('A345','arithmetic_reduction_v2.tex','arithmetic_reduction.tex','thm:arithmetic-reversible-decomposition','5.44','777b136c3c147816fd6ca2ba891efd52df447abd17cf7f3d62586bd1d7d95dae'),('A346','universal_primary_normal_form_v2.tex','universal_primary_normal_form.tex','thm:single-accessible-primary-normal-form','5.45','264106274c7f3bb321bfd93363900ebeccf290b66e30bb257b19dd176e6303c3')]
receipt=REC/'RESTORATION_RECEIPT.json'
if receipt.exists():
 for _,source,target,_,_,h in spec:
  assert sha(W/source)==h and sha(B/'chapters'/target)==h
 print('Already restored; exact source and target hashes unchanged.');sys.exit(0)
REC.mkdir(parents=True,exist_ok=True)
inv=read(B/'INVENTORY.tsv');prov=read(B/'PROVENANCE.tsv');tiers=read(B/'SOURCE_TIERS.tsv');events=read(B/'CHECK_EVENTS.tsv')
assert list(prov[0])==['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at']
originals={r['eid']:r for r in read(S/'index/ENTRIES_TOME.tsv')}
before={r['source_id']:r['status'] for r in inv if r['source']=='index'}
reasons={
 'A345':r'The complete arithmetic decomposition is proved with the supremum in the ordered class of reversible fundamental localizers. The unqualified original join has no verified ambient convention. The total localizer refutes the unrestricted fundamental join, since all its arithmetic components preserve \(\pi_0\). The membership tests, stable-part equalities, rational dichotomy and primary fixedness reduction are all retained.',
 'A346':r'The full original existence equivalence, the exact bottom-homology threshold, the single accessible reversible generator, the actual separating functor and each finite-loop witness are proved. The witness may depend on the finite loop number; no infinite-loop witness, countable model, uniform rank or nonconditional example is asserted. The existence question remains undecided.'}
for eid,source,target,label,number,h in spec:
 p=W/source;assert sha(p)==h
 text=p.read_text();m=re.search(r'\\begin\{theorem\}\[([^\]]+)\]\s*\\label\{'+re.escape(label)+r'\}(.*?)\\end\{theorem\}',text,re.S)
 assert m
 title,statement=m.groups()
 original=originals['E:DER_LOCALIZERS:'+eid]
 row=next(r for r in inv if r['source_id']==original['eid'])
 assert row['status']=='' and not any(r['printed_label']==label for r in inv)
 row.update(statement=original['text'],place='Chapter 5, Theorem '+number,printed_label='not printed',status=('proved with the reversible-join interpretation; unrestricted fundamental-join interpretation refuted' if eid=='A345' else 'proved'),checks='Exact root v2 preserved and reread; full original statement rechecked against restored index; '+NOW,credited_to='Human inputs at the locators in PROVENANCE.tsv; inherited AI authors and checks retained in INHERITED_CHECK_EVENTS.tsv; current checks by '+WHO,reason=reasons[eid],processing_state='prior mathematical decision restored; rebuilt production admission pending',printed_components=label)
 z={k:'' for k in inv[0]};z.update(row_id='B-PRINTED-CH5-'+number.split('.')[1],source='printed statement',source_id=label,kind='theorem',statement=statement.strip(),place='Chapter 5',printed_label=label,status='proved',checks='ROOT_ARITHMETIC_REVIEW.md; ROOT_NORMAL_FORM_REVIEW.md; post-outage exact-source recheck '+NOW,credited_to='Human sources and inherited AI source credits retained separately in provenance and check records',reason=reasons[eid],processing_state='mathematical recovery checked; production rebuild pending',source_title=title,printed_components=label);inv.append(z)
 shutil.copy2(p,B/'chapters'/target)
 names='Ganea;Chataur;Scherer;May;Ponto;Hatcher;Bousfield' if eid=='A345' else 'May;Bousfield;Farjoun;Castellana;Crespo;Scherer;Hemmi;Hatcher'
 sources='CountableMayPonto2012;ChataurScherer2006;HatcherSerreSS;Bousfield1996ULP' if eid=='A345' else 'May1972GILS;Bousfield1996ULP;Bousfield1997;DrorFarjounLFCSPreprint;CCS2007Deconstructing;Hemmi1991QuasiC'
 locators='May–Ponto Theorems 6.1.1–6.1.2 pp.111–116 and Corollary 6.7.3 pp.129–130; Chataur–Scherer Proposition 2.3 p.176 and Lemmas 3.1–3.2, Corollary 3.3, Proposition 3.4 pp.178–179; Hatcher spectral-sequence notes Theorem 1.7 pp.14–17' if eid=='A345' else 'Bousfield 1996 cone construction p.34, Key Lemma 1.6 and Theorem 1.7 p.35, Corollary 3.2(ii) pp.38–39; Bousfield 1997 Proposition 8.2 p.1339 and Lemma 8.13 p.1341; Farjoun Theorem B and proof Sections 2.1–2.3,2.5 pp.6–8; May Sections 6–7; CCS Theorem 5.5, Lemma 7.1, Theorem 7.2; Hemmi Theorems 1.1–2.2 and Sections 4–5'
 prov.append(dict(statement='Theorem '+number+' ('+title+') ['+label+']',role='uses',names=names,sources=sources,locators=locators,new_and_whose='Inherited AI claim at '+original['eid']+'; full earlier credits preserved in INHERITED_CHECK_EVENTS.tsv. Compound proof and corrected scope by GPT-6 Astra (OpenAI), ChatGPT Pro mode; root and supplementary_nul_continuation; human-source checks by derivator_primary_sources. No priority claim. '+reasons[eid],read='The exact preserved root review records the complete proof reading and the actual primary passages and limits. The recovered v2 and full indexed statement were rechecked after outage. No fresh full reading of every external dependency is claimed.',checked_by=WHO+'; exact recovery and targeted complete proof comparison; distinct earlier checks retained',checked_at=NOW))
 tiers.append(dict(zip(tiers[0],[label,'d','complete compound theorem at the displayed scope','a: directly read human inputs at the individually recorded loci','Compound deduction with source search and complete-scope comparison; no exact whole human theorem located and no priority claim','records/arithmetic_recovery/ROOT_ARITHMETIC_REVIEW.md; records/arithmetic_recovery/ROOT_NORMAL_FORM_REVIEW.md'])))
 events.append(dict(statement_id=label,date=NOW,who=WHO,type='recovery and targeted proof/source recheck',outcome='PASS for restoration of the already checked complete theorem. '+reasons[eid],original_statement_id=original['eid']))
 events.append(dict(statement_id=original['eid'],date=NOW,who=WHO,type='original-scope recovery check',outcome=row['status']+'. '+reasons[eid],original_statement_id=original['eid']))
 (REC/(eid+'_ORIGINAL_FROM_RESTORED_INDEX.json')).write_text(json.dumps(original,ensure_ascii=False,indent=2)+'\n')
for p in W.iterdir():
 if p.is_file() and p.suffix in ['.md','.json','.tsv','.tex','.bib']:shutil.copy2(p,REC/p.name)
for path,rr in [(B/'INVENTORY.tsv',inv),(B/'PROVENANCE.tsv',prov),(B/'SOURCE_TIERS.tsv',tiers),(B/'CHECK_EVENTS.tsv',events)]:write(path,rr)
after={r['source_id']:r['status'] for r in inv if r['source']=='index'}
assert {k for k in before if before[k]!=after[k]}=={'E:DER_LOCALIZERS:A345','E:DER_LOCALIZERS:A346'}
p=B/'TOME.tex';s=p.read_text();anchor=r'\input{chapters/finite_generation}';assert s.count(anchor)==1
s=s.replace(anchor,anchor+'\n'+r'\input{chapters/arithmetic_reduction}'+'\n'+r'\input{chapters/universal_primary_normal_form}',1);p.write_text(s)
p=B/'TOME_references.bib';s=p.read_text();new=(W/'references.bib').read_text()
assert '@article{ChataurScherer2006,' not in s
p.write_text(s+'\n'+new)
p=B/'code/build_statement_status.py';s=p.read_text();j=s.index('\n"""',s.index('DECISIONS = r"""')+20)
adds=''.join('\n'+label+'|o|'+reasons[eid] for eid,_,_,label,_,_ in spec)
p.write_text(s[:j]+adds+s[j:])
subprocess.run([sys.executable,str(p)],check=True)
subprocess.run([sys.executable,str(B/'code/sync_literature_metadata.py')],check=True)
note='''# Exact root revisions survived

The recovery summary initially treated the two root revisions as lost. The subsequent filesystem search found both exact files under the surviving work/arithmetic_sources directory, with the historical SHA256 values. They had also been copied into checkpoint08 by its full surviving-work pass. This corrects the loss assessment; the central post-checkpoint07 integration and newer PDFs were still lost. The approximate reconstructed author revisions are superseded by the exact root bytes and are not integrated.

Both complete indexed source statements have now been rechecked against the verified restored original B archive. The source-level ambiguity of the join in A345 is retained, and A346 is an equivalence of existence assertions, not an example. The already established decisions are restored without being counted again as mathematical movement. Production rebuilding and admission remain separate.
'''
(REC/'ROOT_RECOVERY_RECHECK.md').write_text(note)
result={'at_utc':NOW,'exact_root_v2_restored':[{ 'source_id':'E:DER_LOCALIZERS:'+eid,'label':label,'sha256':h,'number':number} for eid,_,_,label,number,h in spec],'prior_original_decisions_restored':2,'new_mathematical_movement':False,'numbered_statements_now':len(tiers),'original_current_statuses_now':sum(bool(v) for v in after.values()),'production_admission':'pending rebuilt editions and visual review'}
receipt.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,indent=2))
