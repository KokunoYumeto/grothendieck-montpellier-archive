#!/usr/bin/env python3
"""Acquire the available 2020 lecture edition; preserve the failed 2016 request."""
from pathlib import Path
import importlib.util, json
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('formal_acquisition',here/'fetch_formal_primary_sources_01.py')
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
out=here.parent/'records/FORMAL_PRIMARY_ACQUISITION_04.json'
if out.exists():
    raise SystemExit('Receipt already exists.')
result=module.fetch(('HOCHSTER2020','https://sites.lsa.umich.edu/hochster/wp-content/uploads/sites/1337/2026/04/615W20.pdf'))
out.write_text(json.dumps({'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B','sources':[result]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:result.get(k) for k in ('source_id','status','pages','sha256','error')},indent=2))
