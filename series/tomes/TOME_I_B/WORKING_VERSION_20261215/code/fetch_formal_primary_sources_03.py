#!/usr/bin/env python3
"""Acquire remaining identified comparison texts; record no reading by download."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('acquire_formal',HERE/'fetch_formal_primary_sources_01.py')
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
OUT=HERE.parent/'records/FORMAL_PRIMARY_ACQUISITION_03.json'
SOURCES=[
 ('BOXALL1986','https://www.numdam.org/article/AIF_1986__36_3_1_0.pdf'),
 ('STRICKLAND2000','https://arxiv.org/pdf/math/0011121'),
 ('HOCHSTER2016','https://dept.math.lsa.umich.edu/~hochster/615W16/615W16.pdf'),
]
if __name__=='__main__':
 if OUT.exists():raise SystemExit('Receipt already exists.')
 with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(module.fetch,SOURCES))
 OUT.write_text(json.dumps({'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_B','sources':results},indent=2,ensure_ascii=False)+'\n')
 print(json.dumps([{'source_id':x['source_id'],'status':x['status'],'pages':x.get('pages'),'sha256':x.get('sha256'),'error':x.get('error')} for x in results],indent=2))
