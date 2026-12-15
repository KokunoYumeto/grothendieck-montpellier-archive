#!/usr/bin/env python3
"""Correct one own author field additively; no old source receipt is edited."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,os
ROOT=Path(__file__).resolve().parents[3]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def b(p):return {'path':str(p.relative_to(ROOT)),'sha256':sha(p),'bytes':p.stat().st_size}
R=ROOT/'SERIES_BOOK_I/TOME_I_B/records'
sources=[]
for number in ['01','02']:
 p=R/f'HUMAN_PICARD_{number}_SOURCE_RECEIPTS.json'
 s=next(x for x in json.loads(p.read_text())['sources'] if x['source_key']=='SGA7VIII')
 sources.append({'base_receipt':b(p),'source_key':'SGA7VIII','field':'full_source','frozen_original_value':s['full_source']})
obj={'packet':'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01','recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'reader':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/deligne_sa12_check_register; effort not exposed by the session',
 'purpose':'Correction of this run’s mistaken bibliographic author attribution, with all old frozen bytes preserved.',
 'corrections':sources,
 'superseding_full_source':'Alexander Grothendieck, SGA 7 I, Exposé VIII, Compléments sur les biextensions. Propriétés générales des biextensions des schémas en groupes, original typed scan.',
 'evidence':{'primary_pdf':b(ROOT/'work/tome_b_picard_provenance/primary/SGA7I_WStein.pdf'),
  'primary_url':'https://wstein.org/sga/sga/pdf/sga7-1.pdf',
  'actual_visual_read_title_pages':[{'pdf_page':223,'printed_page':218,'expose':'VIII','author':'A. Grothendieck'},
                                    {'pdf_page':318,'printed_page':313,'expose':'IX','author':'A. Grothendieck','appendix_author':'M. Raynaud'}],
  'title_images':[b(ROOT/f'work/tome_b_picard_provenance/visual/SGA7I_pdf{n:03d}.png') for n in [223,318]]},
 'application_rule':'Use the superseding author/title field for source key SGA7VIII in both bound packets. Exact Proposition 3.7 locators and earlier actual reading bounds remain unchanged. Exposé IX is also by Grothendieck; only its appendix is credited to Raynaud.',
 'code':b(Path(__file__)),'old_files_modified':0,'tier_changes':0,'central_status_mutations':0,
 'root_approvals':0,'mathematical_verdicts':0,'independent_credits':0,'printed_statements':0}
p=R/'HUMAN_PICARD_SOURCE_AUTHOR_ADDENDUM_01.json'
raw=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
fd=os.open(p,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o444)
with os.fdopen(fd,'wb') as f:f.write(raw)
os.chmod(Path(__file__),0o444)
print(json.dumps(b(p),indent=2))
