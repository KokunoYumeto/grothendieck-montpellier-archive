from pathlib import Path
import csv
ed=Path('work/editorial')
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def tab(p,names,data):
 with p.open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(names);w.writerows(data)
loc={r['label']:r for r in read(ed/'result-sources/SOURCE_LOCATORS.tsv') if r['manuscript']=='VOL_II_HOMOTOPY_II_colimits'}
paper="Grothendieck’s total asphericity and exact colimits: Coefficient rings, finite substructures and truncated homotopy types"
data=[];proofs=[]
for r in read(ed/'planning/volume-own.tsv'):
 k=r['key'];f=r['sectionfrag'];p=ed/'chapters'/(f+'.tex');s=p.read_text();tag='proof:col-'+k;start=r['locator_text']
 if '\\label{'+tag+'}' not in s:
  if start not in s:raise ValueError((k,f,start))
  s=s.replace(start,'\\phantomsection\\label{'+tag+'}'+start,1);p.write_text(s)
 num=loc['thm-col-'+k]['theorem_number']
 sec='sec:'+(f if f!='R31' else 'filteredindices')
 data.append(['COL-'+k,r['statement'],'proved under the stated hypotheses; proof checked in this edition',paper,'in preparation','Theorem '+num,sec,r['key_step']])
 proofs.append(['COL-'+k,tag,sec])
tab(ed/'result-sources/RESULTS_COLIMITS_root.tsv','id statement status paper identifier theorem section key_step'.split(),data)
tab(ed/'result-sources/PROOFS_COLIMITS_root.tsv','id proof_label section'.split(),proofs)
