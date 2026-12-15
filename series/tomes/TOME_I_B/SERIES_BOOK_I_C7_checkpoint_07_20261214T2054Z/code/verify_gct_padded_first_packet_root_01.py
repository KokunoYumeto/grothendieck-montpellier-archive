#!/usr/bin/env python3
"""Root check of all frozen GCT14 bindings, exact diff, and two control methods."""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction
import hashlib,json,difflib,re

B=Path(__file__).resolve().parents[1];R=B/'records'
P=R/'independent/GCT_PADDED_MULTI_SECANT_REVIEW_14'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
bindings={}
def check(x):
 p=Path(x['path']);assert sha(p)==x['sha256'],p
 if 'bytes' in x:assert p.stat().st_size==x['bytes'],p
 bindings[str(p)]={'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)}
m=json.loads((P/'FINAL_MANIFEST.json').read_text())
for k in ('files','inherited_bindings','reused_primary_bindings','new_primary_bindings'):
 for x in m[k]:check(x)
s=json.loads((P/'FINAL.seal.json').read_text())
for k in ('initial_seal','final','diff','manifest'):check(s[k])
i=json.loads((P/'INITIAL.seal.json').read_text())
for k in ('files','prior_bindings'):
 for x in i[k]:check(x)
old=(P/'INITIAL.md').read_text().splitlines(keepends=True)
new=(P/'FINAL.md').read_text().splitlines(keepends=True)
diff=(P/'INITIAL_TO_FINAL.diff').read_text()
assert diff==''.join(difflib.unified_diff(old,new,fromfile='INITIAL.md',tofile='FINAL.md'))
lines=diff.splitlines(keepends=True);j=2;cur=0;out=[];hunks=plus=minus=0
while j<len(lines):
 match=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[j]);assert match
 start=int(match[1])-1;assert start>=cur
 out.extend(old[cur:start]);cur=start;j+=1;hunks+=1
 while j<len(lines) and not lines[j].startswith('@@ '):
  line=lines[j];j+=1
  if line.startswith(' '):assert old[cur]==line[1:];out.append(old[cur]);cur+=1
  elif line.startswith('-'):assert old[cur]==line[1:];cur+=1;minus+=1
  elif line.startswith('+'):out.append(line[1:]);plus+=1
  else:raise AssertionError(line)
out.extend(old[cur:]);assert out==new
def normalize(x):
 x=json.loads(json.dumps(x));x.pop('started_at_utc',None);x.pop('finished_at_utc',None);return x
replayed=[]
for codefile,resultfile in [('check_witness_initial.py','INITIAL_WITNESS_OUTPUT.json'),('check_geometry_initial.py','INITIAL_GEOMETRY_CONTROLS.json')]:
 code=(P/codefile).read_text();marker=f"(OUT/'{resultfile}').write_text";assert code.count(marker)==1
 ns={'__file__':str(P/codefile)}
 exec(compile(code.split(marker)[0],str(P/codefile),'exec'),ns)
 assert normalize(ns['result'])==normalize(json.loads((P/resultfile).read_text()))
 replayed.append({'code':codefile,'output':resultfile,'all_fields_equal_except_actual_times':True})
own=json.loads((R/'GCT_PADDED_MULTI_SECANT_ROOT_WITNESS_01.json').read_text())
author=json.loads((P/'INITIAL_WITNESS_OUTPUT.json').read_text())
assert own['ambient_multiplicity']==author['ambient_multiplicity']==1795011635247529428948699893050743889
assert [x['alpha'] for x in own['alternant_terms']]==author['all_24_shifted_weights']
terms=0
for row in author['class_records']:
 values=[]
 for term in own['alternant_terms']:
  entry=next(x for x in term['cycle_terms'] if x['cycles']==row['cycle_type'])
  value=term['sign']*Fraction(entry['term'])*entry['z'];assert value.denominator==1
  values.append(int(value))
 assert values==row['all_24_signed_terms']
 assert sum(values)==row['alternant_character']==row['standard_character'];terms+=len(values)
assert terms==4224
assert own['values']['Npar_table']==author['Npar_table']
geometry=json.loads((R/'GCT_PADDED_GEOMETRY_ROOT_CONTROLS_01.json').read_text())
ageo=json.loads((P/'INITIAL_GEOMETRY_CONTROLS.json').read_text())
support=[]
for root,a in zip(geometry['support_controls'],ageo['support_tests']):
 assert (root['n'],root['d'],root['lambda'])==(a['n'],a['d'],a['lambda'])
 assert root['weight_dimension']==a['coefficient_monomial_count']
 assert root['highest_weight_dimension']==a['HW_dimension']==root['restriction_rank']==a['padding_restriction_rank']
 assert root['forbidden_monomials']==a['forbidden_tail_monomials']
 def key(factors):return tuple(sorted(tuple(x) for x in factors))
 basis=[key(x) for x in root['basis']]
 rebuilt=[]
 for vector in a['kernel_basis']:
  values={key(term['factors']):Fraction(term['coefficient']) for term in vector}
  rebuilt.append([str(values.get(k,0)) for k in basis])
 assert rebuilt==root['kernels']
 support.append({'n':root['n'],'d':root['d'],'lambda':root['lambda'],'all_ordered_kernel_coordinates_equal':True,'dimension':root['highest_weight_dimension'],'monomial_count':len(basis)})
for x in list(bindings.values()):check(x)
report={'verified_at_utc':datetime.now(timezone.utc).isoformat(),'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root','effort':'not exposed; not inferred','status':'PASS','verified_artifacts':list(bindings.values()),'distinct_binding_count':len(bindings),'diff_hunks':hunks,'diff_added':plus,'diff_removed':minus,'diff_regenerated_exactly':True,'diff_independently_applied':True,'read_only_replays':replayed,'all_signed_cycle_terms_compared':terms,'Npar_table_equal':True,'support_basis_comparisons':support,'determinant_control':'Six own symbolic Berkowitz determinant identities in GCT_PADDED_GEOMETRY_ROOT_CONTROLS_01.json, with variable root diagonal, read alongside four author Leibniz specializations. Universal graph argument checked separately.','root_witness_sha256':sha(R/'GCT_PADDED_MULTI_SECANT_ROOT_WITNESS_01.json'),'root_geometry_sha256':sha(R/'GCT_PADDED_GEOMETRY_ROOT_CONTROLS_01.json'),'root_reading':'Entire INITIAL, FINAL, actual diff, both mathematical codes, sealing code, import and exposure records read. Own numerical and symbolic programs were written before author code was opened. CIM and Kadish–Landsberg exact primary passages separately read.','central_admission':False,'strict_movement_added':0,'limit':'Fresh second reconstruction and POST comparison still required; no permanent coefficient computed.'}
target=R/'GCT_PADDED_FIRST_ROOT_PACKET_VERIFICATION_01.json'
with target.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
target.chmod(0o444)
print(json.dumps({'status':'PASS','path':str(target),'sha256':sha(target),'bindings':len(bindings),'terms':terms,'hunks':hunks,'plus':plus,'minus':minus,'support':support}))
