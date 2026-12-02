#!/usr/bin/env python3
"""Append actual root visual observations, never infer viewing from rendering."""
import argparse,hashlib,json
from pathlib import Path
O=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('edition');p.add_argument('--contacts',nargs='*',type=int,default=[]);p.add_argument('--pages',nargs='*',type=int,default=[]);p.add_argument('--note',required=True);p.add_argument('--complete',action='store_true');a=p.parse_args()
plan=json.loads((O/'reports/visual_plan'/(a.edition+'.json')).read_text());digest=hashlib.sha256((O/(a.edition+'.pdf')).read_bytes()).hexdigest();assert digest==plan['pdf_sha256']
f=O/'reports/VISUAL_REVIEW_FINAL_root.json';report=json.loads(f.read_text()) if f.exists() else {'reviewer':'root','reviews':[]}
r=next((x for x in report['reviews'] if x['edition']==a.edition and x['pdf_sha256']==digest),None)
if not r:
 r={'edition':a.edition,'pdf_sha256':digest,'physical_pages':plan['physical_pages'],'contact_sheets_viewed':[],'pages_looked_at':[],'full_size_pages_viewed':[],'findings':[],'review_status':'in progress'};report['reviews'].append(r)
for i in a.contacts:
 assert 1<=i<=len(plan['contact_sheets']);r['contact_sheets_viewed'].append(i);r['pages_looked_at']+=plan['contact_sheets'][i-1]['physical_pages']
r['pages_looked_at']+=a.pages;r['full_size_pages_viewed']+=a.pages
for k in ['contact_sheets_viewed','pages_looked_at','full_size_pages_viewed']:r[k]=sorted(set(r[k]))
r['findings'].append(a.note)
if a.complete:
 assert {x['physical_page'] for x in plan['pages']}<=set(r['pages_looked_at'])|set(r.get('raster_identical_to_previously_viewed_pages',[]));r['review_status']='complete; no blocking visual defect'
f.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(a.edition,len(r['pages_looked_at']),r['review_status'])
