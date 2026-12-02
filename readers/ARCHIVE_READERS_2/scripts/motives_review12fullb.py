from motives_reviewlib import *
fix('12_scan013:25', (r'\unsure{can}',r'\unsure{canonically}'))
fix('12_scan028:29', ('ds $', 'in which $'))
fix('12_scan031:34', (r'\unsure{to|en}',r'\unsure{to|in}'))
fix('12_scan034:17', ('|déf.}', '|definition}'))
fix('12_scan043:3', (r'\unsure{fais|fo}',r'\unsure{sheaf|fo}'))
fix('12_scan055:9', (r'\deleted{de degré}',r'\deleted{of degree}'))
fix('12_scan070:16', ('(et in case', '(and in case'))
fix('12_scan073:9', ('ct twisted motive','twisted constant motive'))
fix('12_scan076:3', (r'\newline\uline{sheaves}',r'\newline\uline{sheaves}'))
fix('12_scan081:8', ('pqr the induction','by the induction'))
fix('12_scan081:10', ('i s a regular', 'is a regular'))
fix('12_scan081:14', ('generat the maximal','generates the maximal'))
fix('12_scan081:32', ('e xactly', 'exactly'))
fix('12_scan083:8', ('i s a noe', 'is a noe'))
# The exponents A^{fix}/A^{fixe} name an object and are source notation,
# not ordinary prose adjectives.  Preserve their exact French forms.
s=data['pages']['12_scan068']
s=s.replace(r'a \inserted{integral}',r'an \inserted{integral}')
s=s.replace(r'No.\textsuperscript{\uline{o}}',r'\uline{number}')
s=s.replace(r'the\deleted{é}',r'the\deleted{e}')
data['pages']['12_scan068']=s
save()
