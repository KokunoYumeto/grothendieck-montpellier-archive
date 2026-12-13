#!/usr/bin/env python3
"""Prepare V2 binding metadata exclusively; V1 and masters are immutable."""
from pathlib import Path
import argparse,collections,csv,hashlib,io,json,re,copy
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1]
P='CH03_SCOPED_APPLICATION_'
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def j(n):return json.loads((ROOT/n).read_text())
def table(n):
 with (ROOT/n).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def tsv(rows,fields=None):
 fields=fields or list(rows[0]);s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue().encode()
def enc(row,fields):
 s=io.StringIO(newline='');csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n').writerow(row);return s.getvalue().encode()
def rawrows(b):
 s=b.decode();lines=s.splitlines(keepends=True);rd=csv.reader(io.StringIO(s,newline=''),delimiter='\t');fs=next(rd);last=rd.line_num;head=''.join(lines[:last]).encode();rows=[];chunks=[]
 for vals in rd:
  rows.append(dict(zip(fs,vals)));chunks.append(''.join(lines[last:rd.line_num]).encode());last=rd.line_num
 assert head+b''.join(chunks)==b
 return fs,rows,head,chunks

def main():
 if not __debug__:raise RuntimeError('Optimized Python forbidden')
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--event-review');ns=ap.parse_args();out=ns.out.resolve()
 oldpath='records/'+P+'MANIFEST.json';old=j(oldpath);assert sha((ROOT/oldpath).read_bytes())=='3e17cc73ffd5c5490287264faa254dc3f67af6fac0eabd5f1c5ec8ac1372ca2e'
 preserved={n:sha((ROOT/n).read_bytes()) for n in old['baseline_hashes']}
 assert preserved==old['baseline_hashes']
 for n,h in old['protected_source_hashes'].items():assert sha((ROOT/n).read_bytes())==h,n
 v1files={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in (ROOT/'records').glob(P+'*') if '_V2.' not in p.name}
 ev=table(old['payloads']['new_events']['path']);assert len(ev)==144
 aux={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',(ROOT/'TOME.aux').read_text())}
 choices={}
 def put(suffix,primary,additional,why):
  eid='TOME-II-B-CH03-'+suffix
  assert eid not in choices
  labs=list(dict.fromkeys([primary]+additional))
  assert all(x in aux for x in labs),(eid,[x for x in labs if x not in aux])
  choices[eid]={'primary':primary,'additional':labs[1:],'rationale':why}
 A=['lem:ch03-covariant-lifting','cor:ch03-finite-power']
 for s in ['A-first-comparison','A-separate-check']:
  put(s,'thm:ch03-finite-criterion',A,'The recorded scalar-form finite criterion and its covariant lifting/finite-power consequence bind to Theorem A. This binding does not turn its use as a prerequisite of B into an independent check of the uniform bound.')
 for s in ['B-first-comparison','B-separate-check']:
  put(s,'thm:ch03-uniform-bound',['lem:ch03-elimination-bound'],'The recorded rational-table degree, exterior encoding and arity bounds bind to Theorem B and its elimination estimate; coefficient restrictions and prior exposure remain exactly as recorded.')
 put('AB-prose','thm:ch03-finite-criterion',['thm:ch03-uniform-bound','lem:ch03-covariant-lifting','cor:ch03-finite-power','lem:ch03-elimination-bound','cor:ch03-presented-coefficient-bound'],'The complete A/B prose review includes both theorems and their displayed lifting, elimination and presented-coefficient clauses; its exposed status is unchanged.')
 put('graph-matrix-root','prop:ch03-graph-product',['prop:ch03-contraction-matrix','prop:ch03-projective-abelian-matrices','prop:ch03-pairing-presentation','cor:ch03-pairing-dimensions'],'The named graph, ambient contraction and projective/abelian matrix calculations and pairing dimensions are the exact recorded targets; prior matrix-proof exposure is retained.')
 put('matrix-separate','prop:ch03-contraction-matrix',[],'This is the separate full-ambient contraction-matrix derivation. The shared receipt also contains Fermat work, which has its own separate event; this row does not certify every graph-family clause.')
 for s in ['geometric-first-comparison','geometric-prose']:
  put(s,'thm:ch03-curve-criterion',['thm:ch03-regular-surface-criterion','lem:ch03-seven-term-contractions','lem:ch03-even-dimension-threshold','cor:ch03-hyperelliptic-marks'],'The curve and connected regular-surface fragment is the recorded scope, including the stated contractions and pure-even threshold. The separate K3 and product fragments were expressly outside the bounded prose referee.')
 put('abelian-two-methods','thm:ch03-abelian-marks',['lem:ch03-torsion-translations','lem:ch03-marked-augmentation','eq:ch03-fourier-identities'],'The two abelian-marking proofs and their Pic0/Fourier, augmentation and torsion-translation steps are retained as distinct methods at the original exposed review scope.')
 put('quotient-C','thm:ch03-quotient-albanese',['prop:ch03-picard-norm-invariants'],'The exact actual-mark rational-Albanese quotient theorem is primary; the invariant-sum/norm mechanism remains a separately identified subordinate result.')
 put('quotient-norm-root','prop:ch03-picard-norm-invariants',['thm:ch03-quotient-albanese'],'This separate event checks the Picard norm invariant-summand method used by the quotient theorem, with reduced Picard and all-characteristic isogeny limits.')
 put('pure-even-route','thm:ch03-pure-even-criterion',['prop:ch03-finite-field-parity','prop:ch03-minimal-rectangle-kimura'],'The distinct pure-even route is primary; the exact finite-field parity and minimal-rectangle imports are related known clauses, with their original hypothesis limits.')
 put('mixed-parity-route','thm:parity-assisted-finite-criterion',['lem:mixed-projective-tensors','lem:external-parity-cancellation','thm:parity-assisted-weil-criterion','ex:parity-trace-zero-control'],'The event covers projective-injective mixed tensors and external-parity cancellation, then the two stated finite criteria and their control; it does not assert reductivity of arbitrary supergroup representations.')
 put('K3-product-prose','thm:ch03-k3-determinant',['cor:ch03-k3-transcendental','cor:ch03-k3-stable-range','prop:ch03-products-parity'],'The exact K3 equivalences, unconditional stable range and product/parity statement are the bounded reviewed block. General K3 vanishing remains open.')
 put('Fermat-separate-application','ex:ch03-fermat',[],'The separate known Fermat application and its correct half-odd projection coefficient bind only to the stated Fermat example; existing literature priority is retained.')
 put('higher-known-scope','known:ch03-modified-cohomology-threshold',['known:ch03-modified-products-marks','known:ch03-moonen-yin-bounds','known:ch03-voisin-eventual-vanishing','known:ch03-hilbert-k3-modified-diagonal','rem:ch03-universal-cycle-proof-status'],'This grouped source audit matches each named higher-diagonal block and the separate Voisin-route qualification/NOY replacement; it is not blanket validation of the2015 paper.')
 for s in ['critical-retraction-worker','critical-retraction-root']:
  put(s,'lem:ch03-critical-alternating-projector',['prop:ch03-chow-retraction-criterion'],'The critical partial-trace calculation and the actual nilpotent-error retraction criterion are the two formal arguments checked here; zero partial trace is not motive vanishing.')
 for s in ['Kummer-root','Kummer-prose']:
  put(s,'prop:ch03-product-kummer',['known:ch03-heisenberg-abelian-motives','corr:ch03-nonisogenous-automorphisms'],'The product Kummer calculation, separately credited Heisenberg family/H2-isometry input and bounded nonisogenous-automorphism correction bind to their own printed statements.')
 inc=['prop:ch03-incidence-normalization','lem:ch03-incidence-scalars','ex:ch03-incidence-divisor-square','eq:ch03-incidence-dcm']
 for s in ['incidence-root','incidence-worker']:
  put(s,'thm:ch03-incidence-nonvanishing',inc,'The finite six-operation nonvanishing/normalization proof is checked only at its recorded generic Hodge scope. Later family and rational-quadratic extensions have a different event.')
 literal=[x['label'] for x in j('records/CH03_LITERAL_SCOPE_REVIEW.json')['clauses']]
 for s in ['literal-root','literal-exposed-review']:
  put(s,literal[0],literal[1:],'The bounded literal-clause record identifies these ten exact anchors: eight proof/calculation blocks and the subset-count and composition paragraphs. Actual field-rational markings and each control limitation are retained.')
 put('young-normalization','corr:ch03-young-normalization',[],'The group-algebra computation Y_(2,2)^2=12Y corrects the two stated denominators, while leaving the unnormalized tensor-kernel theorem unchanged.')
 put('quot-middle-local','prop:ch03-quot-middle-six-twelve',[],'Only the stipulated length-two local coefficient calculation is checked here; it does not validate the global virtual class, localization or surface conclusions.')
 put('hua-spink-scope','prop:ch03-graph-product',['known:ch03-spink-relations','corr:ch03-spink-boundary'],'The Hua ungraded antecedent is cited at the graph comparison, and the separate fixed-m Spink theorem/boundary correction has its own anchors. No full realization-kernel theorem is attributed to Hua.')
 put('editorial-occurrences','ch:chow-relations',['cor:ch03-low-factor-tables','prop:ch03-coordinate-operations','def:ch03-pointed-partitions','thm:ch03-finite-criterion','prop:ch03-products-parity','thm:parity-assisted-finite-criterion','prop:ch03-pure-tensor-input','cor:ch03-pairing-dimensions','thm:ch03-k3-determinant','cor:ch03-k3-stable-range','ex:ch03-fermat'],'This is chapter-level documentary/editorial reconciliation, including exact mathematical notation destinations and blank/cancelled fragments; record-only N11/N12 repairs remain documentary and no proof event is inferred.')
 known={x['atom_id']:x for x in table('records/CH03_CONSOLIDATED_KNOWN_INPUTS.tsv')}
 for e in ev:
  if '-KNOWN-' not in e['event_id']:continue
  k=known[e['statement_id']];labs=[l for l in k['targets'].split(';') if l in aux];assert labs
  primary=k['primary_printed_label'] if k['primary_printed_label'] in labs else labs[0]
  put(e['event_id'].removeprefix('TOME-II-B-CH03-'),primary,[l for l in labs if l!=primary], 'Known-source matching only: '+k['statement']+' Exact source scope: '+k['exact_primary_locator']+'. The labels identify the printed use, not an independent proof of the whole receiving theorem. Reading limit: '+k['reading_limit'])
 put('CONSOL-extension-primary-comparison','thm:ch03-super-kummer-rational-extension',['lem:ch03-k3-fixed-exterior-specialization','lem:ch03-pointwise-fourfold-retraction'],'This later extension event, distinct from the finite incidence proof, covers the fixed exterior specialization, pointwise retraction and exact rational-embedding theorem at their respective hypotheses.')
 tail=list(dict.fromkeys(x['printed_target'] for x in table('records/CH03_TAILS_SUPPLEMENT_METHODS.tsv')))
 put('CONSOL-tail-methods',tail[0],tail[1:],'Documentary import of the fourteen individually recorded Moretti, local Quot and conditional KS methods. These printed anchors preserve the method split and do not claim new proofs or fresh primary reading.')
 global4=['thm:ch03-surface-integral-degree','cor:ch03-surface-pg-zero-albanese','thm:ch03-surface-chow-relation','cor:ch03-surface-tate-consequences']
 surface19=[x['label'] for x in table('records/CH03_GLOBAL_PENDING_FOLLOWON_FORMAL_PROPOSALS.tsv')]
 put('CONSOL-surface-exposed-draft',global4[0],surface19[1:],'The complete historical candidate reading is bound to the corresponding now-printed declarations. This records that earlier snapshot only; later additions are not retroactively included and all four global proposals remain OPEN.')
 for suffix,primary,records in [
  ('CONSOL-surface-classical-inputs','lem:ch03-surface-arrow',{'records/CH03_BLOCH_CLASSICAL_PRIMARY_ROOT_CONTINUATION.json','records/CH03_BLOCH_BASIC_PRIMARY_BIVARIANT_RECEIPTS.json'}),
  ('CONSOL-surface-residual-inputs','lem:ch03-surface-characteristic-vector',{'records/CH03_BLOCH_RESIDUAL_PRIMARY_ROOT_CONTINUATION.json','records/CH03_CONSOLIDATED_PRIMARY_READINGS.json'})]:
  labs=list(dict.fromkeys(l for k in known.values() if set(k['primary_receipts'].split(';'))&records for l in k['targets'].split(';') if l in aux))
  put(suffix,primary,labs,'This imports the existing bounded classical-source receipts at their exact printed local uses; it is not a proof of any global surface conclusion. Each source-reading limitation in the original event/receipt is unchanged.')
 put('CONSOL-surface-foundation-integration','sec:ch03-surface-zero-cycles',surface19+['known:ch03-moretti-quadratic-points','known:ch03-incidence-degree-functional'],'Historical19:54 source/precision integration is bound to the proposed-argument section and exact affected surface/Moretti destinations. Its original unintegrated-state wording is a dated snapshot, not the current placement status.')
 put('CONSOL-surface-blind-attempt-unsuccessful',global4[0],[global4[1]],'The first strict attempt addressed the degree and Albanese main statements. Both remain OPEN; conditional local reductions are not converted into a main-theorem pass.')
 sat=[x['printed_label'] for x in table('records/CH03_POST_CP14_DELTA_FORMAL_ENVIRONMENTS.tsv') if 'saturation' in x['source_file'] and x['printed_label']!='not separately labelled']
 put('POST14-ks-supplement','thm:ch03-ks-full-saturation',sat,'The saved supplement contains both complete saturation proofs and the stated form/amplification/compression consequences. An initial actual cycle remains a premise where required.')
 put('POST14-ks-root','thm:ch03-ks-full-saturation',['thm:ch03-ks-full-form-isomorphism','lem:ch03-ks-nonzero-amplification','lem:ch03-ks-independent-coefficient-matrices','cor:ch03-ks-saturated-cycle-targets','prop:ch03-ks-explicit-primitive-compression'],'The exposed root comparison concerns the saturation and form statements and their stipulated transport consequences; it is not a new strict blind derivation.')
 put('POST14-ks-controls','thm:ch03-ks-full-saturation',sat,'The exact finite controls bind to the saturation/form and associated finite mechanisms only as controls. They do not prove all-dimensional representation statements; the root used the same program.')
 geo=[x['printed_label'] for x in table('records/CH03_POST_CP14_DELTA_FORMAL_ENVIRONMENTS.tsv') if 'geometric' in x['source_file'] and x['printed_label']!='not separately labelled']
 for s in ['POST14-geometry','POST14-geometry-root']:
  put(s,'prop:ch03-ks-geometric-cover',geo,'The six geometric declarations are the exact addendum scope: cover equivalence, constancy, Hilbert-Baire, generic group, global primitive realization and prescribed targets. The very-general actual-cycle premise and exposed chronology are retained.')
 atoms=j('records/CH03_POST14_KNOWN_MATCHES_RECEIPT.json')['assembly_annex']
 ksrecords={'records/CH03_BLIND_KS_PRIMARY_IMPORTS.json','records/CH03_BLIND_KS_CLIFFORD_PRIMARY_LOCATORS.json','records/CH03_KS_ADDITIONAL_ROOT_PRIMARY_READINGS.json'}
 kslabs=list(dict.fromkeys(l for a in atoms if set(a['primary_receipt_paths'].split(';'))&ksrecords for l in a['intended_actual_target_labels'] if l in aux))
 put('POST14-ks-primary','thm:ch03-ks-full-saturation',kslabs,'The Clifford/Zarhin/Rizov/Varesco receipt import is attached to the exact printed uses of those prerequisites. Exercises, similarity-only scope and full-module restrictions remain unchanged; no new reading is claimed.')
 put('POST14-trace','prop:ch03-balanced-trace-counterexample',[],'The already printed primary label is retained for the bounded quintic balanced-trace counterexample; pg=4 and the no-pg=0-counterexample limit remain explicit.')
 put('POST14-positivity','prop:ch03-ks-geometric-cover',[],'The exact Demailly norm/volume/closedness deduction is the holomorphic-positivity step of the cover equivalence. The finite controls and absence of a general Hodge–Riemann attribution are retained.')
 put('POST14-marked-output','lem:ch03-surface-marked-recursion',['prop:ch03-surface-chow-universality'],'The separate local marked recursion and two-output formal consequence are the checked interfaces; general output maps, arbitrary bundles and global coefficient nonvanishing remain outside this event.')
 local8=['lem:ch03-surface-arrow','lem:ch03-surface-trace-surjectivity','prop:ch03-surface-quot-theory','lem:ch03-surface-fixed-map','lem:ch03-surface-rank-one-family','lem:ch03-surface-point-obstruction','lem:ch03-surface-relative-pullback','lem:ch03-surface-low-excess']
 put('POST14-obstruction',local8[0],local8[1:],'The actual determinant/fixed/relative obstruction morphisms and arbitrary-base rank-one factorization bind to these eight local declarations, under the finite-presentation/base-flat hypotheses; no global surface proof is claimed.')
 put('POST14-family-methods','lem:ch03-surface-arrow',['lem:ch03-surface-rank-one-family','lem:ch03-surface-point-obstruction'],'The three inserted proof-method paragraphs concern the actual-family determinant differential and rank-one/codimension-two extension: loop/supertrace, cofactor/homotopy and shifted-perfect-dual Ext methods. No new formal theorem or strict global success is inferred.')
 for s in ['POST14-global-precomparison','POST14-global-exposed','POST14-second-unsuccessful','POST14-third-unsuccessful']:
  put(s,global4[0],[global4[1]],'This event concerns the two global degree/Albanese targets. Both printed proposals remain OPEN; the exact incomplete/unsuccessful or exposed status, snapshot and exclusions in the original event are preserved verbatim.')
 third=local8+['lem:ch03-surface-canonical-sign','prop:ch03-surface-auxiliary-fiber','lem:ch03-surface-nested','lem:ch03-surface-marked-recursion','prop:ch03-surface-chow-universality']
 put('POST14-third-exposed',third[0],third[1:],'The original author confirmed these thirteen local anchors for the four-interface exposed audit of7482bff8 only. They are conditional audit scope, not thirteen new acceptance events. External middle calculation, newer family text and final motive consequences remain excluded; the strict failure is unchanged.')
 annex=j('records/CH03_INDEX_TRANSFER_METHODS_EXPOSED_REVIEW_2026-12-05_RECEIPT.json')
 annlabs=list(dict.fromkeys(l for key in ['INDEX_row_findings','TRANSFER_row_findings'] for r in annex[key] for l in r['labels'] if l in aux))
 put('POST14-annex-review','ch:chow-relations',annlabs,'The139 INDEX/72 TRANSFER/35 METHODS review is chapter-level documentary scope/identity/exposure review. Additional labels are the exact available current destinations listed in its INDEX/TRANSFER findings; they are not newly proved by this review. Eight truncated source tails remain unavailable.')
 alllabs=list(dict.fromkeys(l for a in atoms for l in a['intended_actual_target_labels'] if l in aux))
 put('POST14-known-receipt-index','thm:ch03-ks-full-saturation',alllabs,'The atom index imports already recorded bounded-source openings and corrected/challenged assertions at their printed uses. This is documentary source matching, not a fresh primary reading or proof of the receiving result.')
 put('POST14-pending-placement',global4[0],surface19[1:],'This placement/proof-preservation event concerns all nineteen declarations in the printed proposed argument: four OPEN global proposals and fifteen separate local scopes. Source integration is not theorem or chapter admission.')
 assert set(choices)=={e['event_id'] for e in ev},(set(e['event_id'] for e in ev)-set(choices),set(choices)-set(e['event_id'] for e in ev))
 newevents=[];mapping=[]
 for order,e in enumerate(ev,1):
  c=choices[e['event_id']];n=dict(e);n['statement_id']=c['primary'];n['who']=e['who']+'; TOME_II_B'
  binding=' Current printed binding (documentary only): primary '+c['primary']+'. Additional scoped labels: '+('; '.join(c['additional']) or 'none')+'. Original recorded scope identifier: '+e['statement_id']+'. These anchors identify the preserved event scope; no new check or broader acceptance is asserted.'
  if 'unintegrated' in e['outcome']:
   binding+=' The unintegrated/unadmitted wording above records the earlier snapshot; the proposed surface argument is now printed with four explicit OPEN global statements.'
  n['outcome']=e['outcome']+binding
  try:beforeprov=json.loads(e['provenance'])
  except ValueError:beforeprov={'original_provenance_raw':e['provenance']}
  if not isinstance(beforeprov,dict):beforeprov={'original_provenance_raw':e['provenance'],'original_parsed_provenance':beforeprov}
  afterprov=copy.deepcopy(beforeprov);afterprov['printed_binding_v2']={'old_statement_id':e['statement_id'],'primary_label':c['primary'],'additional_scoped_labels':c['additional'],'rationale':c['rationale'],'new_check':False,'original_actor_settings_and_exposure_preserved':True,'scope_is_historical_where_receipt_is_historical':True}
  n['provenance']=canon(afterprov)
  assert all(n[k]==e[k] for k in e if k not in {'statement_id','who','outcome','provenance'})
  assert n['who'].startswith(e['who']) and n['outcome'].startswith(e['outcome'])
  assert all(afterprov[k]==v for k,v in beforeprov.items())
  newevents.append(n)
  mapping.append({'event_order':order,'event_id':e['event_id'],'old_statement_id':e['statement_id'],'new_primary_printed_label':c['primary'],'additional_scoped_labels':';'.join(c['additional']),'primary_theorem_number':aux[c['primary']][0],'primary_page':aux[c['primary']][1],'rationale':c['rationale'],'old_who':e['who'],'new_who':n['who'],'old_outcome':e['outcome'],'new_outcome':n['outcome'],'original_record_json':canon(e),'v2_record_json':canon(n),'unchanged_evidence_record':e['record'],'new_mathematical_check':'false'})
 am=[json.loads(l) for l in (ROOT/old['payloads']['amendments']['path']).read_text().splitlines()];original_am=copy.deepcopy(am)
 ideaids={'IDEA-09c4e6ec96fbf215','IDEA-d5c118d9dd2fea4f'};ideadelta=[]
 for x in am:
  if x['row_id'] not in ideaids:continue
  before={**x['before_record'],**x['set']};assert before['printed_label']=='prop:ch03-quot-middle-six-twelve'
  status='Mixed scope: the stipulated local6/12 coefficient calculation is proved at its exact conditional hypotheses. The full proposed global argument is printed under thm:ch03-surface-integral-degree, cor:ch03-surface-pg-zero-albanese, thm:ch03-surface-chow-relation and cor:ch03-surface-tate-consequences; all four global conclusions remain OPEN in this tome because no successful strict independent statement-only main-theorem reproof has been achieved. The general pg=0 motive branch and the additional q=0 Tate/power/Hilbert branch retain their distinct hypotheses.'
  reason='Source IDEA occurrence '+before['source_id']+': '+before['statement'].replace('\n',' ')+' Current mathematical disposition: '+status+' Primary printed label remains prop:ch03-quot-middle-six-twelve. All four displayed global labels are secondary destinations for their proposed clauses. Earlier unintegrated wording in frozen proposals/check provenance is retained as historical snapshot evidence, not current placement. No source statement, recorded check, ownership annotation or new mathematical scope is changed.'
  for field,val in [('status',status),('reason',reason)]:
   x['set'][field]=val;ideadelta.append({'row_id':x['row_id'],'field':field,'v1_proposed_value':before[field],'v2_proposed_value':val,'primary_printed_label_preserved':before['printed_label'],'secondary_labels':';'.join(global4),'authorization':'Root explicit V2 request2026-12-05; status/reason only, no new mathematical scope or check'})
 assert len(ideadelta)==4
 for b,a in zip(original_am,am):
  assert b['row_id']==a['row_id']
  if b['row_id'] not in ideaids:assert b==a
  else:
   assert all(b[k]==a[k] for k in b if k!='set')
   assert {k for k in set(b['set'])|set(a['set']) if b['set'].get(k)!=a['set'].get(k)}=={'status','reason'}
 invraw=(ROOT/'INVENTORY.tsv').read_bytes();fs,ir,ih,ic=rawrows(invraw);amap={x['row_id']:x for x in am}
 invnew=ih+b''.join(enc({**x,**amap[x['row_id']]['set']},fs) if x['row_id'] in amap else c for x,c in zip(ir,ic))
 nr=table(old['payloads']['new_rows']['path']);invnew+=b''.join(enc(x,fs) for x in nr)
 ef=next(csv.reader(io.StringIO((ROOT/'CHECK_EVENTS.tsv').read_text()),delimiter='\t'))
 evnew=(ROOT/'CHECK_EVENTS.tsv').read_bytes()+b''.join(enc(x,ef) for x in newevents)
 future=[{**x,**amap[x['row_id']]['set']} if x['row_id'] in amap else x for x in ir]+nr
 counts=collections.Counter(x['reason'].strip() for x in future);assert max(counts.values())<=3
 writes={};payload={}
 def write(kind,ext,b):
  p=out/(P+kind+'_V2.'+ext);assert not p.exists();writes[p]=b
  return {'path':str(p.relative_to(ROOT)) if ROOT in p.parents else str(p),'sha256':sha(b)}
 payload['amendments']=write('AMENDMENTS','jsonl',''.join(canon(x)+'\n' for x in am).encode())
 payload['new_rows']=write('NEW_ROWS','tsv',(ROOT/old['payloads']['new_rows']['path']).read_bytes())
 payload['new_events']=write('NEW_EVENTS','tsv',tsv(newevents,list(ev[0])))
 payload['library_links']=write('LIBRARY_LINKS','tsv',(ROOT/old['payloads']['library_links']['path']).read_bytes())
 mp=write('EVENT_BINDINGS','tsv',tsv(mapping));ip=write('IDEA_STATUS_CORRECTIONS','tsv',tsv(ideadelta))
 manifest=copy.deepcopy(old);manifest.update(created_utc=datetime.now(timezone.utc).isoformat(),version='V2; V1 explicitly blocked and preserved',supersedes_for_application_only={'manifest':oldpath,'sha256':sha((ROOT/oldpath).read_bytes()),'v1_unchanged':True},payloads=payload,preparation_program='code/prepare_ch03_scoped_packet_v2.py',preparation_program_sha256=sha(Path(__file__).read_bytes()),event_binding_review={'mapping_annex':mp,'144_primary_labels_in_current_aux':True,'all_who_include_tome':True,'original_actors_models_efforts_exposures_preserved':True,'evidence_records_and_event_ids_unchanged':True,'new_check':False},additional_idea_status_corrections=ip,application_performed=False,chapter_admission_performed=False)
 manifest['expected_after_hashes']['INVENTORY.tsv']=sha(invnew);manifest['expected_after_hashes']['CHECK_EVENTS.tsv']=sha(evnew)
 manifest['counts'].update(v2_event_bindings=144,current_metadata_field_corrections=186,current_metadata_rows_refined=99,v2_idea_status_fields=4,max_reason_reuse=max(counts.values()))
 manifest['supporting_annexes'].update({mp['path']:mp['sha256'],ip['path']:ip['sha256']})
 rootmeta='records/CH03_ROOT_APPLICATION_METADATA_REVIEW.json';manifest['root_mathematical_review_receipts'][rootmeta]=sha((ROOT/rootmeta).read_bytes())
 if ROOT in out.parents:
  assert ns.event_review,'Final V2 packet requires the bounded event-mapping review receipt'
  rp=ROOT/ns.event_review;rt=rp.read_text()
  assert mp['sha256'] in rt and payload['new_events']['sha256'] in rt,'review must pin these exact mapping/event bytes'
  manifest['event_semantic_review']={'path':ns.event_review,'sha256':sha(rp.read_bytes()),'scope':'Read-only bounded source/evidence and144-row event-binding review; no new primary opening, mathematical proof or human review inferred.'}
 manifest['v1_metadata_reuse']='The182 accepted V1 corrections and all other current inventory/addition fields are unchanged except the two expressly authorized IDEA status/reason pairs, shown in their separate four-field V2 annex.'
 manifest['safe_apply_program_sha256']=sha((ROOT/manifest['safe_apply_program']).read_bytes());assert manifest['safe_apply_program_sha256']=='1465181794620b9e8959cf66ed91b2c7dcc5124e7189d6c5334fa4f611e52de9'
 write('MANIFEST','json',(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode())
 assert all(sha((ROOT/n).read_bytes())==h for n,h in preserved.items())
 assert all(sha((ROOT/n).read_bytes())==h for n,h in v1files.items())
 assert all(sha((ROOT/n).read_bytes())==h for n,h in old['protected_source_hashes'].items())
 out.mkdir(parents=True,exist_ok=True)
 for p,b in writes.items():
  with p.open('xb') as f:f.write(b)
 print(json.dumps({'manifest':str(out/(P+'MANIFEST_V2.json')),'manifest_sha256':sha(writes[out/(P+'MANIFEST_V2.json')]),'mapping':mp,'idea_corrections':ip,'counts':manifest['counts'],'master_changes':0,'v1_unchanged':True},indent=2))
if __name__=='__main__':main()
