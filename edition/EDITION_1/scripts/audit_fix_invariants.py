#!/usr/bin/env python3
"""Inventory lexical invariants of exact FIXES rows without judging mathematics.

Counts do not establish equivalence of readings, nesting, or diagram geometry.
All exceptions are retained for independent review, rather than auto-approved.
"""
from pathlib import Path
import argparse,csv,hashlib,json,re
p=argparse.ArgumentParser();p.add_argument('--fixes',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
a.output.mkdir(parents=True,exist_ok=True)
data=a.fixes.read_bytes();rows=list(csv.DictReader(data.decode().splitlines(keepends=True),delimiter='\t'))
protected='unsure illegible deleted inserted handwritten hand xout overtyped margin scanpage mspage cotefile'.split()
counts=[];symbols=[];numbers=[]
for ordinal,r in enumerate(rows,1):
 for name in protected:
  old=len(re.findall(r'\\'+name+r'(?![A-Za-z])',r['before']));new=len(re.findall(r'\\'+name+r'(?![A-Za-z])',r['after']))
  if old!=new:counts.append({'data_row':ordinal,'file':r['file'],'line':r['line'],'macro':name,'before_count':old,'after_count':new})
 for symbol in '|_^\' ?<>'.replace(' ',''):
  old=r['before'].count(symbol);new=r['after'].count(symbol)
  if old!=new:symbols.append({'data_row':ordinal,'file':r['file'],'line':r['line'],'symbol':symbol,'before_count':old,'after_count':new})
 old=re.findall(r'\d+',r['before']);new=re.findall(r'\d+',r['after'])
 if old!=new:numbers.append({'data_row':ordinal,'file':r['file'],'line':r['line'],'before_numbers':old,'after_numbers':new,'why':r['why']})
report={'scope':'Lexical inventory only; no scan reading, geometry validation or mathematical proof check.','fixes_sha256':hashlib.sha256(data).hexdigest(),'data_rows':len(rows),'protected_macros':protected,'protected_count_exceptions':counts,'selected_character_count_exceptions':symbols,'numeric_sequence_exceptions':numbers}
(a.output/'FIXES_INVARIANTS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows':len(rows),'protected_count_exceptions':len(counts),'selected_character_count_exceptions':len(symbols),'numeric_sequence_exceptions':len(numbers)}))
