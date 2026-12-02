from pathlib import Path
import re,sys,csv
R=Path('/workspace/scratch/11746215f628/archive_work');O=R.parent/'final_work'
def br(s,i):
 d=1;j=i+1
 while j<len(s) and d:
  if s[j]=='\\' and j+1<len(s) and s[j+1] in '{}':j+=2;continue
  d+=int(s[j]=='{')-int(s[j]=='}');j+=1
 return j

def compact(s):
 # Remove drawing instructions while retaining all math/text nodes and doubtful marks.
 s=re.sub(r'\\(?:draw|fill|coordinate|path)(?:\[[^\]]*\])?[^;]*;', '',s)
 s=re.sub(r'\\(?:edef|setbox|vrule|leavevmode|pgfresetboundingbox)[^;]*;', '',s) if '\\setbox' in s and '\\hbox' not in s else s
 # Engine-generated encirclement wrappers: retain the content placed in every box.
 if '\\begingroup\\edef\\encoutersep' in s or '\\begingroup\\setbox0=' in s:
  while True:
   m=re.search(r'\\(?:mbox|hbox)\{\\begingroup',s)
   if not m:break
   end=br(s,m.end()-len('\\begingroup')-1)
   chunk=s[m.start():end];keep=[]
   for h in re.finditer(r'\\setbox[0-9]+=\\hbox\{',chunk):
    start=h.end()-1;j=br(chunk,start);keep.append(chunk[start+1:j-1])
   if not keep:break
   s=s[:m.start()]+' '.join(keep)+s[end:]
 s=re.sub(r'\\begin\{(?:tikzpicture|tikzcd)\}\[[^\]]*(?:\][^\]]*)?\]',r' DIAGRAM ',s) if 'execute at end picture' not in s else s
 s=re.sub(r'\\node(?:\[[^\]]*\])?\s*(?:\([^)]*\))?\s*(?:at\s*\([^)]*\))?\s*\{',r' NODE{',s)
 # Drop coordinates and boilerplate with no textual or symbolic content.
 if re.fullmatch(r'\s*(?:\\(?:begin|end)\{(?:tikzpicture|tikzcd|array|aligned|gathered|tabular|minipage|lrbox)\}(?:\[[^\]]*\])?|[{};\\&\s]|\\(?:left|right|par|noindent|endgroup|begingroup)|[.\[\]])*',s):return ''
 s=re.sub(r'\\(?:text|textrm|mathrm)\{([^{}]*)\}',r'{\1}',s)
 s=re.sub(r'\\(?:hspace|vspace)\*?\{[^}]*\}','',s)
 return s.strip()
ps=list(csv.DictReader((R/'records/PAGES.tsv').open(),delimiter='\t'))
args=sys.argv[1:];cote=args[0];offset=int(args[1]) if len(args)>1 else 0;cnt=int(args[2]) if len(args)>2 else 999;lang=args[3] if len(args)>3 else 'fr'
ps=[p for p in ps if p['cote']==cote][offset:offset+cnt]
for p in ps:
 print('\nPAGE',p['page'])
 dr=R/'french' if lang=='fr' else O/'english_new'
 for i,l in enumerate((dr/cote/(p['page']+'.tex')).read_text().splitlines(),1):
  q=compact(l)
  if q and not q.startswith('%'):print(str(i)+':',q)
