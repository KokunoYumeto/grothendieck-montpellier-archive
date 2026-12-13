"""Refresh exact compiled crosswalks and current, explicitly incomplete front records."""
from pathlib import Path
import csv,json,re,datetime,collections,hashlib,shutil
R=Path(__file__).resolve().parents[1];REC=R/'records/C2_INTEGRATION'
now=datetime.datetime.now(datetime.timezone.utc).isoformat();who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; integrate_tome_a'
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,fields,data):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
def j(s,default):
 try:return json.loads(s)
 except (ValueError,TypeError):return default
units=rows(REC/'PRINTED_UNITS.tsv');ad={x['row_id']:x for x in rows(R/'records/ADJUDICATIONS.tsv')};human={x['row_id']:x for x in rows(R/'records/HUMAN_ENTRY_CENSUS.tsv')}
inherited_adjudication_ids=set(ad)
if (REC/'C2_ADJUDICATIONS.tsv').exists():
 ad.update({x['row_id']:x for x in rows(REC/'C2_ADJUDICATIONS.tsv')})
if (REC/'C2_HUMAN_ENTRY_CENSUS.tsv').exists():
 human.update({x['row_id']:x for x in rows(REC/'C2_HUMAN_ENTRY_CENSUS.tsv')})
for u in units:u['row_ids']=j(u['row_ids'],[])
ids={x for u in units for x in u['row_ids']};aux=R/'TOME.aux'
labels={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}',aux.read_text())}
# Metadata only: these reads never claim fresh consultation of the cited human work.
C={};catalog_files=[]
def add(k,d,reader='',path=''):
 if not isinstance(d,dict):return
 z=dict(d);z.setdefault('actual_reader',reader);z.setdefault('metadata_record',path)
 if k:
  old=C.setdefault(k,{})
  for a,b in z.items():
   if b and not old.get(a):old[a]=b
def walk(obj,reader='',path=''):
 if isinstance(obj,dict):
  rr=obj.get('actual_reader') or obj.get('reader') or obj.get('who') or reader
  key=obj.get('source_key') or obj.get('key') or obj.get('component_id')
  if key:add(key,obj,rr,path)
  for k,v in obj.items():
   if k in ['sources','source_components']:
    if isinstance(v,dict):
     for sk,sv in v.items():add(sk,sv,rr,path)
    elif isinstance(v,list):
     for sv in v:walk(sv,rr,path)
   elif isinstance(v,(dict,list)):walk(v,rr,path)
 elif isinstance(obj,list):
  for v in obj:walk(v,reader,path)
for p in sorted((R/'records').glob('*.json')):
 if any(s in p.name for s in ['SOURCE_CATALOG','SOURCE_RECEIPTS','POSITIVE_RECEIPTS','APPROVED_VALUATION']):
  try:walk(json.loads(p.read_text()),path=str(p.relative_to(R)));catalog_files.append(str(p.relative_to(R)))
  except json.JSONDecodeError:pass
for p in sorted((R/'records').glob('*ENTRY_MAP.tsv')):
 for x in rows(p):
  full=j(x.get('human_full_source_strings',''),{});loc=j(x.get('human_exact_locations',''),{});readers=j(x.get('original_readers',''),{})
  if isinstance(full,dict):
   for k,v in full.items():add(k,{'full_source':v,'locator':loc.get(k,'') if isinstance(loc,dict) else '', 'actual_reader':readers.get(k,x.get('actual_reader','')) if isinstance(readers,dict) else x.get('actual_reader','')},path=str(p.relative_to(R)))
for x in rows(R/'records/HENSELIAN_HUMAN_COMPONENT_ACCESS.tsv'):add(x['component_id'],{'full_source':x['human_source'],'locator':x['exact_locator'],'actual_reader':x['checked_by'],'actual_scope_read':x['actual_reading_boundary'],'access_boundary':x['receipt_origin']})
# Current integration aliases are metadata, never a new source reading.
_bside=REC/'B_WORKER_HUMAN_SOURCE_KEY_NORMALIZATION.json'
if _bside.exists():
 for _key,_records in json.loads(_bside.read_text())['sources'].items():
  for _record in _records:
   _n=_record['normalized']
   add(_key,{'full_source':_n['authors']+', '+_n['title']+(('; '+_n['url']) if _n.get('url') else ''),'locator':_n['exact_locator'],'actual_reader':_n['original_reader'],'actual_scope_read':_n['actual_original_read_scope'],'access_boundary':(_n.get('original_limits') or '')+'; original recorded date '+(_n.get('original_checked_at') or 'not stated in source catalog')},path=str(_bside.relative_to(R))+' -> '+_record['catalog'])
 catalog_files.append(str(_bside.relative_to(R)))
_pside=REC/'PD_HUMAN_SOURCE_KEY_NORMALIZATION.json'
if _pside.exists():
 for _key,_record in json.loads(_pside.read_text())['sources'].items():add(_key,_record,path=str(_pside.relative_to(R)))
 catalog_files.append(str(_pside.relative_to(R)))
_extra_side=REC/'C2_EXTRA_HUMAN_SOURCE_KEYS.json'
if _extra_side.exists():
 for _key,_record in json.loads(_extra_side.read_text())['sources'].items():add(_key,_record,path=str(_extra_side.relative_to(R)))
 catalog_files.append(str(_extra_side.relative_to(R)))

# Full human bibliographic strings from the individually reviewed source record.
manual={
 'Cliff2017':'Emily Cliff, Universal D-modules and stacks of étale germs of n-dimensional varieties; arXiv:1410.8457v3 (2017).',
 'KMS1993':'Ivan Kolář, Peter W. Michor and Jan Slovák, Natural Operations in Differential Geometry, Springer, 1993.',
 'Frenkel2001':'Edward Frenkel, Vertex algebras and algebraic curves; arXiv:math/0007054, Sections 4.2 and 6.1.',
 'KatsyloTimashev2008':'P. I. Katsylo and D. A. Timashev, Natural differential operations on manifolds: an algebraic approach; arXiv:math/0607074.',
 'EGAIV4Natural':'Alexander Grothendieck, with Jean Dieudonné, Éléments de géométrie algébrique IV, quatrième partie, Publications Mathématiques de l’IHÉS 32 (1967).',
 'SGA3I_FunctorialAffine':'Michel Demazure, Schémas en groupes (SGA 3), I, Exposé I, Sections 2.3 and 4.2–4.3; corrected edition by Philippe Gille and Patrick Polo.',
 'SGA3I_QuasiCoherentWeights':'Michel Demazure, Schémas en groupes (SGA 3), I, Exposé I, Propositions 4.7.2–4.7.3; corrected edition by Philippe Gille and Patrick Polo, 13 October 2024.',
 'Groth-cote34-scan081':'Alexander Grothendieck, Montpellier manuscripts, cote 34, scan 081, manuscript II.29.',
 'Kuhlmann2004':'Franz-Viktor Kuhlmann, Value groups, residue fields and bad places of rational function fields, Transactions AMS 356 (2004), 4559–4600; author version 12 August 2013.',
 'Stacks-inertia':'The Stacks Project Authors, The Stacks Project, valuation and fundamental-group lemmas.',
 'Illusie1994':'Luc Illusie, Autour du théorème de monodromie locale, Astérisque 223 (1994), 9–57.'}
manual['HENSELIAN_A_ISOLATED_HUMAN_SUPPLEMENT']='The Stacks Project Authors, The Stacks Project; Peter J. Haine, Tim Holzschuh and Sebastian Wolf, Nonabelian basechange theorems and étale homotopy theory (2024).'
manual['HENSELIAN_B_CLEAN_HUMAN_SOURCE_ADDENDUM']='Joseph Lipman, resolution of excellent normal surfaces, as presented in The Stacks Project, Theorem 54.14.5, Tag 0BGP; The Stacks Project Authors, supporting lemmas itemized in HENSELIAN_B_CLEAN_HUMAN_SOURCE_ADDENDUM.md.'
for k,v in manual.items():add(k,{'full_source':v})

def get(k,c,h):
 b=dict(C.get(k,{}));b.update({a:v for a,v in c.items() if v})
 source=next((b[a] for a in ['full_source','full_bibliography','bibliography','human_source','source'] if isinstance(b.get(a),str) and b[a]),'')
 if not source and ('author' in b or 'authors' in b):source=(b.get('authors') or b.get('author'))+', '+(b.get('title') or k)+(('; '+b['url']) if b.get('url') else '')
 if not source and re.search(r'(?:Stacks|STACKS)',k):source='The Stacks Project Authors, The Stacks Project.'
 if not source and k.startswith('Deligne'):source='Pierre Deligne, letter to Alexander Grothendieck, Brussels, 17 October 1966; Montpellier cote 23, scans 060–065.'
 if not source:source=k
 loc=next((b[a] for a in ['locator','exact_locator','locators'] if b.get(a)),'')
 locmap=j(h.get('human_exact_locations',''),{})
 if not loc and isinstance(locmap,dict):loc=locmap.get(k,'')
 if not loc:loc=h.get('human_exact_locations','')
 if isinstance(loc,(dict,list)):loc=json.dumps(loc,ensure_ascii=False)
 reader=b.get('actual_reader') or b.get('who') or h.get('original_reader','')
 scope=b.get('actual_scope_read') or b.get('scope_actually_read') or b.get('actual_reading_boundary') or b.get('read_status') or b.get('access') or c.get('role','')
 boundary=b.get('access_boundary') or b.get('edition_access_boundary') or b.get('edition_and_access_boundary') or c.get('access_limit') or c.get('limit') or ''
 return source,loc,reader,scope,boundary,b.get('metadata_record','')
prov=[];unresolved=[]
for u in units:
 number,page=labels.get(u['label'],('', ''));display=u['environment'].title()+' '+number+((' ('+u['title']+')') if u['title'] else '')
 credits=' | '.join(dict.fromkeys(ad[r]['credited_to'] for r in u['row_ids']))
 seen=set()
 for rid in u['row_ids']:
  h=human.get(rid,{});components=j(h.get('human_component_tiers',''),None)
  if not isinstance(components,dict):
   keys=j(h.get('human_source_keys',''),None)
   if not isinstance(keys,list):keys=[x.strip() for x in h.get('human_source_keys','').split(';') if x.strip()]
   components={k:{} for k in keys}
  for key,c in components.items():
   if not isinstance(c,dict):c={'tier':str(c)}
   source,loc,reader,scope,boundary,metadata=get(key,c,h)
   if 'Hua' in source:continue
   if source==key:unresolved.append({'label':u['label'],'row_id':rid,'source_key':key,'record':h.get('evidence','')})
   sig=(source,loc)
   if sig in seen:continue
   seen.add(sig)
   names=source.split(', ')[0] if ', ' in source else source
   prov.append({'statement':display,'role':'uses','names':names,'sources':source,'locators':loc,'new_and_whose':'Consolidated exposition: '+who+'. Preserved mathematical and review credits: '+credits,'read':'Recorded reading by '+reader+': '+scope+'; '+boundary+'; metadata '+metadata+'; exact earlier placement '+h.get('evidence',''),'checked_by':who+' (source-to-printed-statement integration; not a new primary-source reading)','checked_at':now})
names='; '.join(dict.fromkeys(x['names'] for x in prov));sources=' | '.join(dict.fromkeys(x['sources'] for x in prov))
prov.insert(0,{'statement':'paper','role':'rests_on','names':names,'sources':sources,'locators':'Exact theorem/page/tag and manuscript locations are given in the per-statement rows. The full-volume provenance test remains incomplete.','new_and_whose':'Consolidation by '+who+'. Original AI model/setting and human credits remain at the exact printed statements below.','read':'Recorded bounded source readings; exact historical and C2 readers/dates remain separate. Metadata integration is not a new reading of all cited originals.','checked_by':who,'checked_at':now})
write(R/'PROVENANCE.tsv',['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at'],prov)
(REC/'PROVENANCE_NORMALIZATION_LIMITS.json').write_text(json.dumps({'at':now,'metadata_catalogs_read':catalog_files,'unresolved_source_keys':unresolved,'whole_volume_test_passed':False},ensure_ascii=False,indent=2)+'\n')
lib={x['eid']:x for x in rows(Path('/tmp/series_book_i_c2/completion_input/TOME_I_A/index/LIBRARY.tsv'))}
links=[]
for u in units:
 n,p=labels.get(u['label'],('',''))
 for rid in u['row_ids']:
  if rid in lib:links.append({'eid':rid,'library_number':lib[rid]['library_number'],'tome':'A','label':u['label'],'theorem_number':n,'page':p})
write(R/'LIBRARY_LINKS.tsv',['eid','library_number','tome','label','theorem_number','page'],links)
# Inline bibliography is authoritative for the typeset edition. Preserve every complete citation in BibTeX too.
bib={}
for p in sorted(REC.glob('*_BIBITEMS.json')):
 for k,v in json.loads(p.read_text()).items():bib.setdefault(k,v)
# Current dated derivatives override immutable historical bibliography records.
_override_path=REC/'C2_BIBITEM_OVERRIDES.json'
if _override_path.exists():bib.update(json.loads(_override_path.read_text()))
items=[];literature=[]
for k,v in bib.items():
 full=re.sub(r'^\\bibitem(?:\[[\s\S]*?\])?\{[^}]+\}\s*','',v).strip()
 title=re.search(r'\\emph\{([^}]+)\}',full);title=title[1] if title else full.split('\n')[0].strip()
 items.append('@misc{'+k+',\n  title = {'+title+'},\n  howpublished = {'+full+'},\n  note = {verified against accepted source metadata; exact primary access boundaries are in PROVENANCE.tsv}\n}')
 used=[u['label'] for u in units if re.search(r'\\cite[pt]?(?:\[[^\]]*\])?\{[^}]*\b'+re.escape(k)+r'\b', (R/u['chapter']).read_text())]
 literature.append({'identifier':k,'authors':full.split(',')[0].strip(),'title':title,'date':';'.join(dict.fromkeys(re.findall(r'(?<!\d)(?:18|19|20)\d\d(?!\d)',full))),'where_used':';'.join(used),'how_used':full})
(R/'TOME_references.bib').write_text('% Complete inline citation records for the integrated edition.\n\n'+'\n\n'.join(items)+'\n')
write(R/'LITERATURE.tsv',['identifier','authors','title','date','where_used','how_used'],literature)
# Frozen-current build copies are byte-identical to the actual compiled roots.
for stem in ['TOME','TOME_WITH_HIS_TEXT']:
 for ext in ['pdf','log','aux']:
  p=R/(stem+'.'+ext)
  if p.exists():shutil.copy2(p,REC/'build'/(stem+'.'+ext))
nt=len(ids);nu=len(units);inherited_printed=len(ids & inherited_adjudication_ids);new_current_printed=len(ids-inherited_adjudication_ids);tiers=collections.Counter(human[x]['whole_entry_tier'] for x in ids);alltiers=collections.Counter(x['whole_entry_tier'] for x in human.values());events=rows(R/'CHECK_EVENTS.tsv')
event_views=j((REC/'CHECK_EVENT_VIEW_COUNTS.json').read_text(),{})
assert event_views.get('canonical_printed_mathematical_event_rows')==len(events)
remaining_original=sorted(inherited_adjudication_ids-ids)
write(REC/'REMAINING_ORIGINAL_APPROVED.tsv',['row_id','cluster','mathematical_status','remaining_admission_work'],[{k:ad[x].get(k,'') for k in ['row_id','cluster','mathematical_status','remaining_admission_work']} for x in remaining_original])
remaining_clusters=sorted({ad[x]['cluster'] for x in remaining_original})
_build=j((REC/'build/LATEST_BUILD.json').read_text(),{}) if (REC/'build/LATEST_BUILD.json').exists() else {}
_source_hashes=_build.get('source_sha256',{})
_build_source_match=bool(_source_hashes) and all((R/p).is_file() and hashlib.sha256((R/p).read_bytes()).hexdigest()==h for p,h in _source_hashes.items())
_pdf_hashes={stem:hashlib.sha256((R/(stem+'.pdf')).read_bytes()).hexdigest() for stem in ['TOME','TOME_WITH_HIS_TEXT'] if (R/(stem+'.pdf')).exists()}
_matching_visual=None
for _p in sorted(REC.glob('visual_*/ALL_PAGE_FINAL_OBSERVER_REVIEW.json')):
 _v=j(_p.read_text(),{})
 if str(_v.get('status','')).startswith('PASS') and all(_v.get('results',{}).get(stem,{}).get('pdf_sha256')==h and _v.get('results',{}).get(stem,{}).get('all_pdf_pages_observed') for stem,h in _pdf_hashes.items()) and len(_pdf_hashes)==2:
  _matching_visual=str(_p.relative_to(R))
_visual_ready=bool(_build_source_match and _matching_visual)
technical_status=('Both exact current PDF editions have passed the recorded all-page visual review and strict line-edge geometry check. Receipt: '+_matching_visual+'.') if _visual_ready else ('The latest technical and visual PASS applies only to its recorded PDF hashes. A source-matched rebuild and/or exact-pair observer review remains pending for the current source.')
_method_census=j((REC/'METHOD_CREDIT_CENSUS_CURRENT.json').read_text(),{}) if (REC/'METHOD_CREDIT_CENSUS_CURRENT.json').exists() else {}
(REC/'CURRENT_STATE.json').write_text(json.dumps({'at':now,'printed_occurrences':nt,'inherited_printed_occurrences':inherited_printed,'new_C2_printed_occurrences':new_current_printed,'printed_units':nu,'compiled_aux_crosswalk_labels':sum(u['label'] in labels for u in units),'library_links':len(links),'printed_tiers':dict(tiers),'full_inventory_rows':len(human),'full_inventory_tiers':dict(alltiers),'check_event_rows':len(events),'event_view_counts':event_views,'build_source_hashes_match_current':_build_source_match,'current_exact_pair_visual_ready':_visual_ready,'matching_visual_receipt':_matching_visual,'whole_volume_admitted':False,'method_credit_census':_method_census},indent=2)+'\n')
(R/'REPORT.md').write_text(f'''INCOMPLETE\n\n# Tome A integration report\n\nUpdated {now}. Worker: {who}.\n\nThe current authored text integrates **{nt} decided occurrences in {nu} printed mathematical units**. Both editions contain complete proofs, exact known-result citations and the accepted counterexamples for these units. The integration does not declare any whole chapter or tome complete.\n\nOf these, {inherited_printed} are among the original 282 approved occurrences and {new_current_printed} are separately recorded current C2 decisions. Current decisions are stored in records/C2_INTEGRATION/C2_ADJUDICATIONS.tsv; no new decision is inserted into the original ledger. All 282 inherited mathematical decisions remain immutable in records/ADJUDICATIONS.tsv: 245 proved, 34 known/cited, and 3 false as stated with counterexample and corrected statement. Unprinted decided entries retain those decisions; an unfulfilled current independent-main gate is not relabelled as mathematical ignorance. There are {len(human):,} current inventory and placement rows, including the original 10,440 reconciliation rows, and 8,506 required indexed identifiers. The full inventory has not been decided or given final chapter placement.\n\n## Provenance and checks\n\nPrinted-occurrence human-placement tiers, denominator {nt}: {dict(tiers)}. Full census, denominator {len(human)}: {dict(alltiers)}; the blank category consists of rows without a completed whole-entry placement. Tier (d) is a checked assembly with named human ingredients, not a novelty finding. Whole-volume provenance remains incomplete. The metadata normalization limits are explicit in records/C2_INTEGRATION/PROVENANCE_NORMALIZATION_LIMITS.json.\n\nThe separately verified printed method-credit census currently contains {_method_census.get('verified_printed_method_credit_families',0)} families. Its bounded scope is recorded in METHOD_CREDIT_CENSUS_CURRENT.json and METHOD_CREDITS_CURRENT.tsv under records/C2_INTEGRATION. The whole-book method audit remains incomplete; this count is distinct from occurrence tiers and mathematical movements.\n\nCHECK_EVENTS.tsv contains {len(events)} mathematical events with a prescribed method and a verified printed label. The complete raw registration view records/C2_INTEGRATION/CHECK_EVENTS_ALL_REGISTERED_RAW.tsv preserves {event_views['raw_registered_event_rows']} events, including all {event_views['raw_inherited_event_rows']} inherited events and {event_views['raw_C2_event_rows']} C2 events, with their original actors, dates, outcomes and exposure limits. Separate audited views retain {event_views['administrative_event_rows']} administrative records, {event_views['partial_mathematical_attempt_rows']} partial attempts and {event_views['unbound_mathematical_event_rows']} mathematical records whose printed binding remains open. The type normalization does not repeat a proof check, change a verdict or count as mathematical movement. New C2 executions are identified by their separate evidence files. New natural-bundle and depth reconstructions were sealed before target comparison. Incomplete boundary reconstruction, source-aware comparisons and finite controls are separate kinds of evidence. No human expert review or formal mathematical certificate is claimed.\n\n## Current unfinished work\n\nThere are {len(remaining_original)} original approved occurrences still outside the printed units. Their exact identifiers and preserved decisions are listed in records/C2_INTEGRATION/REMAINING_ORIGINAL_APPROVED.tsv. The actual remaining clusters are: {remaining_clusters}. Their inherited accepted statuses remain. The printed PD, diagram, integer, arithmetic and finite-cover results retain their individual independent/source-aware boundaries. The fixed-boundary check found a bibliographic correction to Orgogozo's characteristic-exponent convention; an incomplete reconstruction is neither a counterexample nor full independent approval. No unsupported broad promotion is made.\n\n{technical_status}\n\nFull-source reading, all required row decisions, whole-volume notation/citation harmonization, two complete mathematical readings and final independent referee review are unfinished. The current record is a work checkpoint. The permanent Mellin exclusion remains in force. Original source packages and raw human source bodies are not included in the authored checkpoint.\n\n## Reproduction\n\nRun code/C2_integrate.py to regenerate exact occurrence-to-statement mappings and relink historical checks; run code/C2_build.py with the restored LuaLaTeX runtime; then code/C2_refresh_metadata.py for compiled number/page crosswalks and byte-identical build copies. Family helpers are recorded creation scripts and are not generally idempotent. No script is an independent proof certificate.\n''')
(R/'GATES.md').write_text(f'''# Tome A gates during C2 integration\n\nThis is an incomplete manuscript. No chapter or whole-tome admission is asserted.\n\n| Gate | Actual state |\n|---|---|\n| Human provenance | Individually placed printed occurrences: {nt}; full {len(human):,}-row placement remains incomplete. Exact inherited readers and limits are preserved. |\n| Useful result and idea | {nu} printed mathematical units, with explanatory methods and full proofs/citations. |\n| Attacked main step | Each included family is tied to actual accepted reproof/comparison records; natural-bundle and depth gaps received new separate-instance checks. Other main gaps remain outside the printed text. |\n| Faithful statement | INVENTORY.tsv stores the exact printed LaTeX statement for each represented occurrence; original variants and verdicts remain immutable. |\n| Nearest human work | Explicit source and theorem/page/tag locators; (d) placements do not claim priority. Unresolved metadata identifiers remain a recorded gate. |\n| Usable text | {technical_status} |\n| Length and reader cost | The current content is organized in mathematical chapters. No summary stands in for missing proofs; required unprinted entries remain outstanding. |\n| Final reviews | Neither two complete manuscript readings nor the final independent whole-tome referee has passed. |\n\nCHECK_EVENTS.tsv is the strictly typed mathematical view with verified printed labels. The full raw registration view and the separate administrative, partial-attempt and unbound-mathematical views preserve every event. A check label attached after integration does not change the original exposure boundary or execution date.\n''')
(R/'NOTATION.md').write_text('''# Notation in the current integrated text\n\nAll rings are commutative with identity unless stated otherwise. The second-total derived-adjunction section explicitly permits noncommutative unital rings and tests left-module flatness against right modules. Ordinary tensor products, differentials and modules are used unless a derived, completed or continuous construction is explicitly named. Formal smoothness of a power-series algebra uses the discrete topology and arbitrary square-zero test ideals. A cohomological complex has Tor in negative degrees.\n\nNatural bundles use augmented principal parts and pointed coordinate frames; their action convention is (pg,v)~(p,gv), with algebraic left actions. Quasi-coherent weights are integral and modules need not have finite rank unless stated.\n\nIn the depth chapter, A_x^i denotes a supported integral cohomology stalk, P_x^i the stable local homotopy group of the complement shifted by one, and hd>=n means relative connectivity through n-1. Tor G there is the torsion subgroup; elsewhere Tor^A_i is derived tensor homology. These different uses are fixed in the relevant chapter.\n\nIn the valuation section, V is the base DVR, I its absolute inertia subgroup, and V_G the Gauss valuation ring. The map is surjective for the specified Gauss choice; arbitrary dominating valuations need not have finite-index inertia image.\n\nGlobal notation harmonization remains open as the remaining chapters are written. No notation is inferred for an unprinted inventory entry.\n''')
(R/'REFEREE.md').write_text(f'''# Referee state of the incomplete manuscript\n\nThe inherited proofs and current mathematical units have individual evidence in ADJUDICATIONS.tsv, CHECK_EVENTS.tsv and records/C2_INTEGRATION. Independent statement-only reconstruction, exposed source-aware comparison and finite exact computation remain distinct. The sealed natural-bundle and depth reconstructions precede target-proof exposure; the partial fixed-boundary reconstruction does not endorse the general proper case.\n\nNo complete-manuscript independent referee reading has yet occurred. The current integration has not received human expert review or formal proof verification. Compilation is a typesetting check, and finite computations do not prove the infinite universal statements.\n\n{technical_status}\n\nOpen obligations are full inventory decisions, whole-volume provenance, remaining main-proof gates, final notation/bibliographic harmonization and two complete mathematical readings. The report therefore remains INCOMPLETE.\n''')
# Exact result locators: no declaration of new mathematical priority.
finding=['# Printed results and refinements\n','The word “refinement” below describes the checked scope of this account; human antecedents and original AI contributions are recorded per statement. It is not a priority claim.\n','| Printed result | Page | Mathematical label | Represented occurrences |\n|---|---:|---|---:|']
for u in units:
 n,p=labels.get(u['label'],('pending','pending'));finding.append('| '+u['environment'].title()+' '+n+(' — '+u['title'] if u['title'] else '')+' | '+p+' | '+u['label']+' | '+str(len(u['row_ids']))+' |')
finding.append('\nThe exact printed statements are in INVENTORY.tsv and records/C2_INTEGRATION/PRINTED_UNITS.tsv. The family proof, variant comparison, original credited authors and actual execution boundaries remain in the preserved adjudications and event ledgers. Whole-volume completion is not asserted.\n')
(R/'PRINTED_RESULTS.md').write_text('\n'.join(finding))
# The complete catalogue includes known human results; it is not a novelty list.
new_finding=['# Constructions, refinements and corrections in this account\n',
 'This bounded list retains the nonclassical constructions, checked assemblies and corrections represented in the current text. Each entry retains its exact original credit and nearest human antecedents in INVENTORY.tsv and PROVENANCE.tsv. Inclusion is not a claim of priority; a tier (d) assembly is expressly not a novelty finding. Known human results and the source-level 0H94 repair are listed only in PRINTED_RESULTS.md.\n',
 '| Printed result | Page | Mathematical label | Represented occurrences |\n|---|---:|---|---:|']
for u in units:
 _eligible=[rid for rid in u['row_ids'] if not ad[rid]['mathematical_status'].startswith('known') and not rid.startswith('E:stacks:') and human[rid]['whole_entry_tier'] in {'b','c','d'}]
 if not _eligible:continue
 n,p=labels.get(u['label'],('pending','pending'));new_finding.append('| '+u['environment'].title()+' '+n+(' — '+u['title'] if u['title'] else '')+' | '+p+' | '+u['label']+' | '+str(len(_eligible))+' |')
new_finding.append('\nExact scopes, authors, counterexamples, proof variants and exposure limits are those of the preserved adjudications. This list neither admits a whole chapter nor closes the remaining source and referee gates.\n')
(R/'NEW_FINDINGS.md').write_text('\n'.join(new_finding))
# Preserve the original placement plan, adding a truthful active-state preface.
p=R/'TOME_PLAN.md';t=p.read_text();start=t.find('<!-- C2 CURRENT START -->');end=t.find('<!-- C2 CURRENT END -->')
if start>=0 and end>=0:t=t[:start]+t[end+len('<!-- C2 CURRENT END -->'):]
p.write_text(f'''<!-- C2 CURRENT START -->\n# Current integration status\n\nAs of {now}, {nt} decided occurrences are integrated into {nu} mathematical units. The inherited full row-routing plan below remains a provisional plan, not an admission. Current authored chapter files and exact labels are listed in records/C2_INTEGRATION/PRINTED_UNITS.tsv. Depth belongs to the local-cohomology chapter; final numbering is given by the compiled crosswalk. No chapter is complete.\n<!-- C2 CURRENT END -->\n\n'''+t.lstrip())
_open=R/'OPEN_DECISIONS.md';_old=_open.read_text()
_start=_old.find('<!-- C2 OPEN CURRENT START -->');_end=_old.find('<!-- C2 OPEN CURRENT END -->')
if _start>=0 and _end>=0:_old=_old[:_start]+_old[_end+len('<!-- C2 OPEN CURRENT END -->'):]
_aggregate_ids={'E:VOL_III_D_SCHEMES:theorem-nerve','PAPER:d62d89e1cccd:theorem-nerve'}
_aggregate_note=('The aggregate nerve pair remains outside current adjudications while its isolated main check is under review.' if not _aggregate_ids<=ids else 'The aggregate nerve pair has its separate exact current adjudication and check records; its scope is not inferred from auxiliary admission.')
_open.write_text(f'''<!-- C2 OPEN CURRENT START -->
# Current C2 decisions and open work

Updated {now}; {who}.

The active C2 manuscript represents {nt} occurrences in {nu} units:
{inherited_printed} of the original282 approved occurrences and
{new_current_printed} separately recorded current decisions. Exactly
{len(remaining_original)} original approved occurrences remain unprinted;
their preserved decisions and exact IDs are in
records/C2_INTEGRATION/REMAINING_ORIGINAL_APPROVED.tsv. No whole chapter
or tome has passed final admission.

{technical_status}

{_aggregate_note}
The four newly registered auxiliary nerve units have two exact occurrences
each and source-aware review credit only. The corrected append-vertex
method is an additional full proof of the existing contraction statement.

The fixed-original-boundary general scope includes regular nonprojective
schemes with arbitrary boundary, including boundaries without normal
crossings. A partial projective or normal-crossings result therefore does
not cover every regular case. Only an explicitly isolated codimension-two
residual may be described as singular/nonprojective. The current full-main
gate and any favorable partial results must retain their exact scopes.

The historical O08 missing-tail hold below is superseded only for the
exact complete record delivered in telegram004 and its verified current
adjudication; no other truncated source is thereby completed. The analogous
exact relative pro-Tor recovery has its separate current record. Earlier
source-aware and independent checks retain their original dates.

The rest of this file is the preserved dated history of the December10
session. Its old timed stop, zero-printed state, unopened-Tome-B state and
then-pending source holds describe that historical session; they are not
current C2 instructions or claims. Current run authority, review times
and checkpoint transport are recorded at the series root.
<!-- C2 OPEN CURRENT END -->

'''+_old.lstrip())
print(json.dumps({'printed_occurrences':nt,'printed_units':nu,'compiled_labels':sum(u['label'] in labels for u in units),'library_links':len(links),'unresolved_provenance_keys':len(unresolved)}))
