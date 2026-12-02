#!/usr/bin/env python3
"""Carry visual evidence forward only for byte-identical rendered page images.

Changed pages still require actual visual inspection and record_root_visual.py.
The report distinguishes newly viewed final pages from identical earlier images.
"""
import argparse,hashlib,json
from pathlib import Path
O=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('editions',nargs='+');a=p.parse_args()
oldreport=json.loads((O/'reports/VISUAL_REVIEW_ROOT_AR10_BEFORE_ANNOTATION_SPACING.json').read_text())
reportfile=O/'reports/VISUAL_REVIEW_FINAL_root.json';report=json.loads(reportfile.read_text())
for edition in a.editions:
 old=next(r for r in oldreport['reviews'] if r['edition']==edition)
 prior=json.loads((O/'reports/visual_history'/(edition+'_before_annotation_spacing.json')).read_text())
 plan=json.loads((O/'reports/visual_plan'/(edition+'.json')).read_text())
 assert plan['pdf_sha256']==sha(O/(edition+'.pdf'))
 assert prior['pdf_sha256']==old['pdf_sha256']
 viewed=set(old['pages_looked_at']);lookup={x['physical_page']:x for x in prior['pages']}
 unchanged=[];changed=[];proof=[]
 for row in plan['pages']:
  n=row['physical_page'];nowsha=sha(O/row['render']);assert nowsha==row['render_sha256']
  previous=lookup.get(n)
  if previous and n in viewed and previous['render_sha256']==nowsha and sha(O/previous['render'])==nowsha:
   unchanged.append(n);proof.append({'physical_page':n,'sha256':nowsha,'prior_render':previous['render'],'final_render':row['render']})
  else:changed.append(n)
 existing=next((x for x in report['reviews'] if x['edition']==edition and x['pdf_sha256']==plan['pdf_sha256']),None)
 if existing:raise SystemExit('Existing final review: do not overwrite '+edition)
 entry={'edition':edition,'pdf_sha256':plan['pdf_sha256'],'physical_pages':plan['physical_pages'],'contact_sheets_viewed':[],'pages_looked_at':[],'full_size_pages_viewed':[],
        'raster_identical_to_previously_viewed_pages':unchanged,'raster_identity_evidence':proof,'prior_pdf_sha256':old['pdf_sha256'],'prior_visual_report':'reports/VISUAL_REVIEW_ROOT_AR10_BEFORE_ANNOTATION_SPACING.json','changed_pages_requiring_review':changed,
        'findings':['Final raster images for the listed unchanged pages are byte-identical to images actually viewed during the prior review. Changed pages require separate final-image inspection.'],'review_status':'in progress'}
 report['reviews'].append(entry);print(edition,'identical',len(unchanged),'new review needed',changed)
reportfile.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
