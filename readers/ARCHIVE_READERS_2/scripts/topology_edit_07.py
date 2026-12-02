from topology_edit import D,addlines
from pathlib import Path
import csv,json
root=D.parent
p=root/'scripts/topology_terms.py';s=p.read_text();s=s.replace(",r'\\mathrm{et}':r'\\mathrm{and}'",'');p.write_text(s)
p=D/'topology_TERMS_CHANGED.tsv';rows=list(csv.DictReader(p.open(),delimiter='\t'));rows=[r for r in rows if not(r['page']=='149_scan052' and r['line']=='6')];head=['page','line','French','English before','English now','rule or glossary row']
changes={
'149_scan020:5':[(r'$=$','the same')],
'149_scan037:11':[(r'poin\textsuperscript{ts}','points')],
'149_scan052:6':[(r'\mathrm{and}',r'\mathrm{et}'),(r'and $=$ perhaps','and even perhaps')],
'149_scan071:5':[(r'the $\overline{m}$ as','the same as')],
'149_scan079:12':[(r'does not $=$ need','does not even need')],
'149_scan079:35':[(r'$=$ without','even without')],
'149_scan086:6':[(r'and $=$ into','and even into')],
'149_scan091:3':[(r'nor $=$ of','nor even of')],
'149_scan095:3':[(r'\unsure{p\textsuperscript{r}|through}',r'\unsure{through|through}')],
'149_scan098:3':[(r'$=$ \inserted',r'same \inserted'),(r'\unsure{of|dé}',r'\unsure{of|of}')],
'149_scan099:5':[(r'started $=$ from','started even from')],
'149_scan121:3':[(r'suffices $=$ to','even suffices to')],
'149_scan121:9':[(r'\uline{Note well}',r'\uline{NB}'),(r'to the $=$,','to the same thing,')],
'149_scan123:11':[(r'norma\textsuperscript{l}','normal'),(r'loca\textsuperscript{l}','local')],
'149_scan127:5':[(r'simpl\textsuperscript{y}','simply')],
'149_scan132:17':[(r'codimension\textsuperscript{\unsure{n}}',r'\unsure{codimension}')],
}
for key,pairs in changes.items():
 page,lin=key.rsplit(':',1);lin=int(lin);ep=root/'english_new/149'/f'{page}.tex';lines=ep.read_text().splitlines();before=lines[lin-1];after=before
 for a,b in pairs:
  if a in after:after=after.replace(a,b)
  elif b not in after:raise RuntimeError((key,a))
 if after!=before:
  fr=(root.parent/'archive_work/french/149'/f'{page}.tex').read_text().splitlines()[lin-1]
  rows.append(dict(zip(head,[page,str(lin),fr,before,after,'glossary H: same/even sign and abbreviation expansion; preserve mathematical notation'])))
  addlines(key+'\t'+after)
  lines[lin-1]=after;ep.write_text('\n'.join(lines)+'\n')
with p.open('w') as f:w=csv.DictWriter(f,fieldnames=head,delimiter='\t');w.writeheader();w.writerows(rows)
