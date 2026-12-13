from pathlib import Path
import csv,json,hashlib,datetime
r=Path(__file__).resolve().parents[1];rec=r/'records/C2_INTEGRATION'
rows=[]
def row(label,date,who,typ,out,evidence):
 rows.append(dict(statement_id=label,date=date,who=who,type=typ,outcome=out,evidence=evidence))
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / TOME_I_A; root'
row('theorem-natural-module-weight','2026-12-11T03:20:57.800044+00:00',who,'independent re-proof','proved from exact supplied statement, before inherited proof exposure; stronger finite-components clause is covered by separate event','records/C2_INTEGRATION/NATURAL_WEIGHT_FINAL.md; records/C2_INTEGRATION/NATURAL_WEIGHT_FINAL.seal.json')
row('theorem-natural-module-weight','2026-12-11T03:22:39.103750+00:00',who,'proof comparison','favorable exact contraction proof and sharpness comparison after FINAL seal; no retroactive independence for later-read corollary','records/C2_INTEGRATION/NATURAL_WEIGHT_COMPARISON.md; records/C2_INTEGRATION/NATURAL_WEIGHT_COMPARISON.receipt.json')
row('corollary-natural-affine-weights','2026-12-11T03:22:39.103750+00:00',who,'targeted check','generator-wise upper-weight contraction verified after main FINAL; source-aware, not an independent statement-only re-proof','records/C2_INTEGRATION/NATURAL_WEIGHT_COMPARISON.md')
b=r.parent/'TOME_I_B/records/C2_INTEGRATION/FINITE_CONNECTED_WEIGHT_REPROOF.md'
assert hashlib.sha256(b.read_bytes()).hexdigest()=='e9d6589a8979d18de59f0d8edf6811e61375cfed543efc813e8a3ce33fff67ad'
row('theorem-natural-module-weight','2026-12-11T03:22:17+00:00','GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate worker /root/integrate_tome_b; SERIES_BOOK_I_C2 / TOME_I_B','independent re-proof','extra finite-locally-free/finitely-many-connected-components clause proved from statement alone; used for the two stronger occurrences in Tome A','../TOME_I_B/records/C2_INTEGRATION/FINITE_CONNECTED_WEIGHT_REPROOF.md; sha256 e9d6589a8979d18de59f0d8edf6811e61375cfed543efc813e8a3ce33fff67ad')
with (rec/'NATURAL_WEIGHT_CHECK_EVENTS.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
p=r/'code/C2_integrate.py';s=p.read_text();old="write_tsv(ROOT/'CHECK_EVENTS.tsv',list(historical[0]),historical)"
new="""current=[]
unit_by_label={u['label']:u for u in units}
for path in sorted(REC.glob('*_CHECK_EVENTS.tsv')):
 _,rows=read_tsv(path)
 for i,row in enumerate(rows):
  label=row['statement_id'];unit=unit_by_label.get(label)
  current.append({'statement_id':label if unit else 'not printed','date':row['date'],'who':row['who'],'type':row['type'],'outcome':row['outcome'],'event_id':path.stem+':'+str(i+1),'row_id':';'.join(unit['row_ids']) if unit else '', 'event_utc':row['date'],'scope':label,'evidence':row['evidence'],'source_ledger':str(path.relative_to(ROOT)),'independence':row.get('independence','See exact exposure boundary in the named evidence; same-model independent checking is not human review.'),'registration_note':'Actual C2 event, linked after reviewing its sealed evidence.'})
write_tsv(ROOT/'CHECK_EVENTS.tsv',list(historical[0]),historical+current)"""
assert old in s;s=s.replace(old,new)
s=s.replace("'inherited_check_events':len(historical)","'inherited_check_events':len(historical),'actual_C2_check_events':len(current)")
s=s.replace("'inherited_events':len(historical)","'inherited_events':len(historical),'C2_events':len(current)")
p.write_text(s)
# Central bibliography: only cited primary works, bibliographic metadata retained.
items=json.loads((rec/'NATURAL_BIBITEMS.json').read_text())
(r/'TOME_BIBLIOGRAPHY.tex').write_text('\\backmatter\n\\begin{thebibliography}{99}\n\\providecommand{\\doi}[1]{\\href{https://doi.org/#1}{doi: #1}}\n'+'\n\n'.join(items.values())+'\n\\end{thebibliography}\n')
p=r/'TOME.tex';s=p.read_text();s=s.replace('\\begin{titlepage}','\\hypersetup{pageanchor=false}\n\\begin{titlepage}').replace('\\end{titlepage}','\\end{titlepage}\n\\hypersetup{pageanchor=true}')
s=s.replace('\\tableofcontents',"The fixed-order natural-bundle classification is Theorem~\\ref{theorem-fixed-order-natural-bundles}, p.~\\pageref{theorem-fixed-order-natural-bundles}. Cliff's sharp weight bound over an arbitrary scheme is Theorem~\\ref{theorem-natural-module-weight}, p.~\\pageref{theorem-natural-module-weight}; the formal-locality criterion is Theorem~\\ref{theorem-formal-locality-finite-order}.\n\\tableofcontents")
s=s.replace('\\end{document}','\\setcounter{chapter}{5}\n\\input{chapters/06_natural_bundles.tex}\n\\input{TOME_BIBLIOGRAPHY.tex}\n\\end{document}')
p.write_text(s)
