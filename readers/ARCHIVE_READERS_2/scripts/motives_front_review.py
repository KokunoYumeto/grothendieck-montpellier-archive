"""Read-only technical/content review of generated fronts and semantic IDs.
Only this script's reports are written; builder, style, pages and books are untouched.
"""
from pathlib import Path
import csv,json,re,hashlib,importlib.util,collections,datetime
O=Path('/workspace/scratch/11746215f628/final_work');S=O.parent/'archive_work';R=O/'reports'
spec=importlib.util.spec_from_file_location('front_review_builder',O/'scripts/build_readers.py');b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
def tab(p):
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
prompt=(O.parent/'upload/PROMPT(20261202-111514).md').read_text();books=tab(S/'records/BOOKS.tsv');pages=tab(S/'records/PAGES.tsv');held=tab(S/'records/HELD.tsv');over=json.loads((O/'scripts/source_id_overrides.json').read_text())
expected_credits=[re.search('"('+re.escape(start)+'.*?)"',prompt).group(1) for start in ['AI-transcribed','AI-translated','this edition built']]
expected_rights=re.search(r'"(The rights in the original work.*?we will take it down\.)"',prompt).group(1)
report={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_hashes':{str(p.relative_to(O.parent)):sha(p) for p in [O.parent/'upload/PROMPT(20261202-111514).md',S/'records/BOOKS.tsv',S/'records/PAGES.tsv',S/'records/HELD.tsv',O/'scripts/build_readers.py',O/'style.tex',O/'scripts/source_id_overrides.json']},'credit_constants_exact':b.CREDITS==expected_credits,'English_rights_constant_exact':b.RIGHTS_EN==expected_rights,'omission_notice_count':len(b.OMIT_SHEETS),'book_groups':[],'headings':[],'omissions':[],'override_checks':[],'defects':[]}
masters={}
for book in books:
 cotes=book['cotes'].split();rank={x:i for i,x in enumerate(cotes)};ps=sorted([p for p in pages if p['cote'] in cotes],key=lambda p:(rank[p['cote']],int(p['scan'])));expected=[p['page'] for p in ps]
 rec={'book':book['book'],'cotes':cotes,'source_entries':len(ps),'included_entries':sum(p['page'] not in b.OMIT_SHEETS for p in ps),'omission_entries':sum(p['page'] in b.OMIT_SHEETS for p in ps),'held_entries':sum(h['page'].split('_scan')[0] in cotes for h in held),'languages':[]}
 for lang in ['FR','EN']:
  name=book['book']+'_'+lang;mp=O/(name+'_master.tex');lr={'language':lang,'master_exists':mp.exists()}
  if not mp.exists():report['defects'].append({'scope':name,'issue':'master absent at review time'});rec['languages'].append(lr);continue
  mt=mp.read_text();masters[name]=mt;lr['master_sha256']=sha(mp);front=b.front(book,lang);end=b.ending(book,lang,ps,held)
  lr.update({'front_equals_current_builder':mt[mt.index(r'\begin{document}'):].startswith(front),'ending_equals_records_and_current_builder':mt.endswith(end),'credits_exact_in_master':all(b.esc(z) in mt[:mt.index(r'\tableofcontents')] for z in expected_credits),'rights_in_own_language':b.esc(b.RIGHTS_FR if lang=='FR' else expected_rights) in mt[:mt.index(r'\tableofcontents')],'prohibited_AI_assisted_absent':'AI-assisted' not in mt[:mt.index(r'\tableofcontents')],'source_order_exact':re.findall(r'^% BEGIN SOURCE (\S+) sha256=',mt,re.M)==expected,'source_table_rows':sum((' & '.join(b.esc(z) for z in [p['page'],p['base of the French'],p['state of the English'],p['English from'] or ('20261202' if p['state of the English'].startswith('English missing') else 'author')])+r'\\') in mt for p in ps)})
  guide=mt[mt.index(r'\end{titlepage}')+len(r'\end{titlepage}'):mt.index(r'\clearpage\section*{')]
  lr['guide_names']=re.findall(r'\\texttt\{([^}]+)\}',guide);lr['guide_names_exact']=lr['guide_names']==[b.esc(book['book']+'_'+x) for x in ['FR_lecture','FR_complet','EN_reading','EN_full']];pars=re.split(r'\\subsection\*\{\\texttt\{[^}]+\}\}\s*',guide)[1:];lr['guide_sentence_counts']=[len(re.findall(r'\.(?:\s|$)',p)) for p in pars];lr['guide_immediately_after_title']=guide.lstrip().startswith(r'\section*{'+('Quel livre lire' if lang=='FR' else 'Which book to read')+'}')
  title=mt[mt.index(r'\begin{titlepage}'):mt.index(r'\end{titlepage}')]
  lr['title_contains_exact_archive_title']=b.esc(book["titles of the cotes (the archive's)"].replace(' | ','\n')) in title
  lr['title_contains_cotes']=b.esc('Cotes '+', '.join(cotes)) in title
  lr['title_contains_author_edition_build_date']=all(x in title for x in ['Alexander Grothendieck',r'\AReditionname',b.esc(b.FRDATE if lang=='FR' else b.DATE)])
  lr['forms']={}
  for form,reading in ([('lecture',True),('complet',False)] if lang=='FR' else [('reading',True),('full',False)]):
   ep=O/(name+'_'+form+'.tex');expected_tex=mt.replace(r'\ARreadingfalse',r'\ARreadingtrue',1) if reading else mt
   lr['forms'][form]={'exists':ep.exists(),'only_mode_switch_differs_from_master':ep.exists() and ep.read_text()==expected_tex}
  for pg in expected:
   m=re.search(r'^% BEGIN SOURCE '+re.escape(pg)+r' sha256=.*?^% END SOURCE '+re.escape(pg)+r'$',mt,re.S|re.M);block=m.group(0) if m else ''
   if pg in b.OMIT_SHEETS:
    report['omissions'].append({'book':book['book'],'language':lang,'page':pg,'source_block_present':bool(block),'contains_notice':('omise de cette édition.' in block or 'omis de cette édition.' in block) if lang=='FR' else 'omitted from this edition.' in block,'contains_original_variant':r'\var{' in block,'scan_mark_retained':bool(re.search(r'\\scanpage\{\d+\}',block)),'listed_with_exact_reason':b.esc(pg)+' & '+b.esc(b.OMIT_SHEETS[pg]) in end,'body':block})
   if pg in [f'13_scan{n:03}' for n in range(14,21)]+['12_scan100','12_scan102','12_scan117','12_scan119','10_scan056','10_scan087']:
    header=re.search(r'\\noindent\\textit\{([^}]+)\}\\par\\medskip',block)
    report['headings'].append({'book':book['book'],'language':lang,'page':pg,'heading':header.group(1) if header else None})
  rec['languages'].append(lr)
 report['book_groups'].append(rec)
# Independently enumerate TeX marker arguments; normalize the same single-token
# deletion syntax that must become a group before LaTeX var encapsulation.
codes={'unsure':'U','deleted':'D','inserted':'I','illegible':'L'}
def group(t,i):
 assert t[i]=='{';d=1;j=i+1
 while j<len(t):
  if t[j]=='\\':
   m=re.match(r'\\(?:[A-Za-z@]+|.)',t[j:],re.S);j+=len(m[0]);continue
  if t[j]=='%':
   z=t.find('\n',j);j=len(t) if z<0 else z+1;continue
  if t[j]=='{':d+=1
  elif t[j]=='}':
   d-=1
   if d==0:return j
  j+=1
 raise ValueError('unbalanced group')
def raw_records(t,pg):
 t=re.sub(r'\\(deleted|uline|uuline|dashuline|uwave)\s+(\\[A-Za-z]+|[A-Za-z])',r'\\\1{\2}',t);out={};cnt=collections.Counter();i=0
 while i<len(t):
  if t[i]=='%':
   z=t.find('\n',i);i=len(t) if z<0 else z+1;continue
  if t[i]!='\\':i+=1;continue
  m=re.match(r'\\([A-Za-z@]+|.)',t[i:],re.S);cmd=m[1];j=i+len(m[0]);k=j
  while k<len(t) and t[k].isspace():k+=1
  if cmd in codes and k<len(t) and t[k]=='{':
   z=group(t,k);cnt[cmd]+=1;sid=f'{pg}-{codes[cmd]}{cnt[cmd]:04d}';out[sid]={'arg':t[k+1:z],'line':t[:i].count('\n')+1,'macro':cmd}
  i=j
 return out
def all_vars(t):
 out={};i=0
 while True:
  j=t.find(r'\var{',i)
  if j<0:break
  pos=j+4;args=[]
  for _ in range(4):
   while t[pos].isspace():pos+=1
   z=group(t,pos);args.append(t[pos+1:z]);pos=z+1
  out.setdefault(args[3],set()).add(args[0])
  for sid,v in all_vars(args[0]).items():out.setdefault(sid,set()).update(v)
  i=pos
 return out
def unrender(s):
 s=b.project_variants(s,False)
 while r'\ARsourceMark{' in s:
  i=s.index(r'\ARsourceMark{');j=i+len(r'\ARsourceMark');z=group(s,j);k=z+1
  while s[k].isspace():k+=1
  end=group(s,k);s=s[:i]+s[k+1:end]+s[end+1:]
 s=s.replace(r'\ARaltsep{}','|').replace(r'\ARdoubtfull{',r'\unsure{').replace(r'\ARillegiblefull{',r'\illegible{')
 return s
rawcache={};varcache={}
def raws(pg,lang):
 key=pg,lang
 if key not in rawcache:rawcache[key]=raw_records(((S/'french' if lang=='FR' else O/'english_new')/pg.split('_')[0]/(pg+'.tex')).read_text(),pg)
 return rawcache[key]
def mastervars(pg,lang):
 key=pg,lang
 if key not in varcache:
  book=next(z['book'] for z in books if pg.split('_')[0] in z['cotes'].split());text=masters.get(book+'_'+lang,'');m=re.search(r'^% BEGIN SOURCE '+re.escape(pg)+r' sha256=.*?^% END SOURCE '+re.escape(pg)+r'$',text,re.S|re.M)
  if not m:return {}
  block=m.group(0).split(r'\ifARreading\else')[0];varcache[key]=all_vars(block)
 return varcache[key]
for x in over:
 pg=x['page'];fr=raws(pg,'FR').get(x['french_id']);en=raws(pg,'EN').get(x['english_id']);r={'page':pg,'english_id':x['english_id'],'french_id':x['french_id'],'macro':x['macro'],'source_ids_exist':bool(fr and en),'French':fr,'English':en,'generated':{}}
 for lang,z in [('FR',fr),('EN',en)]:
  values=mastervars(pg,lang).get(x['french_id'],set());expected='\\'+x['macro']+'{'+z['arg']+'}' if z else ''
  normalized={re.sub(r'\s+','',unrender(v)) for v in values};r['generated'][lang]={'source_id_present':bool(values),'matches_raw_argument_ignoring_whitespace':re.sub(r'\s+','',expected) in normalized,'actual_full_values':[unrender(v) for v in values]}
 report['override_checks'].append(r)
report['override_summary']={'rows':len(over),'unique_English_ids':len({x['english_id'] for x in over}),'unique_French_ids':len({x['french_id'] for x in over}),'domain_equals_range':{x['english_id'] for x in over}=={x['french_id'] for x in over},'same_page_and_kind':all(x['english_id'].split('-')[:-1]==x['french_id'].split('-')[:-1] and x['english_id'].split('-')[-1][0]==x['french_id'].split('-')[-1][0] for x in over),'per_cote':dict(collections.Counter(x['page'].split('_')[0] for x in over)),'all_source_ids_exist':all(x['source_ids_exist'] for x in report['override_checks']),'generated_argument_failures':[{k:x[k] for k in ['page','english_id','french_id','generated']} for x in report['override_checks'] if not all(v['matches_raw_argument_ignoring_whitespace'] for v in x['generated'].values())]}
report['bilingual_variant_sets']=[]
for book in books:
 paths=[R/(book['book']+'_'+lang+'_variants.tsv') for lang in ['FR','EN']]
 if not all(x.exists() for x in paths):report['bilingual_variant_sets'].append({'book':book['book'],'present':False});continue
 fs,es=[tab(x) for x in paths];cf,ce=[collections.Counter(z['id'] for z in v) for v in [fs,es]]
 report['bilingual_variant_sets'].append({'book':book['book'],'present':True,'French_rows':len(fs),'English_rows':len(es),'ids_and_multiplicities_equal':cf==ce,'French_duplicates':[k for k,v in cf.items() if v>1],'English_duplicates':[k for k,v in ce.items() if v>1],'only_French':dict(cf-ce),'only_English':dict(ce-cf)})
report['input_files_unchanged_during_review']={name:sha(O.parent/name)==value for name,value in report['input_hashes'].items()}
report['original_English_byte_equality']={pg:(S/'french'/pg.split('_')[0]/(pg+'.tex')).read_bytes()==(O/'english_new'/pg.split('_')[0]/(pg+'.tex')).read_bytes() for pg in [f'13_scan{n:03d}' for n in range(14,21)]+['12_scan100','12_scan102','12_scan119','12_scan160','12_scan162','12_scan164','12_scan166','12_scan168']}
(R/'FRONT_MATTER_INDEPENDENT_REVIEW_DATA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('credits exact',report['credit_constants_exact'],'English rights exact',report['English_rights_constant_exact'])
print('masters',len(masters),'omission blocks',len(report['omissions']),'override summary',json.dumps({k:v for k,v in report['override_summary'].items() if k!='generated_argument_failures'}))
print('override generated argument failures',len(report['override_summary']['generated_argument_failures']))
for x in report['override_summary']['generated_argument_failures']:print(json.dumps(x,ensure_ascii=False))
for x in report['book_groups']:
 print(x['book'],x['source_entries'],'included',x['included_entries'],'omitted',x['omission_entries'],'held',x['held_entries'])
 for z in x['languages']:
  print(' ',z['language'],{k:v for k,v in z.items() if k not in ['language','master_sha256','guide_names']})
print('variant sets',report['bilingual_variant_sets'])
print('input stable',all(report['input_files_unchanged_during_review'].values()))
