"""Restore the author's exact object-label exponents; no mathematical correction."""
from motives_terms_apply import change,OUT,data
spec=[('12_scan076',16,r'\mathrm{fixed}',r'\mathrm{fixe}'),('12_scan076',21,r'\unsure{\mathrm{fixed}|\mathrm{fixed}}',r'\unsure{\mathrm{fix}|\mathrm{fixe}}'),('12_scan077',14,r'\mathrm{fixed}',r'\mathrm{fixe}'),('12_scan077',30,r'\unsure{\mathrm{fixed}|\mathrm{fixed}}',r'\unsure{\mathrm{fix}|\mathrm{fixe}}'),('12_scan079',3,r'\unsure{\mathrm{fixed}|\mathrm{fixed}}',r'\unsure{\mathrm{fix}|\mathrm{fixe}}')]
spec += [('12_scan039',16,r'\mathrm{even}',r'\mathrm{pair}'),('12_scan039',21,r'\mathrm{odd}',r'\mathrm{impair}')]
for pg,n,old,new in spec:
 s=(OUT/'reports/motives_drafts/12'/(pg+'.tex')).read_text().splitlines()[n-1]
 s=data.get('lines',{}).get(f'{pg}:{n}',s)
 if old not in s:
  assert new in s,(pg,n)
  continue
 change(pg,n,s.replace(old,new),'TRANSLATION_RULES: object names and notation stay unchanged; restore exact French object-label exponent')
