from pathlib import Path
import re,json
def aux_labels(t):
 # amsmath puts an extra brace pair around explicit tags such as F.
 return {k:(num.strip('{}'),page)for k,num,page in re.findall(r'^\\newlabel\{([^}]+)\}\{\{((?:[^{}]|\{[^{}]*\})*)\}\{([^}]*)\}',t,re.M)}
if __name__=='__main__':
 D=Path('b/records/C2_production33')
 for p in D.glob('TOME*.json'):
  a=json.loads(p.read_text());labs=aux_labels(p.with_suffix('.aux').read_text())
  allnew=[x for name in ('stable_detection','pushout_recovery','32_cocones','33_slices')for x in re.findall(r'\\label\{([^}]+)\}',Path('b/chapters/'+name+'.tex').read_text())]
  miss=sorted(set(allnew)-set(labs))
  print(p.stem,len(labs),labs['eq:rc42-field'],miss)
  assert not miss
  a.update(num_labels=len(labs),missing_labels=miss)
  p.write_text(json.dumps(a,indent=2))
  p.with_suffix('.labels.tsv').write_text('label\tnumber\tpage\n'+''.join('%s\t%s\t%s\n'%(k,*labs[k])for k in allnew))
