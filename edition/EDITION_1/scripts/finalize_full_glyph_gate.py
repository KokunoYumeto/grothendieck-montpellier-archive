#!/usr/bin/env python3
"""Bind exact-master, no-strike full-content controls to all delivered full PDFs.

This gate is deliberately stricter than the exploratory counter: no character
addition or deficit is waived. Source/drawing semantics and visibility remain
separate gates; this one detects missing unmarked as well as linked text ink.
"""
from pathlib import Path
import hashlib,json,sys
from compare_pdf_glyphs import compare,write_results
ED=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
comparator_sha256=sha(Path(__file__).with_name('compare_pdf_glyphs.py'))
manifest=json.loads((ED/'reports/full_content_oracle/CONTROL_BUILD_FINAL.json').read_text())
control_spec=json.loads((ED/'reports/full_content_oracle/CONTROL_STYLE_FINAL.json').read_text())
expected_control_style=control_spec['control_style_sha256']
production_style=(ED/'archive.sty').read_bytes()
records=[];errors=[];section_results={'books':[],'samples':[]}
for section in ('books','samples'):
 for control in manifest.get(section,[]):
  sample=section=='samples';key=control['book'];relative=control.get('production_path','books/'+key+'.pdf');pdf=ED/relative;reference=Path(control['pdf']);reference=reference if reference.is_absolute() else ED/reference
  evidence_dir=ED/'reports/full_content_oracle'/('final_sample_comparison' if sample else 'final_comparison');evidence=evidence_dir/(key+'.json')
  item={'pdf':key+'.pdf','pdf_path':relative,'pdf_sha256':sha(pdf),'control_sha256':sha(reference),'pass':False,'added_count':None,'removed_count':None,'evidence':str(evidence.relative_to(ED))}
  failures=[]
  if item['control_sha256']!=control['pdf_sha256']:failures.append('Control PDF hash changed after its build record')
  if pdf.with_suffix('.tex').read_bytes()!=reference.with_suffix('.tex').read_bytes():failures.append('Control and delivered full master bytes differ')
  if sha(reference.with_suffix('.tex'))!=control['master_sha256']:failures.append('Control master changed after its build record')
  if not control.get('auxiliary_files_stable'):failures.append('Control auxiliary files were not settled')
  style=reference.parent/'archive.sty'
  if sha(style)!=expected_control_style:failures.append('Unexpected no-strike control style')
  if style.read_bytes().replace(b'\\let\\ARCH@strike\\relax\n',b'',1)!=production_style:failures.append('Control style is not the exact current production style with only strike drawing disabled')
  result=json.loads(evidence.read_text()) if evidence.exists() else None
  if not result or result['before']['sha256']!=item['control_sha256'] or result['after']['sha256']!=item['pdf_sha256'] or result.get('comparator_sha256')!=comparator_sha256:
   result=compare((reference,pdf,None));result['pdf']=key;result['comparator_sha256']=comparator_sha256;write_results([result],evidence_dir)
  section_results[section].append(result)
  item.update(added_count=result['added'],removed_count=result['removed'],master_sha256=sha(pdf.with_suffix('.tex')),control_style_sha256=sha(style),control_regeneration_path=control['pdf'],control_pdf_is_delivered=False,control_auxiliary_files_stable=True,comparator_sha256=comparator_sha256)
  if result['added'] or result['removed']:failures.append('Full-content character inventory differs from the exact-master no-strike control')
  item['errors']=failures;item['pass']=not failures;records.append(item)
  errors.extend(key+': '+reason for reason in failures)
  print(json.dumps({k:item[k]for k in ('pdf','pass','added_count','removed_count')}),flush=True)
if len(manifest.get('books',[]))!=14 or len(manifest.get('samples',[]))!=2:errors.append('Expected14 full books and2 full sample controls')
if len({r['pdf']for r in records})!=len(records):errors.append('Duplicate release-control identities')
for section,results in section_results.items():
 write_results(results,ED/'reports/full_content_oracle'/('final_sample_comparison' if section=='samples' else 'final_comparison'))
report={'pass':not errors and len(records)==16,'pdfs':records,'errors':errors,'method':'Exact delivered full masters with only cancellation stroke drawing disabled, settled auxiliaries. Whole manuscript-body normalized nonspace glyph multisets include off-canvas text and retain mathematical alphabet distinctions; no additions or removals are waived.','limitations':['An unordered character inventory cannot prove reading order, distinguish two equal characters, or establish drawing/cancellation-stroke fidelity.','Actual ink bounds, source markup inverses, linked-mark coverage, and recorded visual reviews are separate mandatory release gates.'],'control_style_sha256':expected_control_style,'production_style_sha256':sha(ED/'archive.sty'),'comparator_sha256':comparator_sha256}
gate=ED/'reports/FINAL_FULL_GLYPH_GATE.json';temporary=gate.with_suffix('.json.tmp');temporary.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');temporary.replace(gate)
if errors:raise SystemExit(1)
