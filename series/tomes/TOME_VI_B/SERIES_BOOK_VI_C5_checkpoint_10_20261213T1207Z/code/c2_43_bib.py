from c2_ch36 import *
D=A/'C2_XV43'
s=(B/'TOME_references.bib').read_text()
items=read(B/'LITERATURE.tsv')
copy=[]
pairs=[('CastellanaCrespoScherer2007','CCS2007Deconstructing','10.1007/s00222-006-0518-8'),('RSSFibration30','RSSBis37','lmcs.episciences.org/6015/pdf'),('TiltBis37','GrothTrees37','1402.6984v3'),('RezkBis35','Rezk2000Completion','9811037v3'),('HORR2022','HackneyRect34','2205.02353')]
mapping=[]
for old,new,token in pairs:
 def record(k):return next(x for x in items if x['key']==k)
 def block(k):return re.search(r'(?ms)^@\w+\{'+k+',.*?(?=^@)',s)
 before=record(old);after=record(new)
 assert token in block(old)[0] and token in block(new)[0],(old,new,token)
 copy.extend([before,dict(after)])
 mapping.append(dict(former=old,retained=new,identifier=token,basis='Checked all three former uses in version 3, PDF pp.8,9,10–11, SHA-256 e2066c33922a6ba52c7d9feaa733e3dba589f17fc4751720adbcf67be09dab5f, records/C2_32/SOURCE_RECEIPTS.tsv. Definition 3.4, proof of Theorem 1.6, general form of Theorem 1.5.'if old=='HORR2022'else'Same DOI, same journal PDF or same explicit preprint version. Earlier scope retained.'))
 for key in ['scope','how_used','reading_record']:
  if old=='HORR2022' and key!='how_used':continue
  after[key]+=' / '+before[key]
 if old=='HORR2022':
  after['scope']+=' / Definition 3.4 p.8, proof of Theorem 1.6 p.9, general form of Theorem 1.5 pp.10–11, version 3.'
  after['reading_record']+=' / records/C2_XV43/KEYS.tsv.'
 items.remove(before);q=block(old)
 s=s[:q.start()]+s[q.end():]
for a,bx in [('Version1, 15 September2026. Theorem3.2 and its construction and proof, printed pp.10--16; Proposition4.5 with proof, pp.17--18.', 'Version 1, 15 September 2026. Theorem 3.2 with proof, printed pp.~10--16. Proposition 4.5 with proof, pp.~17--18.'),('Proposition1.2.3.1 with proof and the rest of Section1.2.3; Theorem2.2.5.1 with proof in Section2.2.5.', 'Proposition 1.2.3.1 with proof and the rest of Section 1.2.3. Theorem 2.2.5.1 with proof in Section 2.2.5.'),('https://arxiv.org/pdf/math/9811037}', 'https://arxiv.org/pdf/math/9811037v3}')]:
 assert a in s,a
 s=s.replace(a,bx)
files={}
for p in list((B/'chapters').glob('*.tex'))+[B/f for f in ['TOME.tex','PROVENANCE.tsv','SOURCE_TIERS.tsv','METHOD_CREDITS.tsv','INVENTORY.tsv']]:
 c=p.read_text()
 for old,new,token in pairs:c=c.replace(old,new)
 if p.name=='span_axiom_crosswalk.tex':c=c.replace('for every proper reversible','for every nontotal reversible').replace('a proper\nreversible aspherical class','a nontotal\nreversible aspherical class')
 if c!=p.read_text():files[p]=c
print(len(items),list(map(str,files)))
if '--apply'in sys.argv:
 write(D/'KEYS.tsv',mapping);write(D/'PREMERGE.tsv',copy)
 for p,c in files.items():p.write_text(c)
 (B/'TOME_references.bib').write_text(s)
 write(B/'LITERATURE.tsv',items)
