"""Link explicitly integrated mathematical units to preserved historical records."""
from pathlib import Path
import csv, json, re, hashlib, datetime
ROOT=Path(__file__).resolve().parents[1]
REC=ROOT/'records/C2_INTEGRATION'; REC.mkdir(exist_ok=True)
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; integrate_tome_a'
UNITS=[
 ('thm:meromorphic-realization','04_meromorphic.tex',['meromorphic realization']),
 ('thm:meromorphic-support','04_meromorphic.tex',['closed support criterion']),
 ('cor:meromorphic-cartier','04_meromorphic.tex',['Cartier germs']),
 ('lem:network-continuity','02_networks.tex',['network: lemma-network-automatic-continuity']),
 ('lem:network-affine','02_networks.tex',['network: lemma-network-affine-target']),
 ('prop:network-faithfulness','02_networks.tex',['network: proposition-network-faithfulness']),
 ('thm:network-reconstruction','02_networks.tex',['network reconstruction','network: theorem-network-reconstruction']),
 ('thm:network-source','02_networks.tex',['network source criterion','network: theorem-network-source']),
 ('thm:network-failure','02_networks.tex',['network: theorem-network-failure']),
 ('thm:network-uniqueness-failure','02_networks.tex',['network: theorem-network-uniqueness-failure']),
 ('ex:network-skyscrapers','02_networks.tex',['network: example-network-skyscrapers']),
]
import csv as _csv
with (ROOT/'records/ADJUDICATIONS.tsv').open() as _f:
 _natural=sorted({r['cluster'] for r in _csv.DictReader(_f,delimiter='\t') if r['cluster'].startswith('natural bundles: ')})
for _cluster in _natural:
 UNITS.append((_cluster.split(': ',1)[1],'06_natural_bundles.tex',[_cluster]))

for _manifest in sorted(REC.glob('UNIT_MANIFEST_*.json')):
 UNITS.extend(json.loads(_manifest.read_text()))

def read_tsv(path):
 with path.open(newline='') as stream:
  reader=csv.DictReader(stream,delimiter='\t'); return reader.fieldnames,list(reader)
def write_tsv(path,fields,rows):
 with path.open('w',newline='') as stream:
  writer=csv.DictWriter(stream,fieldnames=fields,delimiter='\t',lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
_,adjudications=read_tsv(ROOT/'records/ADJUDICATIONS.tsv')
_current_adjudications=[]
if (REC/'C2_ADJUDICATIONS.tsv').exists():
 _,_current_adjudications=read_tsv(REC/'C2_ADJUDICATIONS.tsv')
 assert not ({r['row_id'] for r in adjudications}&{r['row_id'] for r in _current_adjudications})
 adjudications+=_current_adjudications
_current_adjudication_map={r['row_id']:r for r in _current_adjudications}
fields,inventory=read_tsv(ROOT/'INVENTORY.tsv')
_,human=read_tsv(ROOT/'records/HUMAN_ENTRY_CENSUS.tsv');human={r['row_id']:r for r in human}
if (REC/'C2_HUMAN_ENTRY_CENSUS.tsv').exists():
 _,_current_human=read_tsv(REC/'C2_HUMAN_ENTRY_CENSUS.tsv')
 human.update({r['row_id']:r for r in _current_human})
_,_access=read_tsv(ROOT/'records/HENSELIAN_HUMAN_COMPONENT_ACCESS.tsv')
_hensel_access={r['component_id']:r for r in _access}
bycluster={}
for row in adjudications:bycluster.setdefault(row['cluster'],[]).append(row)
pattern=re.compile(r'\\begin\{(theorem|lemma|proposition|corollary|example|remark|definition)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}(.*?)\\end\{\1\}',re.S)
units=[]; printed={}
for _spec in UNITS:
 label,chapter,clusters=_spec[:3]
 chapter=chapter.removeprefix('chapters/')
 selected_ids=set(_spec[3]) if len(_spec)>3 else None
 text=(ROOT/'chapters'/chapter).read_text()
 statements={m[2]:(m[0],m[1],m[3].strip()) for m in pattern.findall(text)}
 assert label in statements,label
 environment,title,statement=statements[label]
 rows=[row for cluster in clusters for row in bycluster[cluster] if selected_ids is None or row['row_id'] in selected_ids]
 if selected_ids is not None:assert {row['row_id'] for row in rows}==selected_ids,(label,selected_ids)
 assert rows,label
 unit={'label':label,'chapter':'chapters/'+chapter,'environment':environment,'title':title,'statement':statement,'row_ids':[r['row_id'] for r in rows],'clusters':clusters,'proof_records':sorted({r['proof_record'] for r in rows}),'comparison_records':sorted({r['comparison_record'] for r in rows}),'chapter_sha256':sha(ROOT/'chapters'/chapter)}
 units.append(unit)
 for row in rows:
  assert row['row_id'] not in printed,row['row_id']
  printed[row['row_id']]=unit
# Exact same-occurrence aliases attach to an existing unit.  They cannot create
# another printed theorem or bypass a separately recorded current adjudication.
_alias_path=REC/'C2_OCCURRENCE_ALIASES.json'
if _alias_path.exists():
 for _alias in json.loads(_alias_path.read_text())['aliases']:
  _rid=_alias['row_id'];_partner=_alias['partner_row_id']
  assert _rid not in printed and _partner in printed,(_rid,_partner)
  assert _rid in _current_adjudication_map,_rid
  _unit=printed[_partner];_decision=_current_adjudication_map[_rid]
  assert _unit['label']==_alias['printed_label'],_rid
  assert _unit['chapter']==_alias['chapter'],_rid
  _unit['row_ids'].append(_rid)
  for _key,_value in [('clusters',_decision['cluster']),('proof_records',_decision['proof_record']),('comparison_records',_decision['comparison_record'])]:
   if _value not in _unit[_key]:_unit[_key].append(_value)
  printed[_rid]=_unit
for row in inventory:
 if row['row_id'] not in printed:continue
 unit=printed[row['row_id']]
 row['statement']=unit['statement']; row['place']=unit['chapter']; row['printed_label']=unit['label']
 if row['row_id'] in _current_adjudication_map:
  _decision=_current_adjudication_map[row['row_id']]
  row['status']={'known-and-cited':'known, cited','false as stated, with the counterexamples and the corrected statement':'false as stated, with the counterexample and the corrected statement'}.get(_decision['mathematical_status'],_decision['mathematical_status']);row['credited_to']=_decision['credited_to']
 marker=' Printed in SERIES_BOOK_I_C2 as '+unit['label']
 row['checks']=row['checks'].split(marker)[0]+marker+'; all inherited event identities and actual dates are retained in records/C2_INTEGRATION/CHECK_EVENTS_ALL_REGISTERED_RAW.tsv; CHECK_EVENTS.tsv is the audited mathematical view with printed labels.'
 _ledger='records/C2_INTEGRATION/C2_ADJUDICATIONS.tsv' if row['row_id'] in _current_adjudication_map else 'records/ADJUDICATIONS.tsv'
 _documentation=('The exact statement and precise human citation are in ' if row['status'].startswith('known') else 'Complete proof and exact human locators are in ')
 row['reason']='Occurrence '+row['row_id']+' is represented by '+unit['label']+'. Its accepted scope is covered by the printed statement; the exact adjudication and variant relation remain in '+_ledger+'. '+_documentation+unit['chapter']+'.'
from C2_source_exclusions import apply_source_exclusions
apply_source_exclusions(ROOT,inventory,printed,adjudications)
write_tsv(ROOT/'INVENTORY.tsv',fields,inventory)
historical=[]
for path in sorted((ROOT/'records').glob('CURRENT_RUN_CHECK_EVENTS*.tsv')):
 _,rows=read_tsv(path)
 for row in rows:
  unit=printed.get(row['inventory_row_id'])
  historical.append({'statement_id':unit['label'] if unit else 'not printed','date':row['date'],'who':row['who'],'type':row['type'],'outcome':row['outcome'],'event_id':row['event_id'],'row_id':row['inventory_row_id'],'event_utc':row['event_utc'],'scope':row['scope_quote'],'evidence':row['source_record_locator'],'source_ledger':str(path.relative_to(ROOT)),'independence':row['source_exposure_boundary'],'registration_note':'Inherited execution; C2 relinks the printed statement without claiming a repeated check.'})
assert len({r['event_id'] for r in historical})==len(historical)
current=[]
unlinked=[]
_nerve_crosswalk=json.loads((REC/'NERVE_EVENT_LABEL_CROSSWALK.json').read_text())['events'] if (REC/'NERVE_EVENT_LABEL_CROSSWALK.json').exists() else {}
unit_by_label={u['label']:u for u in units}
for path in sorted(REC.glob('*_CHECK_EVENTS.tsv')):
 _,rows=read_tsv(path)
 for i,row in enumerate(rows):
  if 'statement_id' not in row and row.get('event_id') in _nerve_crosswalk:
   _labels=_nerve_crosswalk[row['event_id']]
   assert all(re.search(r'\\label\{'+re.escape(_l)+r'\}',(ROOT/'chapters/10_nerve_defects.tex').read_text()) for _l in _labels)
   _ids=list(dict.fromkeys(_id for _l in _labels for _id in unit_by_label.get(_l,{}).get('row_ids',[])))
   current.append({'statement_id':_labels[0],'date':row['time_utc'],'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2; /root/archive_audit','type':row['event_type'],'outcome':row['result'],'event_id':row['event_id'],'row_id':';'.join(_ids),'event_utc':row['time_utc'],'scope':row['scope'],'evidence':str(path.relative_to(ROOT))+': original event '+row['event_id']+'; evidence paths are relative to records/C2_INTEGRATION: '+row['evidence'],'source_ledger':str(path.relative_to(ROOT)),'independence':row['independence_limit'],'registration_note':'Actual event preserved once; printed-label crosswalk does not repeat execution or expand its exact independent scope.','linked_statement_ids':';'.join(_labels)})
   continue
  if 'statement_id' not in row:
   unlinked.append({'ledger':str(path.relative_to(ROOT)),'row':i+1,'event':row,'reason':'Preserved actual family event; exact printed-label crosswalk still to be normalized.'})
   continue
  label=row['statement_id'];unit=unit_by_label.get(label)
  _explicit_links=[x.strip() for x in row.get('linked_statement_ids','').split(';') if x.strip()]
  _labels=_explicit_links or [label]
  if _explicit_links:
   _wired=re.findall(r'\\input\{(chapters/[^}]+)\}',(ROOT/'TOME.tex').read_text())
   _printed_text='\n'.join((ROOT/x).read_text() for x in _wired)
   assert all(r'\label{'+x+'}' in _printed_text for x in _labels),_labels
  _ids=list(dict.fromkeys(_id for _l in _labels for _id in unit_by_label.get(_l,{}).get('row_ids',[])))
  current.append({'statement_id':label if unit else 'not printed','date':row['date'],'who':row['who'],'type':row['type'],'outcome':row['outcome'],'event_id':path.stem+':'+str(i+1),'row_id':';'.join(_ids), 'event_utc':row['date'],'scope':row.get('scope') or label,'linked_statement_ids':';'.join(_labels),'evidence':row.get('evidence') or (str(path.relative_to(ROOT))+': row '+str(i+1)+'; '+row.get('scope','')+('; records/C2_INTEGRATION/B_WORKER_EXACT_BINDINGS.json' if path.stem.startswith('B_WORKER') else '')),'source_ledger':str(path.relative_to(ROOT)),'independence':row.get('independence','See exact exposure boundary in the named evidence; same-model independent checking is not human review.'),'registration_note':'Actual C2 event, linked after reviewing its sealed evidence.'})
for _event in current:
 if 'TOME_I_A' not in _event['who']:_event['who']+='; TOME_I_A (registration scope; original identity retained in source ledger)'
for _event in historical+current:_event.setdefault('linked_statement_ids',_event['statement_id'])
assert len({x['event_id'] for x in current})==len(current),'Repeated execution id'
from C2_event_normalization import normalize_events
_event_view_counts=normalize_events(ROOT,historical+current,NOW)
prov=[]
for unit in units:
 seen=set()
 for rid in unit['row_ids']:
  h=human.get(rid,{})
  raw_components=h.get('human_component_tiers') or '{}'
  try: components=json.loads(raw_components)
  except json.JSONDecodeError:
   keys=[k.strip() for k in h.get('human_source_keys','').split(';') if k.strip()]
   if keys and all(k in _hensel_access for k in keys):
    components={k:{'full_source':_hensel_access[k]['human_source'],'locator':_hensel_access[k]['exact_locator'],'actual_reader':_hensel_access[k]['checked_by'],'actual_scope_read':_hensel_access[k]['actual_reading_boundary'],'access_boundary':_hensel_access[k]['receipt_origin']} for k in keys}
   else:
    components={'recorded-human-sources':{'full_source':h.get('human_source_keys',''),'locator':h.get('human_exact_locations',''),'actual_reader':h.get('original_reader',''),'actual_scope_read':raw_components,'access_boundary':'Exact earlier source-reading boundaries retained in '+h.get('evidence','')}}
  for key,component in components.items():
   if not isinstance(component,dict):continue
   source=component.get('full_source') or component.get('source') or key
   locator=component.get('locator') or component.get('locators') or ''
   if isinstance(locator,(dict,list)):locator=json.dumps(locator,ensure_ascii=False)
   if 'Hua' in source:continue
   signature=(source,locator)
   if signature in seen:continue
   seen.add(signature);names=source.split('. ')[0]
   if source.startswith('The Stacks'):names='The Stacks Project Authors'
   for name in ['Daniel Ferrand','Ron Held','Steven L. Kleiman','Alexander Grothendieck','Alexandre Grothendieck','Lê Dũng Tráng']:
    if name in source:names=name
   prov.append({'statement':unit['environment'].title()+' ['+unit['label']+']','role':'uses','names':names,'sources':source,'locators':locator,'new_and_whose':'Consolidated exposition and proof by '+WHO+'. Original and current mathematical construction and same-model checks retain their exact credits and exposure boundaries in records/ADJUDICATIONS.tsv and records/C2_INTEGRATION/C2_ADJUDICATIONS.tsv; no priority or human-review claim.','read':'Recorded exact source reading: '+component.get('actual_reader',h.get('original_reader',''))+'; '+component.get('actual_scope_read','')+'; '+component.get('access_boundary',''),'checked_by':WHO+' (scope-to-text integration; earlier mathematical checks remain distinct)','checked_at':NOW})
prov.insert(0,{'statement':'paper','role':'rests_on','names':'Grothendieck; Ferrand; Kleiman; The Stacks Project Authors','sources':'Montpellier notes, EGA IV; On the inverse limit of localizations; Misconceptions about K_X; The Stacks Project','locators':'Cote 42, folios 1–6; EGA IV 20–21; Ferrand Proposition 3; Kleiman pp.203–206; exact component locators below','new_and_whose':'Continuation and consolidation by '+WHO+'. Incomplete tome; no full-tome admission.','read':'Exact inherited human-source read records are preserved in records/HUMAN_ENTRY_CENSUS.tsv.','checked_by':WHO,'checked_at':NOW})
write_tsv(ROOT/'PROVENANCE.tsv',['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at'],prov)
write_tsv(REC/'PRINTED_UNITS.tsv',['label','chapter','environment','title','statement','row_ids','clusters','proof_records','comparison_records','chapter_sha256'],[{k:json.dumps(v,ensure_ascii=False) if isinstance(v,list) else v for k,v in u.items()} for u in units])
(REC/'INTEGRATION_RECEIPT.json').write_text(json.dumps({'at':NOW,'who':WHO,'printed_occurrences':len(printed),'printed_units':len(units),'inherited_check_events':len(historical),'actual_C2_check_events':len(current),'event_view_counts':_event_view_counts,'all_inherited_dates_preserved':True,'chapters_admitted_as_complete':0,'unit_labels':[u['label'] for u in units]},indent=2)+'\n')
(REC/'UNLINKED_C2_EVENT_ROWS.json').write_text(json.dumps(unlinked,indent=2)+'\n')
print(json.dumps({'printed_occurrences':len(printed),'printed_units':len(units),'inherited_events':len(historical),'C2_events':len(current)}))
