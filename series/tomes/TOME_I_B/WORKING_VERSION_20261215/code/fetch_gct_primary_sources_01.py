#!/usr/bin/env python3
"""Acquire the exact primary editions used in the GCT gate review."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import importlib.util,json
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('formal_acquisition',here/'fetch_formal_primary_sources_01.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
module.CACHE=Path('/workspace/scratch/318630248380/work/tome_b_gct_primary')
module.CACHE.mkdir(parents=True,exist_ok=True)
out=here.parent/'records/GCT_PRIMARY_ACQUISITION_01.json'
if out.exists():raise SystemExit('Receipt already exists.')
sources=[('BORALEVI2017','https://hochsten.win.tue.nl/pdf/siag-unidetrep.pdf'),
         ('CIM2015','https://arxiv.org/pdf/1509.03944'),
         ('IKENMEYER_MCKAY','https://arxiv.org/pdf/1509.04957')]
with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(module.fetch,sources))
out.write_text(json.dumps({'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B','sources':results},ensure_ascii=False,indent=2)+'\n')
print(json.dumps([{k:r.get(k) for k in ('source_id','status','pages','sha256','error')} for r in results],indent=2))
