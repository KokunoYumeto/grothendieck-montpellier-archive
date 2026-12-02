import re,json,pathlib,csv
O=pathlib.Path('final_work');R=pathlib.Path('archive_work');pages=json.loads((O/'reports/other_reviewed_work.json').read_text())
rules=[
 ('accouplement',r'accouplement\w*','pairing',r'pairing'),
 ('puissance divisée',r'puissances? divisées?','divided power',r'divided.power'),
 ('algèbre différentielle graduée',r'algèbres? différentielles? graduées?','differential graded algebra',r'differential graded algebra'),
 ('coalgèbre',r'coalgèbr\w*','coalgebra',r'coalgebra'),
 ('comultiplication',r'comultiplication\w*','comultiplication',r'comultiplication'),
 ('complexe de De Rham',r'complexes? de De Rham','de Rham complex',r'de Rham complex'),
 ('homotopie',r'homotopi(?:e|es)','homotopy',r'homotop'),
 ('quasi-isomorphisme',r'quasi[- ]isomorph\w*','quasi-isomorphism',r'quasi[- ]isomorph'),
 ('foncteur représentable',r'foncteurs? repr[ée]sentables?','representable functor',r'representable'),
 ('non ramifié',r'non ramifi\w*','unramified',r'unramified'),
 ('étale',r'(?<![A-Za-zé-])étales?\b','étale',r'étale|etale'),
 ('proétale',r'pro[- ]?étales?','pro-étale',r'pro-étale|pro-?etale'),
 ('proreprésentable',r'pro[- ]?représentab\w*','prorepresentable',r'pro-?representab'),
 ('représentabilité',r'représentabilité\w*','representability',r'representab'),
 ('anneau de valuation',r'anneaux? de valuations?','valuation ring',r'valuation ring'),
 ('courbe elliptique',r'courbes? elliptiques?','elliptic curve',r'elliptic'),
 ('forme modulaire',r'formes? modulaires?','modular form',r'modular'),
 ('unipotent',r'unipotent\w*','unipotent',r'unipotent'),
 ('réductif',r'réducti[fgv]\w*','reductive',r'reductive'),
 ('semi-simple',r'semi[- ]?simples?','semisimple',r'semi-?simple'),
 ('nilpotent',r'nilpotent\w*','nilpotent',r'nilpotent'),
 ('prolongement',r'prolongement\w*','extension; continuation in analytic continuation',r'extension|extend|prolong|continuation'),
 ('polycylindre',r'polycylind\w*','polycylinder',r'polycylind'),
 ('série entière',r'séries? entièr\w*','power series',r'power series'),
 ('système local',r'systèmes? (?:local|locaux)','local system',r'local system'),
 ('produit de convolution',r'produits? de convolutions?','convolution product',r'convolution product'),
 ('complexe dualisant',r'complexes? dualisants?','dualizing complex',r'dualizing complex'),
 ('cohomologie évanescente',r'cohomologie évanescente','vanishing cohomology',r'vanishing cohomology'),
 ('tirage à part',r'tir\.?g?e?s? à part','offprint',r'offprint'),
]
rows=[];terms=[]
for fr,pat,en,exp in rules:
 hits=[]
 for page in pages:
  c=page.split('_')[0];fs=(R/'french'/c/(page+'.tex')).read_text().splitlines();es=(O/'english_new'/c/(page+'.tex')).read_text().splitlines()
  for n,(a,b) in enumerate(zip(fs,es),1):
   aa=re.sub(r'\\[A-Za-z]+',' ',a);aa=re.sub('[{}]','',aa);aa=' '.join(aa.split());bb=re.sub(r'\\[A-Za-z]+',' ',b);bb=re.sub('[{}]','',bb);bb=' '.join(bb.split())
   if re.search(pat,aa,re.I):
    ok=bool(re.search(exp,bb,re.I));hits.append((page,n));rows.append([fr,page,n,a,b,'expected form found' if ok else 'context review'])
    if not ok:print(fr,page,n,'FR:',a,'EN:',b,sep='\n')
 if hits:terms.append([fr,en,'; '.join(f'{p}:{n}' for p,n in hits),'Standard English mathematical term; spelling and compounds used consistently in the reviewed cotes.'])
with (O/'reports/other_EXTRA_TERM_AUDIT.tsv').open('w') as f:w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['French term','page','line','French','English','status']);w.writerows(rows)
(O/'reports/other_extra_terms_work.json').write_text(json.dumps(terms,ensure_ascii=False,indent=2));print('rules',len(rules),'terms with hits',len(terms),'hits',len(rows))
