#!/usr/bin/env python3
"""Acquire the two identified display references; acquisition is not reading."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import importlib.util,json
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('formal_acquisition',here/'fetch_formal_primary_sources_01.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
out=here.parent/'records/FORMAL_PRIMARY_ACQUISITION_05.json'
if out.exists():raise SystemExit('Receipt already exists.')
sources=[('ZINK2002','https://www.numdam.org/item/AST_2002__278__127_0.pdf'),
         ('LAU2014','https://msp.org/ant/2014/8-9/ant-v8-n9-p04-s.pdf')]
with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(module.fetch,sources))
out.write_text(json.dumps({'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B','sources':results},ensure_ascii=False,indent=2)+'\n')
print(json.dumps([{k:r.get(k) for k in ('source_id','status','pages','sha256','error')} for r in results],indent=2))
