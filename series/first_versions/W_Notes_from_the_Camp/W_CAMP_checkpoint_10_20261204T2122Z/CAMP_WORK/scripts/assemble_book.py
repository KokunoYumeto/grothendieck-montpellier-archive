#!/usr/bin/env python3
"""Assemble finished mathematical units without generating their exposition."""
import csv,re,argparse
from pathlib import Path
P=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--final',action='store_true');args=a.parse_args()
plan=list(csv.DictReader((P/'records/SECTION_PLAN.tsv').open(),delimiter='\t'))
found={}
for path in sorted((P/'sections').glob('*.tex')):
 if path.name.endswith('_contribution.tex'):continue
 text=path.read_text();m=re.search(r'\\label\{(sec:[^}]+)\}',text)
 if not m:raise ValueError('Section label absent: '+str(path))
 if m[1] in found:raise ValueError('Duplicate section: '+m[1])
 found[m[1]]=(path,text)
missing=[s['section'] for s in plan if s['section'] not in found]
if args.final and missing:raise ValueError('Unwritten sections: '+', '.join(missing))
chunks=[(P/'preamble.tex').read_text(),'\\begin{document}\n']
if args.final:
 chunks.append((P/'frontmatter.tex').read_text())
else:
 chunks.append(r'''\title{Notes from the Camp\\\large Early work, documents and side roads}
\author{GPT-6 Astra Pro}
\date{4 December 2026\\Draft section collection for review}
\maketitle
\tableofcontents
\mainmatter
''')
group=None
for section in plan:
 if section['section'] not in found:continue
 if section['group']!=group:
  group=section['group'];chunks.append('\\chapter{'+group+'}\n')
 path,text=found[section['section']]
 chunks.append('% Authored unit: '+path.name+'\n'+text+'\n')
chunks+=['\\backmatter\n\\bibliographystyle{tools/campapalike}\n\\bibliography{POST}\n\\end{document}\n']
target=P/'POST.tex' if args.final else P/'audit/BOOK_PREVIEW.tex'
target.write_text('\n'.join(chunks))
# The bibliography remains exactly the independently authored entries.
bibs=sorted((P/'bib').glob('*.bib'))
for path in [P/'references_documents.bib',P/'references_middle.bib']:
 if path.exists():bibs.append(path)
seen={};parts=[]
for path in bibs:
 text=path.read_text()
 for m in re.finditer(r'(?m)^@\w+\s*\{\s*([^,]+),',text):
  key=m[1].strip()
  if key in seen:raise ValueError(f'Duplicate bibliography key {key}: {seen[key]}, {path}')
  seen[key]=path
 parts.append('% '+path.name+'\n'+text)
(P/'POST.bib').write_text('\n\n'.join(parts))
if args.final:(P/'POST_WITH_HIS_TEXT.tex').write_text('\\PassOptionsToPackage{on}{hislayer}\n\\input{POST}\n')
(P/'audit/ASSEMBLY_STATUS.tsv').write_text('section\tstate\tsource\n'+''.join(s['section']+'\t'+('written\t'+found[s['section']][0].name if s['section'] in found else 'awaiting authored section\toutline assignment')+'\n' for s in plan))
print(target.name,len(found),'written sections;',len(missing),'remaining;',len(seen),'bibliography entries')
