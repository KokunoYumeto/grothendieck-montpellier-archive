#!/usr/bin/env python3
"""Verify a reviewed C4 candidate pair, merge its complete map, and promote.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B.
"""
import argparse,csv,datetime,difflib,hashlib,importlib.util,json,shutil
from pathlib import Path
B=Path(__file__).resolve().parents[1];ROOT=B.parent
ATTR='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C4; Tome VI.B'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def tab(p):
 with p.open(newline='') as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('production',type=int);a=ap.parse_args();D=B/'records'/f'C4_PRODUCTION{a.production:02d}'
 assert not (D/'PROMOTION.json').exists(),'Never overwrite a promotion.'
 ready=json.loads((D/'PROMOTION_READY.json').read_text());q=json.loads((D/'QUALITY_GATE.json').read_text());v=json.loads((D/'VISUAL_REVIEW.json').read_text());f=json.loads((D/'FROZEN.json').read_text());m=json.loads((D/'LIBRARY_LINKS_FULL_REFRESH_RECEIPT.json').read_text())
 assert ready['status']=='PROMOTION_READY' and ready['quality_gate_sha256']==sha(D/'QUALITY_GATE.json')
 for key in ['quality_gate_pass','library_mapping_pass','label_page_consistency_pass','actual_visual_review_complete']:assert q[key],key
 assert v['complete'] and q['visual_review_sha256']==ready['actual_visual_review_sha256']==sha(D/'VISUAL_REVIEW.json')
 assert ready['frozen_manifest_sha256']==q['frozen_manifest_sha256']==m['frozen_manifest_sha256']==sha(D/'FROZEN.json')
 assert ready['complete_library_refresh_receipt_sha256']==sha(D/'LIBRARY_LINKS_FULL_REFRESH_RECEIPT.json')
 assert ready['complete_library_refresh_sha256']==sha(D/'LIBRARY_LINKS_FULL_REFRESH.tsv')
 assert m['required_subset_matches'] and not any(m[k] for k in ['missing_labels','cross_edition_number_anomalies','absent_pdf_page_labels'])
 assert all(sha(D/p)==h for p,h in m['outputs'].items())
 spec=importlib.util.spec_from_file_location('reviewed_production',D/'production.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 live={str(p.relative_to(B)):sha(p) for p in mod.core_files()}
 changes=[{'path':p,'frozen':f['files'].get(p),'live':live.get(p)} for p in sorted(set(live)|set(f['files'])) if live.get(p)!=f['files'].get(p)]
 typeset=[x for x in changes if Path(x['path']).suffix.lower() in {'.tex','.bib','.sty','.png','.pdf','.jpg','.jpeg'}];assert not typeset,typeset
 fields,old=tab(B/'LIBRARY_LINKS.tsv');nf,new=tab(D/'LIBRARY_LINKS_FULL_REFRESH.tsv');assert nf==fields and len(old)==len(new)==m['rows']
 assert sha(B/'LIBRARY_LINKS.tsv')==m['live_map_sha256_at_check']
 assert len({x['eid'] for x in old})==len(old)
 for x,y in zip(old,new):
  assert all(x[k]==y[k] for k in fields if k not in ['theorem_number','page'])
  assert y['theorem_number'] and y['page']
 newchanges=[(x,y) for x,y in zip(old,new) if x!=y];assert len(newchanges)==m['changed_rows']
 pdfs={};copies=[]
 for stem in ['TOME','TOME_WITH_HIS_TEXT']:
  item=ready['pdfs'][stem];p=Path(item['absolute_path']);assert p.resolve()==(D/q['pdfs'][stem]['path']).resolve()
  assert sha(p)==item['sha256']==q['pdfs'][stem]['sha256']==v['pdfs'][stem]
  pdfs[stem]={'prior_sha256':sha(B/(stem+'.pdf')),'sha256':sha(p),'bytes':p.stat().st_size,'pages':item['pages']}
  for ext in ['.pdf','.log','.aux','.toc','.out','.bbl','.blg','.fls','.fdb_latexmk']:
   source=p.with_suffix(ext)
   if source.exists():copies.append((source,B/(stem+ext)))
 rec=D/'ROOT_PROMOTION';rec.mkdir();shutil.copyfile(B/'LIBRARY_LINKS.tsv',rec/'LIBRARY_LINKS_before.tsv')
 pre={'attribution':ATTR,'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','rows':len(new),'changed_rows':len(newchanges),'full_current_source_match':not changes,'typesetting_inputs_match':True,'non_typesetting_changes':changes,'exact_url_scope':m['exact_library_url_scope'],'quality_gate_sha256':sha(D/'QUALITY_GATE.json'),'ready_sha256':sha(D/'PROMOTION_READY.json'),'pdfs':pdfs}
 (rec/'PREFLIGHT.json').write_text(json.dumps(pre,indent=2)+'\n')
 before=(B/'LIBRARY_LINKS.tsv').read_text();after=(D/'LIBRARY_LINKS_FULL_REFRESH.tsv').read_text();(rec/'LIBRARY_LINKS.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='LIBRARY_LINKS.tsv before',tofile='LIBRARY_LINKS.tsv after')))
 # Prepare every output before replacing any accepted root output.
 staged=[]
 for source,dest in copies:
  temp=dest.with_name(dest.name+'.promotion-new');assert not temp.exists();shutil.copyfile(source,temp);assert sha(temp)==sha(source);staged.append((source,dest,temp))
 for source,dest,temp in staged:temp.replace(dest)
 (B/'LIBRARY_LINKS.tsv').write_text(after)
 now=datetime.datetime.now(datetime.timezone.utc).isoformat();live_after={str(p.relative_to(B)):sha(p) for p in mod.core_files()};post=[p for p in sorted(set(live_after)|set(f['files'])) if live_after.get(p)!=f['files'].get(p)]
 assert not [p for p in post if Path(p).suffix.lower() in {'.tex','.bib','.sty','.png','.pdf','.jpg','.jpeg'}]
 receipt={'attribution':ATTR,'at_utc':now,'accepted':True,'quality_gate_sha256':sha(D/'QUALITY_GATE.json'),'promotion_ready_sha256':sha(D/'PROMOTION_READY.json'),'frozen_manifest_sha256':sha(D/'FROZEN.json'),'frozen_files':len(f['files']),'pre_promotion_full_source_match':not changes,'post_promotion_full_source_match':not post,'post_promotion_non_typesetting_changes':post,'matches_current_typesetting_inputs':True,'library_refresh_rows':len(new),'library_changed_rows':len(newchanges),'library_before_sha256':sha(rec/'LIBRARY_LINKS_before.tsv'),'library_after_sha256':sha(B/'LIBRARY_LINKS.tsv'),'library_root_preflight_sha256':sha(rec/'PREFLIGHT.json'),'exact_url_scope':m['exact_library_url_scope'],'pdfs':pdfs,'copied_outputs':[{'path':str(dest.relative_to(B)),'sha256':sha(dest),'source':str(source.relative_to(B))} for source,dest in copies],'qualification':'Both matching root PDFs and typesetting inputs accepted after complete actual visual review and existing gates. Non-typesetting metadata differences remain explicit; exact URL scope is not a fresh whole-book URL audit.'}
 (D/'PROMOTION.json').write_text(json.dumps(receipt,indent=2)+'\n')
 statepath=ROOT/'CONTINUATION_STATE.json';s=json.loads(statepath.read_text());s.update(accepted_pdf_pair=D.name,accepted_pdf_pair_matches_current_source=not post,accepted_pdf_pair_matches_current_typesetting_inputs=True,accepted_pdf_pair_promoted_at_utc=now);statepath.write_text(json.dumps(s,indent=2)+'\n')
 print(json.dumps({'at_utc':now,'accepted':True,'production':D.name,'pdfs':pdfs,'library_rows':len(new),'library_changed_rows':len(newchanges),'typesetting_inputs_match':True,'non_typesetting_changes':post},indent=2))
if __name__=='__main__':main()
