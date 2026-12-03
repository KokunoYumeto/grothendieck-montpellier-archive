#!/usr/bin/env python3
"""Create the glyph oracle style by one explicit reversible strike-only edit."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--report',type=Path,required=True);a=p.parse_args()
text=a.source.read_text();suffix='\\makeatother\n\\endinput\n';insertion='\\let\\ARCH@strike\\relax\n'
assert text.endswith(suffix) and insertion not in text
control=text[:-len(suffix)]+insertion+suffix
assert control.replace(insertion,'',1)==text
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(control)
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
j={'production_style':str(a.source),'production_style_sha256':sha(text),'control_style':str(a.output),'control_style_sha256':sha(control),'exact_inserted_line':insertion.rstrip(),'inverse_recovers_production_bytes':True,'meaning':'Only cancellation leader drawing is disabled. All full source text, alternatives, insertions, diagrams, positioning, math shielding, and other underline types remain unchanged.'}
a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(json.dumps(j,indent=2)+'\n');print(json.dumps(j))
