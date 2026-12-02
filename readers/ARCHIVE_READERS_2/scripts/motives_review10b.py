from motives_reviewlib import *
fix('10_scan054:11',('the idéal','the ideal'))
fix('10_scan056:12',(r'd\unsure{é|e}monstration',r'pr\unsure{o|o}of'))
fix('10_scan057:8',('VOIR CI CONTRE','SEE OPPOSITE'))
fix('10_scan064:36',(r'reconstruct \unsure{\deleted{t}i|\deleted{i}t}t',r'reconstr\unsure{\deleted{t}u|\deleted{u}t}ct it'))
fix('10_scan065:6',('and au','and to'))
fix('10_scan067:6',(r'p\unsure{\deleted{é}r|\deleted{r}é}esentation',r'p\unsure{\deleted{e}r|\deleted{r}e}esentation'))
fix('10_scan070:4',(r'\uline{nondegenerate} F-cr\unsure{\deleted{a}y|\deleted{é}a}stals',r'\uline{nondegenerat\unsure{\deleted{a}e|\deleted{e}a}e} F-crystals'))
# French plural s has no English plural ending on an adjective.
data['lines']['10_scan070:4']=data['lines']['10_scan070:4'].replace(r'e|\deleted{e}a}e}',r'e|\deleted{e}a}}')
fix('10_scan070:8',(r'has \unsure{worké|ed} well',r'has work\unsure{ed|ed} well'))
save()
