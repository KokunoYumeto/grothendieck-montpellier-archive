import json,pathlib
root=pathlib.Path(__file__).resolve().parents[1];src=root.parent/'archive_work';op=root/'scripts/other_overrides.json';ov=json.loads(op.read_text());tp=root/'reports/other_term_changes_work.json';tc=json.loads(tp.read_text())
def fix(page,line,a,b,rule=None):
 c=page.split('_')[0];p=root/'english_new'/c/(page+'.tex');old=p.read_text().splitlines()[line-1];assert a in old,(page,line,a,old);new=old.replace(a,b);ov[f'{page}:{line}']=new
 if rule:
  key=f'{page}:{line}';row=tc.setdefault(key,dict(page=page,line=line,french=(src/'french'/c/(page+'.tex')).read_text().splitlines()[line-1],english_before=old,english_now=new,rules=[]));row['english_now']=new
  if rule not in row['rules']:row['rules'].append(rule)
fix('162-1_scan007',4,'on an of Gorensteins','on characterization of Gorensteins')
fix('162-1_scan007',22,'Seminar notes','Cartan notes')
fix('162-1_scan009',44,r'\unsure{equations|equations|equations} \unsure{quadratic|quadratic}',r'\unsure{quadratic|quadratic} \unsure{equations|equations|equations}')
# The second edit of the same line starts from the just recorded override.
key='162-1_scan009:44';a=ov[key];ov[key]=a.replace('Mumford A.V.','Mumford Abelian Varieties');tc[key]=dict(page='162-1_scan009',line=44,french=(src/'french/162-1/162-1_scan009.tex').read_text().splitlines()[43],english_before=a,english_now=ov[key],rules=['TRANSLATION_RULES: expand V.A. in bibliographic title, matching the same Mumford title at 162-1_scan007:38'])
fix('162-1_scan009',46,'tir.g on','offprint on','TRANSLATION_RULES: expand tir.g à part (tirage à part) as offprint')
fix('162-1_scan010',24,r'${}^{1}\!/\!{}_{2}$ simple groups','Semisimple groups','GLOSSARY_EN_ARCHIVE row 26: the half sign before a word stands for semi-')
fix('162-1_scan006',2,r'\unsure{sequence}',r'\unsure{continued}')
fix('162-1_scan006',46,r'\unsure{Notes|Notes|Nte}',r'\unsure{Notes|Notes|Note}','TRANSLATION_RULES: expand each abbreviation alternative, preserving their multiplicity')
fix('162-1_scan008',33,r'\unsure{operations|action}',r'\unsure{operations|operation}')
page='162-1_scan006';line=64;en=(root/'english_new/162-1'/f'{page}.tex').read_text().splitlines()[line-1];key=f'{page}:{line}';tc[key]=dict(page=page,line=line,french=(src/'french/162-1'/f'{page}.tex').read_text().splitlines()[line-1],english_before=en.replace(r'\unsure{inverse|inverse} \unsure{limit|limits}',r'\unsure{limit|limits} \unsure{inverse|inverse}'),english_now=en,rules=['English adjective position for inverse limit; both doubt groups and all alternatives retained'])
op.write_text(json.dumps(ov,ensure_ascii=False,indent=2));tp.write_text(json.dumps(tc,ensure_ascii=False,indent=2));print('Updated overrides',len(ov),'term lines',len(tc))
