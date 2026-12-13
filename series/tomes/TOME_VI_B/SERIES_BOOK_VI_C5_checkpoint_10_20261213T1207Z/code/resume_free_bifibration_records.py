"""Resume records after the initial inventory writer rejected the title key.

The first attempt had written every original row and no new row; source and
bibliography changes had already succeeded. Do not repeat those mutations.
"""
from pathlib import Path
import csv, datetime, hashlib, json, re, shutil
b = Path(__file__).resolve().parents[1]
script = (b/'code/integrate_free_bifibration.py').read_text()
head = script[:script.index("assert not (b/'chapters/free_bifibration.tex').exists()")]
exec(head, globals())
s = (b/'chapters/free_bifibration.tex').read_text()
assert len(table(b/'INVENTORY.tsv')) == 4772
assert not any(r['source_id']=='prop:free-bifibration-localization' for r in table(b/'INVENTORY.tsv'))
exec(script[script.index('pat = re.compile'):], globals())
receipt = {'at_utc':now, 'initial_error':'The new record used title instead of source_title; csv rejected the first new row.',
           'scope':'All4772 preceding rows were intact; source files and bibliography had been written successfully.',
           'repair':'Corrected the key, made the writer atomic, resumed only the records stage without duplicate source mutations.',
           'inventory_rows':len(table(b/'INVENTORY.tsv')), 'status_loss':False}
(b/'records/FREE_BIFIBRATION_RECORD_RESUME.json').write_text(json.dumps(receipt,indent=2)+'\n')
