#!/usr/bin/env python3
"""Acquire two primary references used by the frozen independent proof."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import importlib.util, json
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('formal_acquisition',here/'fetch_formal_primary_sources_01.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
out=here.parent/'records/FORMAL_PRIMARY_ACQUISITION_06.json'
if out.exists():raise SystemExit('Receipt already exists.')
sources=[('MILLER2001','https://math.mit.edu/~hrm/papers/cobordism.pdf'),
         ('HAZEWINKEL2008','https://arxiv.org/pdf/0804.3888')]
with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(module.fetch,sources))
out.write_text(json.dumps({'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B','sources':results},ensure_ascii=False,indent=2)+'\n')
print(json.dumps([{k:r.get(k) for k in ('source_id','status','pages','sha256','error')} for r in results],indent=2))
