from c2_ch36 import *
p=B/'chapters/37_squares.tex'
s=p.read_text()
assert s.count('of the editorial note')==1
p.write_text(s.replace('Use the cube argument of XIV, pp.~3--4, in the three-face\nform of the editorial note \\cite[pp.~3--4]{XIVEditors}.',r'''Use Grothendieck's three-face argument in the margin of
XIV, pp.~3--4 (scan~119) \\cite[p.~3, n.~1]{XIVEditors}.'''.replace('\\\\cite','\\cite')))
assert 'editorial note' not in p.read_text()
def fix(s):
 return s.replace('Application of arrow comparison at two levels. The present proof specifies the actual rectangle of representatives.','The commentary already applies both arrow comparisons and chooses one bifibrant middle column in a single strict rectangle (DER_XIV blocks, lines 204–218).').replace('XIV pp.3–4, editorial note','XIV p.3 n.1, reproducing Grothendieck’s marginal note at 157-4 scan 119 line 43').replace('The three-face condition suffices for the top square.','The editors reproduce Grothendieck’s three-face condition. The repleteness assertion is his margin on scan 120 line 5.').replace('The cube, groupoid and Hom conclusions.','The cube (including the three-face improvement in his margin, scan 119 line 43), groupoid and Hom conclusions.')
for folder,pref in [(B,''),(A/'C2_XIV','INSERTED_')]:
 for fn in ['PROVENANCE','CHECK_EVENTS','METHOD_CREDITS','INVENTORY']:
  path=folder/(pref+fn+'.tsv')
  path.write_text(fix(path.read_text()))
