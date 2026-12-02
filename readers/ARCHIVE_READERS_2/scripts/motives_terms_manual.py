from motives_terms_apply import *
def term(pg,n,pairs,rule):
 c=pg.split('_')[0];old=(OUT/'reports/motives_drafts'/c/(pg+'.tex')).read_text().splitlines()[n-1]
 old=data.get('lines',{}).get(f'{pg}:{n}',old)
 if pg in data.get('pages',{}):old=data['pages'][pg].splitlines()[n-1]
 new=old
 for a,b in pairs:
  
  if a not in new:
   assert b in new,(pg,n,a)
   continue
  new=new.replace(a,b)
 change(pg,n,new,rule)
term('10_scan103',17,[(r'\unsure{member|member}',r'\unsure{side|side}')], 'GLOSSARY_EN_ARCHIVE row 12; membre of equation -> side')
term('12_scan010',4,[(r'$\otimes$-functor \deleted{\unsure{fiber}}',r'$\otimes$-\deleted{\unsure{fiber}} functor')], 'GLOSSARY_EN_ARCHIVE row 43; foncteur fibre -> fiber functor')
term('10_scan049',4,[(r'\deleted{scheme in }group\deleted{s quasi-compact}',r'\deleted{quasi-compact }group\deleted{ scheme}')], 'GLOSSARY_EN_ARCHIVE row 61; group scheme; French plural ending has no English counterpart')
term('10_scan106',5,[(r'scheme in} group\unsure{s}',r'group scheme} \unsure{}')], 'GLOSSARY_EN_ARCHIVE row 61; group scheme; phrase reordered within the insertion and plural-ending doubt retained')
term('10_scan107',10,[('Hodge pre-s','pre-Hodge s')], 'Chosen term: préstructure de Hodge -> pre-Hodge structure; existing partial-word alternatives retained')
term('10_scan106',25,[('as a pre-structure','as a pre-Hodge')], 'Chosen term: préstructure de Hodge -> pre-Hodge structure; term split at the source page break')
term('10_scan107',3,[('of Hodge),','structure),')], 'Chosen term: préstructure de Hodge -> pre-Hodge structure; continuation of 10_scan106 line 25')
term('10_scan082',5,[(r'n\textsuperscript{\uuline{o}}2',r'\uuline{number} 2')], 'TRANSLATION_RULES; superscript word abbreviation expanded')
term('10_scan082',11,[(r'n\textsuperscript{\uuline{o}}7',r'\uuline{number} 7')], 'TRANSLATION_RULES; superscript word abbreviation expanded')
term('13_scan037',23,[('N.B ', 'NB ')], 'GLOSSARY_EN_ARCHIVE row 21; NB')
term('12_scan064',19,[('($=$ smooth projective)', '(even smooth projective)')], 'GLOSSARY_EN_ARCHIVE row 7; word-sign meme, not equality of two mathematical expressions')
term('12_scan161',32,[(r'\unsure{iff|ss}',r'\unsure{iff|iff}')], 'GLOSSARY_EN_ARCHIVE row 8; ss here is an incomplete ssi alternative in the equality condition')
term('10_scan176',32,[(r'\deleted{repr}',r'\deleted{representation}'),(r'\uline{repr}',r'\uline{representation}')], 'TRANSLATION_RULES; repr. -> representation')
print('term edit rows',len(rows))
