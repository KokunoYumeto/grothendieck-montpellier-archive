#!/usr/bin/env python3
"""Migrate historical layout audit tables to compact differences and hashes."""
from pathlib import Path
import csv
from build import compact_layout_rows,write_tsv,ROOT
n=0
for p in (ROOT/'validation').glob('LAYOUT_REPAIRS*.tsv'):
 with p.open(newline='') as f:rows=list(csv.reader(f,delimiter='\t'))
 if rows[0][-2:]!=['before','after']:continue
 write_tsv(p,['id','page','language','reason','occurrences','before_sha256','after_sha256','changed_line_hunks'],compact_layout_rows(rows[1:]));n+=1
print('Compacted historical layout tables:',n)
