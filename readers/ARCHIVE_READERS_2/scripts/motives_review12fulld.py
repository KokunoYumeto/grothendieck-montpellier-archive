from motives_reviewlib import *
fix('12_scan125:21',('ess. const.', 'essentially constant'))
fix('12_scan126:8',('khanonically', 'canonically'))
fix('12_scan129:13',('casee ', 'case '))
fix('12_scan130:6',('positive coefficients', 'nonnegative coefficients'))
fix('12_scan130:12',('positive real numbers', 'nonnegative real numbers'))
fix('12_scan142:17',(r'\unsure{critique|Néronian}',r'\unsure{critical|Néronian}'))
fix('12_scan147:68',(r'\deleted{degr}',r'\deleted{degree}'))
fix('12_scan151:27',('|cons.}', '|conservative}'))
for pg in ['12_scan160','12_scan162','12_scan164','12_scan166','12_scan168']:
 data['pages'][pg]=(SRC/'french/12'/(pg+'.tex')).read_text()
save()
