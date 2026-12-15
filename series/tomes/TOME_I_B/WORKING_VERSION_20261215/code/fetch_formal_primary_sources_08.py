#!/usr/bin/env python3
"""Acquire Roe Goodman's original course notes on finite Fourier transforms."""
from pathlib import Path
import importlib.util, json
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('formal_acquisition',here/'fetch_formal_primary_sources_01.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
out=here.parent/'records/FORMAL_PRIMARY_ACQUISITION_08.json'
if out.exists():raise SystemExit('Receipt already exists.')
r=module.fetch(('GOODMAN2015','https://sites.math.rutgers.edu/~yzhuang/rci/math/fftnotes.pdf'))
out.write_text(json.dumps({'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B','sources':[r]},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:r.get(k) for k in ('source_id','status','pages','sha256','error')},indent=2))
