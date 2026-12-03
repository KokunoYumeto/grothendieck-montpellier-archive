#!/usr/bin/env python3
"""Apply documented edition-scope selections to a diplomatic page.

The decisions and evidence live in reports/PAGE_DISPOSITIONS.tsv and
reports/page_projections.json. This code is generic: it selects/omits only spans
specified by those metadata and never infers authorship. Whole-page exclusions
are handled by the book builder. The input transcript and its markup audit
remain intact. This projection may be applied to normalized markup before the
edition macros are expanded. Unexpected structure raises an error.
"""
from pathlib import Path
import hashlib,json,re
DATA=Path(__file__).resolve().parents[1]/'reports/page_projections.json'

def group_end(text,start):
 if text[start]!='{':raise ValueError('Expected opening group')
 depth=1;pos=start+1
 while pos<len(text):
  if text[pos]=='\\':pos+=2;continue
  if text[pos]=='{':depth+=1
  elif text[pos]=='}':
   depth-=1
   if not depth:return pos+1
  pos+=1
 raise ValueError('Unbalanced selected group')

def selected_macros(text,names):
 pattern=re.compile(r'\\(?:'+'|'.join(map(re.escape,names))+r')(?![A-Za-z])\s*\{')
 spans=[]
 for m in pattern.finditer(text):
  if spans and m.start()<spans[-1][1]:continue
  spans.append((m.start(),group_end(text,m.end()-1)))
 return spans

def project_page(page,lang,text,metadata=None):
 """Return the selected manuscript content; raise on unrecognized structure.

`lang` accepts FR/fr or EN/en. Metadata may be a loaded dict or path. The default
is the delivery's own JSON. Other pages are returned byte-for-byte unchanged.
"""
 if metadata is None:metadata=json.loads(DATA.read_text())
 elif isinstance(metadata,(str,Path)):metadata=json.loads(Path(metadata).read_text())
 if page not in metadata:return text
 lang=lang.lower();d=metadata[page][lang];method=d['method']
 if method=='identity':
  result=text
 elif method=='select_macros':
  spans=selected_macros(text,d['preserve_macros'])
  if len(spans)!=d['expected_selected_spans']:
   raise ValueError(f'{page}/{lang}: selection spans {len(spans)} != expected {d["expected_selected_spans"]}')
  result='\n'.join(text[a:b] for a,b in spans)+'\n'
 elif method=='body_after':
  m=re.search(d['body_start_pattern'],text)
  if not m:raise ValueError(f'{page}/{lang}: body-start marker missing')
  spans=selected_macros(text[:m.start()],d['prefix_macros'])
  if len(spans)!=d['expected_prefix_spans']:raise ValueError(f'{page}/{lang}: prefix-mark mismatch')
  result='\n'.join(text[a:b] for a,b in spans)+'\n'+text[m.start():]
 elif method=='omit_block':
  p=re.compile(d['omit_pattern'],re.S)
  if len(list(p.finditer(text)))!=1:raise ValueError(f'{page}/{lang}: printer imprint block not identified exactly once')
  result=p.sub('',text,count=1)
 else:raise ValueError('Unknown projection method: '+method)
 # A supplied comment can explicitly identify a complete graphical
 # cancellation. The diplomatic source stays intact; this generated marker
 # is consumed by mark_projection before TeX and preserves stable child IDs.
 for block in d.get('full_only_blocks',[]):
  marker=block['source_comment']
  if result.count(marker)!=1:raise ValueError(f'{page}/{lang}: explicit cancellation comment not unique')
  after_comment=result.index(marker)+len(marker)
  start=result.find(block['opening'],after_comment)
  if start<0 or result[after_comment:start].strip():raise ValueError(f'{page}/{lang}: graphical cancellation opening not adjacent to supplied comment')
  end=result.find(block['closing'],start)
  if end<0:raise ValueError(f'{page}/{lang}: graphical cancellation closing missing')
  end+=len(block['closing'])
  payload=result[start:end]
  if payload.count(block['identity_token'])!=block['expected_identity_token_count']:raise ValueError(f'{page}/{lang}: graphical cancellation identity mismatch')
  result=result[:start]+r'\ArchiveFullBlock{'+payload+'}'+result[end:]
 # An exact canceled prose stanza may leave line-break glue in reading form.
 # This is a presentation guard, not a scope omission: preserve its literal
 # payload in full form and require the same conservative inklessness proof
 # used by the shared display guard before omitting its reading-only glue.
 for block in d.get('canceled_prose_blocks',[]):
  from reading_layout import entirely_canceled
  payload=block['payload']
  if hashlib.sha256(payload.encode()).hexdigest()!=block['sha256']:
   raise ValueError(f'{page}/{lang}: canceled prose payload hash mismatch')
  if result.count(payload)!=1 or not entirely_canceled(payload):
   raise ValueError(f'{page}/{lang}: canceled prose is not unique and entirely canceled')
  result=result.replace(payload,r'\ArchiveFullBlock{'+payload+'}',1)
 return result
