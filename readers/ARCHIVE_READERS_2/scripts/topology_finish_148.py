from pathlib import Path
import csv,json
R=Path('/workspace/scratch/11746215f628');D=R/'final_work/reports'
p=D/'topology_TERMS_ADDED.tsv';rows=list(csv.DictReader(p.open(),delimiter='\t'));head=list(rows[0]);add=[
['coinscrit; co-inscrit','co-inscribed','148_scan013','Preserve the author’s term for the two triangles associated with alternating triples of nonadjacent hexagon sides; do not silently reduce it to inscribed.'],
['pantalonique; bipantalonique','pants; bipants','148_scan018;148_scan019;148_scan043;148_scan067','Use the same pants adjective throughout; preserve the inserted bi prefix and distinguish pantalon, rendered pair of pants.'],
['repère; à repères; repéré','frame; with frames; framed','148_scan018;148_scan031;148_scan036;148_scan051;148_scan052;148_scan053;148_scan054;148_scan055;148_scan057;148_scan060;148_scan061;148_scan063;148_scan067','Keeps the author’s rigidification data distinct from marquage, translated marking. The compound sommet-repère is reference vertex.'],
['sommet-repère; sommet repère','reference vertex','148_scan031;148_scan053;148_scan054','The compound identifies distinguished vertices in the rigidification; kept distinct from generic marked vertices (sommets marqués).'],
['surmarquage','overmarking','148_scan042;148_scan053;148_scan056;148_scan057;148_scan059;148_scan060','Preserve the author’s derivative from marquage for adding intermediate marked points.'],
['gommage; dégommage','erasure; un-erasure','148_scan033;148_scan042;148_scan052;148_scan053;148_scan054;148_scan055;148_scan057;148_scan058;148_scan059;148_scan060;148_scan061;148_scan063;148_scan064','Distinct from forgetting; preserve the coined inverse-operation term rather than replacing it with overmarking.'],
['cercle de raccord; cercle de recollage; cercle de recollement','joining circle; gluing circle; gluing circle','148_scan042;148_scan046;148_scan047;148_scan051;148_scan055;148_scan061;148_scan064','Keep raccord as joining and the two forms of recollement as gluing; scan042 explicitly offers the two terms.'],
['graphe bipondéré; bip.','doubly weighted graph; doubly weighted','148_scan046;148_scan047;148_scan056;148_scan062','The two weights are on vertices and edges; bip. in this context does not mean bipartite.'],
['dévissé (groupoïde)','decomposed','148_scan044;148_scan071','Use one adjective for groupoids carrying a system of cutting circles; the noun dévissage remains unchanged as the glossary requires.'],
]
seen={r['French'] for r in rows}
rows.extend(dict(zip(head,r)) for r in add if r[0] not in seen)
with p.open('w') as f:w=csv.DictWriter(f,fieldnames=head,delimiter='\t');w.writeheader();w.writerows(rows)
p=D/'topology_SUSPECT_READINGS.tsv';srows=list(csv.DictReader(p.open(),delimiter='\t'));shead=list(srows[0])
for r in srows:
 if r['page']=='148_scan018' and r['line'] in ['162','226']:
  r['most likely reading']='de guingois / du guin-gois'
  r['why it looks misread']+=' The supplied earlier French reads de guingois or du guin-gois here, which fits the geometric description; this is a witness for the next scan review, not a correction.'
with p.open('w') as f:w=csv.DictWriter(f,fieldnames=shead,delimiter='\t');w.writeheader();w.writerows(srows)
p=D/'topology_REPORT_EXCEPTIONS.md';s=p.read_text();new='''
## 148_scan026:12 and 148_scan033:99

On scan026 the French abbreviation `\\(\\mathrm{or}^{t}\\)` is written out as “oriented”. The checker masks its word stem and retains `\\(#^{t#}\\)` as a formula; it is an abbreviation ending. On scan033, `de \\(=\\) type` becomes “of the same type”, as the explicit word-sign rule requires. The checker's SIGN grammar recognizes dollar-delimited signs but not this `\\(...\\)` form. All mathematical formulas and drawing skeletons match.
'''
if '## 148_scan026' not in s:p.write_text(s+new)
p=D/'topology_OPEN_DECISIONS.md';s=p.read_text();new='''
## Cote 148 printed matter and graphic cancellations

148_scan030 is a computer job-output sheet (JES2/GUTS banner, administrative job lines), with no mathematical handwriting in the supplied TeX. Part A retains the page and translates its two French administrative lines. Part C treats it as third-party machine-printed matter and retains its scan/page marker and omission notice. Machine-print backgrounds on scans019 and032 do not displace their mathematical handwriting; those pages remain in the books.

Raw graphic cancellations have been sent to the parent book builder with exact source spans: 156-5_scan049 hatch lines16–17 and the cancelled arrow on26; 148_scan031 first mini-panel116–126; scan033 scope161–181; scan036 sloping branch and scribble77–83; scan067 diagram83–96; scan071 cancelled target from the text macro after the ampersand on34 through the macro close before the surviving substack on58. The page translation files preserve every drawing command; only the generated reading masters suppress these cancelled graphics.

## Terms and partial word marks in 148

Repère is “frame”; à repères is “with frames”; sommet-repère is “reference vertex”. This distinguishes the author's rigidification vocabulary from marquage (“marking”). Unknown marked fragments such as quasi gois/quasi gss, conj., sol., gr. or. remain as transcribed where their expansion is not determined. The older French de guingois is recorded as a possible reading, not substituted for the current text.

At 148_scan062:8 the uncertainty concerns a French plural s on leur, with its alternative cancellation. English “their” has no corresponding suffix. Both alternatives and the nested deletion are retained with empty suffix text after “their”, rather than introducing an English possessive “theirs” absent from the source. At 148_scan018:313 the marked spelling alternatives e/é of supplémentaire both yield the same English marked fragment within “additional”.
'''
if '## Cote 148 printed matter' not in s:p.write_text(s+new)
p=D/'topology_completed.json';a=json.loads(p.read_text());a.append('148') if '148' not in a else None;p.write_text(json.dumps(a))
p=D/'topology_PROGRESS.md';p.write_text('''# Topology translation progress\n\nCompleted cotes: 156-3 (40 pages), 149 (135), 156-4 (88), 156-5 (47), 148 (58). All 368 pages closely read and translated. Source French mathematics, drawings, transcription marks, line counts and trailing newlines are retained. The source checker reports only twelve documented false-positive pages. Cote148 includes four whole-page hunk0 reviews.\n\nCote142 (116 pages, 563 hunks) remains a structural draft pending close reading, natural-language translation and final checks.\n\nThe numbered edit scripts accumulate close translation overrides and phrase translations. Rerunning topology_merge.py --apply skips completed cotes in topology_completed.json. The unresolved draft list includes numerous untranslated TeX construction fragments, not all of them natural language; it is a working diagnostic rather than a completion claim.\n''')
