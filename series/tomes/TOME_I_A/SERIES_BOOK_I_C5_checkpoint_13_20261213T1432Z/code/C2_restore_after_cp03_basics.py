"""Reapply bounded, evidence-preserving A changes after the second workspace loss."""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil

ROOT=Path(__file__).resolve().parents[1]
REC=ROOT/'records/C2_INTEGRATION'
OUT=REC/'RECOVERY_AFTER_CP03';OUT.mkdir(exist_ok=True)
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def backup(p):
 q=OUT/('BASELINE_'+p.name)
 if not q.exists():shutil.copy2(p,q)
 return sha(p)

changes=[]
for relative in ['TOME.tex','TOME_BIBLIOGRAPHY.tex','code/C2_build.py','code/C2_integrate.py','chapters/08_pd_auxiliaries.tex']:
 p=ROOT/relative;before=backup(p)
 if p.name=='TOME.tex':
  text=p.read_text()
  if r'\input{chapters/10_integer_scalar_tensor.tex}' not in text:
   text=text.replace(r'\input{chapters/10_integer_relative_field.tex}',r'\input{chapters/10_integer_relative_field.tex}'+'\n'+r'\input{chapters/10_integer_scalar_tensor.tex}')
   text=text.replace(r'\setcounter{chapter}{12}',r'\setcounter{chapter}{13}')
  p.write_text(text)
 elif p.name=='TOME_BIBLIOGRAPHY.tex':
  text=p.read_text();added=[]
  for source in ['B_WORKER_ADDITIONAL_BIBITEMS.json','INTEGER_SCALAR_BIBITEMS.json']:
   data=json.loads((REC/source).read_text())
   for key,value in data.items():
    if r'\bibitem{'+key+'}' in text:continue
    entry=value if value.lstrip().startswith(r'\bibitem') else r'\bibitem{'+key+'} '+value
    text=text.replace(r'\end{thebibliography}',entry+'\n\n'+r'\end{thebibliography}')
    added.append(key)
  text=text.replace('« ',"``").replace(' »',"''")
  p.write_text(text)
  changes.append({'operation':'merge exact already-reviewed bibliography sidecars; replace two problematic guillemets','added_keys':added})
 elif p.name=='C2_build.py':
  text=p.read_text()
  needle="'undefined_references':len(re.findall('undefined references|undefined on input line',log))"
  if "'undefined_citations'" not in text:
   assert needle in text
   text=text.replace(needle,needle+",'undefined_citations':len(re.findall(r'Package natbib Warning: Citation',log)),'undefined_citation_authors':len(re.findall(r'Package natbib Warning: Author undefined',log))")
  p.write_text(text)
 elif p.name=='08_pd_auxiliaries.tex':
  text=p.read_text();old=r'\citet[Theorems~1.1--1.4, Section~1]{c2pdaux:AvilesZapata}'
  new=r"Avil\'es and Zapata~\citep[Theorems~1.1--1.4, Section~1]{c2pdaux:AvilesZapata}"
  assert old in text or new in text
  p.write_text(text.replace(old,new))
 elif p.name=='C2_integrate.py':
  text=p.read_text()
  old="  label=row['statement_id'];unit=unit_by_label.get(label)\n"
  new="""  label=row['statement_id'];unit=unit_by_label.get(label)
  _explicit_links=[x.strip() for x in row.get('linked_statement_ids','').split(';') if x.strip()]
  _labels=_explicit_links or [label]
  if _explicit_links:
   _wired=re.findall(r'\\\\input\\{(chapters/[^}]+)\\}',(ROOT/'TOME.tex').read_text())
   _printed_text='\\n'.join((ROOT/x).read_text() for x in _wired)
   assert all(r'\\label{'+x+'}' in _printed_text for x in _labels),_labels
  _ids=list(dict.fromkeys(_id for _l in _labels for _id in unit_by_label.get(_l,{}).get('row_ids',[])))
"""
  if '_explicit_links=' not in text:
   assert old in text;text=text.replace(old,new)
   text=text.replace("'row_id':';'.join(unit['row_ids']) if unit else '', 'event_utc':row['date'],'scope':label,", "'row_id':';'.join(_ids), 'event_utc':row['date'],'scope':row.get('scope') or label,'linked_statement_ids':';'.join(_labels),")
  p.write_text(text)
 changes.append({'path':relative,'before_sha256':before,'after_sha256':sha(p)})

# The immutable evidence survived CP03; these are real earlier C2 events,
# normalized now, not purported repeated independent executions.
assert sha(ROOT/'chapters/10_integer_scalar_tensor.tex')=='9314517ea09d47cbe56ba7343de58ff20b3ba8fe4970f48de3260c761c5a5f8b'
seal=json.loads((REC/'INTEGER_SCALAR_TENSOR_FINAL.seal.json').read_text())
review=json.loads((REC/'INTEGER_SCALAR_FIRST_DISTINCT_REVIEW.receipt.json').read_text())
assert sha(REC/'INTEGER_SCALAR_TENSOR_FINAL.md')==seal['sha256']
assert sha(REC/'INTEGER_SCALAR_FIRST_DISTINCT_REVIEW.md')==review['review_sha256']
ids=['E:VOL_III_D_SCHEMES_papers:theorem-relative-flat-overring','PAPER:6ba9f71f11ac:theorem-relative-flat-overring']
(REC/'UNIT_MANIFEST_INTEGER_SCALAR_FIRST.json').write_text(json.dumps([['c2scalar:flat-overring','10_integer_scalar_tensor.tex',['relative integer polynomials: theorem-relative-flat-overring'],ids]],indent=2)+'\n')
rows=[
 {'statement_id':'c2scalar:flat-overring','date':seal['sealed_utc'],'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','type':'statement-only reconstruction INITIAL to sealed FINAL','outcome':'PASS entire first flat-overring theorem only','evidence':'records/C2_INTEGRATION/INTEGER_SCALAR_TENSOR_FINAL.md and immutable seal; actual INITIAL–FINAL diff','independence':'Actual pre-target FINAL retained from CP03. The second general coefficient theorem remains PARTIAL in this immutable record.'},
 {'statement_id':'c2scalar:flat-overring','date':review['completed_utc'],'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_a','type':'distinct source-aware mathematical review','outcome':'PASS first theorem and explicitly conditional supplements','evidence':'records/C2_INTEGRATION/INTEGER_SCALAR_FIRST_DISTINCT_REVIEW.md and its actual receipt','independence':'Source-aware distinct review; no second statement-blind proof and no general beta-kernel credit.'},
 {'statement_id':'c2scalar:flat-overring','date':NOW,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/integrate_tome_a','type':'exact restored manuscript and evidence binding','outcome':'PASS two old approved occurrences rebound to intact derivative','evidence':'records/C2_INTEGRATION/RECOVERY_AFTER_CP03/BASICS_RECEIPT.json; UNIT_MANIFEST_INTEGER_SCALAR_FIRST.json','independence':'Current restoration/hash/scope check only; source mathematics was not newly independently reconstructed.'}
]
with (REC/'INTEGER_SCALAR_FIRST_CHECK_EVENTS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
receipt={'at':NOW,'operation':'bounded restoration after verified CP03','changes':changes,'scalar_occurrences':ids,'historical_proof_dates_preserved':True,'build':'pending','lost_final_visual_pass':'not claimed; requires new build and actual review'}
(OUT/'BASICS_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
