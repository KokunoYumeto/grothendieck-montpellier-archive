#!/usr/bin/env python3
"""Acquire Lau's 2009 primary text for the explicit all-prime duality route."""
from pathlib import Path
import importlib.util, json
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('formal_acquisition',here/'fetch_formal_primary_sources_01.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
out=here.parent/'records/FORMAL_PRIMARY_ACQUISITION_07.json'
if out.exists():raise SystemExit('Receipt already exists.')
r=module.fetch(('LAU2009','https://www.numdam.org/article/ASENS_2009_4_42_2_241_0.pdf'))
out.write_text(json.dumps({'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B','sources':[r]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:r.get(k) for k in ('source_id','status','pages','sha256','error')},indent=2))
