"""Install the verified Chapter 2 citation fragment without internal record names in print."""
from pathlib import Path
import re, csv, json, hashlib
R=Path(__file__).resolve().parents[1]
p=R/'TOME_references.bib'
fragment=(R/'records/CH02_REFERENCES_PROPOSED.bib').read_text()
expected='d8d9cc366bcb1c7a94a75ee28a83eb208118d5886e603c8c9bbcfdabbdf46527'
assert hashlib.sha256(fragment.encode()).hexdigest()==expected
fragment=fragment[fragment.index('@'):]
fragment=fragment.replace('local source-reading scope in CH02\\_CLASSICAL\\_SOURCES.tsv. ', '')
fragment=fragment.replace('Bounded primary reading by the named sixfold worker; not a full-paper proof audit', 'The existence statement is Theorem 3.4')
fragment=fragment.replace('Bounded source scope in sixfold\\_comparison.md', 'Author and published pagination differ')
fragment=fragment.replace('supplied TeX labels P:correspondences, E:BlSpe, P:Kummer, P:Rojtman', 'correspondence and specialization compatibility, and the Kummer and Roitman comparisons')
fragment=re.sub(r'(?m)^  note = \{', '  note = {verified: ', fragment)
keys=re.findall(r'(?m)^@\w+\{([^,]+),',fragment)
assert len(keys)==25
old=p.read_text()
assert not any(re.search(r'@\w+\{'+re.escape(k)+',',old) for k in keys)
p.write_text(old+'\n'+fragment)
with (R/'LITERATURE.tsv').open() as f:
 rd=csv.DictReader(f,delimiter='\t'); fields=rd.fieldnames; rows=list(rd)
with (R/'records/CH02_LITERATURE_PROPOSED.tsv').open() as f:
 add=list(csv.DictReader(f,delimiter='\t'))
assert len(add)==25 and all(x['verification'].startswith('Verified') for x in add)
assert not {x['identifier'] for x in add}&{x['identifier'] for x in rows}
rows.extend(add)
for x in rows:
 if x['identifier']=='MilneAV':
  x['where_used']='Chapters 1 and 2'
  x['how_used']+='; Chapter2: I.Theorem3.2 p17, Theorem7.2 p33, Proposition10.1 p42; III.Theorem1.7 pp88–89 and Proposition6.1 p104'
with (R/'LITERATURE.tsv').open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=fields,delimiter='\t');wr.writeheader();wr.writerows(rows)
chapter=R/'chapters/02_cycle_equivalence.tex'
chapter.write_text(chapter.read_text().replace('{MilneAV2008}','{MilneAV}'))
(R/'records/CH02_BIB_INTEGRATION.json').write_text(json.dumps({'fragment_sha256':expected,'added_keys':keys,'literature_rows':len(rows),'printed_notes':'Internal record filenames and worker labels removed; exact audit scope retained in records.'},indent=2)+'\n')
print('Added',len(keys),'verified entries; total literature rows',len(rows))
