#!/usr/bin/env python3
"""Root admission of bounded actual-ink and explicitly HTML-only source findings."""
from pathlib import Path
from datetime import datetime,timezone
import csv,io,json,hashlib,re,os
B=Path(__file__).resolve().parents[1]
L=B/'records/C3_LURIE_LOCAL_SOURCE_FINDINGS/ASTRA_BOUNDED_AUDIT'
C=B/'records/C3_FINMON_B05_CATEGORICAL_POST'
E=C/'EDITORIAL_ADDENDUM'
A=B/'records/C3_FINMON_B05_ALGEBRAIC_POST_AUDIT'
R=B/'records/C3_REMAINING_PRIMARY_FINDINGS_ADMISSION'
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C3, TOME_VI_B'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def enc(fields,rows):
 s=io.StringIO(newline='');csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n').writerows(rows);return s.getvalue().encode()
def j(name,obj):(R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
assert not R.exists()
assert sha(L/'SOURCE_FINDINGS_CANDIDATE.tsv')=='65fe479c49b4c5b607a27db7afd68cf55590c4fb9089a4958a757cac1c411a3e'
assert sha(C/'tables/CEGARRA_HTML_OBSERVATIONS_CANDIDATE.tsv')=='1f13f01211da1cca70861cb8f9f27c8bae7fbfc4ba42b49f0df374243240b46f'
assert sha(E/'SOURCE_FINDINGS_CANDIDATE.tsv')=='2e104ac1b9dfe1fa0d633386ff38c4250d14c8d288ee7081e3a725caab51fe35'
assert sha(E/'SOURCE_FINDING_LOCATOR_UPDATE.tsv')=='87eabc4562f6f5c87057efd396ff40f8b28be2fa0d1bb9ec0708b56176f7762b'
verified=[]
for base,digest in [(L,'be61b423aa14a567093c224c31a3f4c0bb30952a72f796d4dfedcea6cad4183f'),(E,'8064c15bb9fb3a5fc21b123d57eaefb4aaedf10e2cd34b93bc19fe2337244c59')]:
 candidates=[p for p in base.iterdir() if p.is_file() and sha(p)==digest];assert len(candidates)==1
 for line in candidates[0].read_text().splitlines():
  h,n=line.split(None,1);p=base/n.strip().lstrip('*');assert sha(p)==h
  verified.append(dict(path=str(p.relative_to(B)),sha256=h))
sr=json.loads((A/'SCHWEDE_SOURCE_OBSERVATION.json').read_text())
assert sha(A/sr['image'])==sr['image_sha256'] and sha(Path(sr['full_source_stored_outside_project']))==sr['source_sha256']
fields,old=read(B/'SOURCE_FINDINGS.tsv');assert len(fields)==13 and len(old)==52
lf,lrows=read(L/'SOURCE_FINDINGS_CANDIDATE.tsv');cf,crows=read(C/'tables/CEGARRA_HTML_OBSERVATIONS_CANDIDATE.tsv');ef,erows=read(E/'SOURCE_FINDINGS_CANDIDATE.tsv')
assert lf==cf==ef==fields and len(lrows)==6 and len(crows)==4 and len(erows)==2
update=read(E/'SOURCE_FINDING_LOCATOR_UPDATE.tsv')[1][0]
crows=[update if r['finding_id']==update['finding_id'] else r for r in crows]
at=datetime.now(timezone.utc).isoformat();new=[];mapping=[]
workers={}
for source_rows,worker,date in [(lrows,'finmon_b05_algebraic_first','2026-12-12T14:04:40+00:00'),(crows,'cover_statement_independent','2026-12-12T14:00:56.576321+00:00'),(erows,'cover_statement_independent','2026-12-12T14:09:20.008055+00:00')]:
 for oldrow in source_rows:
  r=dict(oldrow);r['finding_id']=r['finding_id'].removesuffix('-CANDIDATE')
  r['kind_and_status']=r['kind_and_status'].replace('; candidate only','; centrally registered after root review').replace('; candidate for registration','; centrally registered').replace('bounded candidate','bounded registered finding')
  for k,v in list(r.items()):
   if k=='attribution':continue
   v=re.sub(r'\\texttt\{([0-9a-f]{64})\}',r'\\path{\1}',v)
   for token in ['external_sources/C3/b05_categorical_post/cegarra410_web_receipt.json','external_sources/C3/b05_categorical_post/cegarra465_web_receipt.json','GJ_II179_leaf94.png','cegarra330_web_receipt.json','cegarra465_web_receipt.json','EDITORIAL_READ_RECEIPT.json']:
    v=v.replace(token,'\\path{'+token+'}')
   v=re.sub(r'(?<!\{)https://www\.mdpi\.com/2227-7390/8/6/981',r'\\url{https://www.mdpi.com/2227-7390/8/6/981}',v)
   r[k]=v
  r['check_events']+=r' Root read the complete candidate fields and bounded repair analysis before central admission; actual events are keyed by this finding in \texttt{CHECK\_EVENTS.tsv}.'
  workers[r['finding_id']]=(worker,date)
  new.append(r);mapping.append(dict(before=oldrow,after=r))
for r in new:
 fid=r['finding_id']
 if fid=='C3-CEGARRA-HTML-CHAIN':r['evidence']+=r' The displayed differential lowers both indices by one, so its total diagonal convention is homological rather than cohomological.'
 if fid=='C3-CEGARRA-HTML-VARIANCE':r['evidence']+=r' Contravariance gives \(v^*:F(b)\to F(a_0)\) and \(v^{\prime *}:F(a_0)\to F(a)\). Applying these functors to the two endpoint arrows yields precisely the repaired augmentation; the terminal simplex convention uses \(F(\sigma n)\).'
 if fid=='C3-CEGARRA-HTML-FIBER':r['evidence']+=r' Both \(x\) and \(u^*y\) are objects of \(F(a)\), as are the arrows through the simplex endpoints; the subsequent contraction explicitly uses the same corrected fiber.'
 if fid=='C3-CEGARRA-HTML-SIGN':r['evidence']+=r' Deleting the appended final vertex leaves the original simplex and retains the prefactor \((-1)^{q+1}\); at \(q=0\) the asserted unsigned identity already fails.'
common=dict(source=r'Stefan Schwede, \emph{Symmetric spectra}; \url{https://www.math.uni-bonn.de/people/schwede/SymSpec-v3.pdf}.',source_version=r'Preliminary draft v3.0, 12 April 2012; retained PDF SHA256 \path{71d006e6bd4a4a07a7c5af9ceea471c59c0ca8bc70b2c367d01df0deccd1a0c9}.',exact_locator='Remark II.9.12, printed p.~306, PDF leaf 307; final paragraph after equation (9.13).',earlier_or_later_status='Only this retained draft was checked. No earlier report, later correction, author acknowledgment, priority or whole-source audit is claimed.',check_events=r'Actual source-exposed worker observation recorded at 2026-12-12T14:06:09.778313+00:00; root read the complete local analysis and actual page image before admission. Exact events are keyed in \texttt{CHECK\_EVENTS.tsv}.',scope='Bounded paragraph and actual retained PDF ink; no global source invalidation or human expert review.',attribution=ATTR+'; source-exposed local diagnosis and repair by /root/finmon_b05_categorical_first and /root; AI-only observations.')
r=dict(common,finding_id='C3-SCHWEDE-II912-PROZERO',kind_and_status='Verified false termwise-vanishing sentence; corrected pro-zero statement preserves the conclusion.',source_claim=r'For a finitely generated abelian group \(B\), the groups \(\operatorname{Hom}(\mathbb Z/p^n,B)\) are asserted to vanish for all sufficiently large \(n\).',evidence=r'Take \(B=\mathbb Z/p\). Then \(\operatorname{Hom}(\mathbb Z/p^n,B)\cong\mathbb Z/p\ne0\) for every \(n\ge1\). The exact sentence is visible in \path{records/C3_FINMON_B05_ALGEBRAIC_POST_AUDIT/Schwede_p306.png}.',repair=r'Under evaluation at \(1\), the transition homomorphism is multiplication by \(p\) on the torsion subgroup of \(B\). Finite generation bounds its \(p\)-primary exponent, so sufficiently long composites vanish: the inverse system is pro-zero. Its inverse limit and first derived limit therefore vanish.',remaining_valid_results=r'The required vanishing of \(\lim\) and \(\lim^1\), and the surrounding comparison of homotopy-theoretic and algebraic completion for finitely generated homotopy groups, survive. The completed-coefficient proof in this book uses the corrected pro-zero argument.')
new.append(r);workers[r['finding_id']]=('finmon_b05_categorical_first',sr['recorded_utc'])
r=dict(common,finding_id='C3-SCHWEDE-II912-EDITORIAL',kind_and_status='Verified bounded subject--verb agreement misprint in actual PDF ink.',source_claim=r'The plural subject referring to the short exact sequences (9.10) and (9.13) is followed by the singular verb \emph{reduces}.',evidence='Root observed the exact plural subject and singular verb in the last sentence of the same retained page image during the bounded paragraph check.',repair=r'Use \emph{reduce} for the plural subject.',remaining_valid_results='Purely grammatical change; no map, group, hypothesis or conclusion changes.')
r['check_events']=r'Root actual page-image and paragraph reading immediately before this admission; source-exposed targeted proof check recorded in \texttt{CHECK\_EVENTS.tsv}.'
r['attribution']=ATTR+'; /root source-exposed editorial observation; AI-only diagnosis.'
new.append(r)
assert len(new)==14 and not {x['finding_id'] for x in new}&{x['finding_id'] for x in old}
assert all(set(x)==set(fields) for x in new)
appendix=(B/'SOURCE_FINDINGS_APPENDIX.tex').read_text()+'\n\\section*{Further bounded categorical and stable-homotopy source findings}\n'
for r in new:
 appendix+='\\subsection*{'+r['finding_id']+'}\\label{'+r['finding_id']+'}\n'
 appendix+=''.join('\\SourceFindingField{'+k+'}{'+r[k]+'}\n' for k in fields)
for r in old+new:
 for k in fields:assert '\\SourceFindingField{'+k+'}{'+r[k]+'}' in appendix
eventfields,_=read(B/'CHECK_EVENTS.tsv');provfields,_=read(B/'PROVENANCE.tsv');events=[];prov=[]
for r in new:
 fid=r['finding_id'];html='CEGARRA' in fid
 observations=[('root',at)]
 if fid in workers:observations.insert(0,workers[fid])
 for worker,date in observations:
  events.append(dict(statement_id=fid,date=date,who=ATTR+'; /root'+('/'+worker if worker!='root' else ''),type='targeted proof check',outcome='PASS for the bounded local diagnosis and displayed repair. '+('Primary HTML only; PDF ink unavailable and source-versus-rendering origin unresolved.' if html else 'Exact primary paragraph and actual retained PDF page image inspected.')+' '+r['remaining_valid_results'],original_statement_id=fid))
 human='Jacob Lurie' if 'LURIE' in fid else 'Antonio M. Cegarra' if html else 'Paul G. Goerss; John F. Jardine' if 'GJ' in fid else 'Stefan Schwede'
 base=dict(statement=fid,read='Exact bounded source passage and local repair analysis read; '+('HTML only, no PDF image claim.' if html else 'Actual retained page image viewed by the recorded reviewers.'),checked_by=ATTR+'; '+', '.join('/root'+('/'+w if w!='root' else '') for w,_ in observations),checked_at=at)
 prov.append(dict(base,role='uses',names=human,sources=r['source'],locators=r['exact_locator'],new_and_whose='The exact printed or rendered source passage is the object of this bounded check.'))
 prov.append(dict(base,role='new',names='',sources='',locators='',new_and_whose=r['attribution']+' No prior-discovery or historical-priority claim.'))
targets={'SOURCE_FINDINGS.tsv':(B/'SOURCE_FINDINGS.tsv').read_bytes()+enc(fields,new),'SOURCE_FINDINGS_APPENDIX.tex':appendix.encode(),'CHECK_EVENTS.tsv':(B/'CHECK_EVENTS.tsv').read_bytes()+enc(eventfields,events),'PROVENANCE.tsv':(B/'PROVENANCE.tsv').read_bytes()+enc(provfields,prov)}
before={n:sha(B/n) for n in targets};inv=sha(B/'INVENTORY.tsv');st=sha(B/'STATEMENT_STATUS.tsv')
R.mkdir();j('ROOT_READ.json',dict(at_utc=at,attribution=ATTR,full_candidate_rows_and_analyses_read=True,actual_images_viewed=['HA2012_leaf0157.png','HA2012_leaf0158.png','HA2012_leaf0159.png','HA2012_leaf0160.png','DAGII2009_leaf0018.png','Schwede_p306.png','GJ_II179_leaf94.png'],primary_scope='Only the identified paragraphs/formulas. Root previously read exact Cegarra primary HTML passages and reread all candidate fields and typed corrections. Lurie associative-operad counterexample checked against the discrete cocartesian universal property; Comm specialization preserved. Schwede counterexample and pro-zero tower checked. No full-source or human review claim.',sealed_payloads_verified=verified))
j('CANDIDATE_TO_ADMITTED.json',mapping);j('ADMITTED_ROWS.json',new)
for n,data in targets.items():
 p=B/n;t=p.with_name(p.name+'.findings.tmp');assert not t.exists();t.write_bytes(data);os.replace(t,p)
assert read(B/'SOURCE_FINDINGS.tsv')[1][:52]==old and sha(B/'INVENTORY.tsv')==inv and sha(B/'STATEMENT_STATUS.tsv')==st
receipt=dict(at_utc=at,attribution=ATTR,source_rows=[],printed_labels=[],numbered_added=0,source_findings_added=[x['finding_id'] for x in new],findings_before=52,findings_after=66,all_appendix_fields_verified=66*13,before_hashes=before,after_hashes={n:sha(B/n) for n in targets},inventory_unchanged_sha256=inv,statement_status_unchanged_sha256=st,mathematical_inventory_movement=False,production='Fresh matching main pair pending; Production10 remains historical.')
j('ADMISSION.json',receipt)
note='\n## Bounded primary-source findings — '+at+'\n\nFourteen additional bounded findings are registered: six Lurie locations, four Cegarra mathematical HTML passages, the Goerss--Jardine repeated word, the two Cegarra grammar slips in one row, and two Schwede paragraph findings. All 66 rows have their complete thirteen fields literally reproduced in the appendix. HTML-only and actual-PDF evidence remain distinct. No mathematical inventory decision is inferred from this registration. Fresh matching production is pending.\n'
for p in [B/'PROGRESS_LEDGER.md',B.parent/'PROGRESS_LEDGER.md']:
 with p.open('a') as f:f.write(note)
for n in ['README.md','REPORT.md']:
 p=B/n;p.write_text(note+'\n'+p.read_text())
(R/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.name+'\n' for p in sorted(R.iterdir()) if p.is_file()))
print(json.dumps(receipt,indent=2))
