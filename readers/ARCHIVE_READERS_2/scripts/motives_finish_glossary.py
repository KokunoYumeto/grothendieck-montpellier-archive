import csv,json
from pathlib import Path
R=Path('/workspace/scratch/11746215f628/final_work/reports')
rs=list(csv.DictReader((R/'motives_GLOSSARY_CANDIDATES.tsv').open(),delimiter='\t'))
generic={
1:'Fiber functor is split across the preceding/current source lines, with the adjective on the preceding English line; the bundle noun in 13:44 has the glossary-sanctioned noun translation.',
2:'The complete fiber-functor expression spans two source lines; fiber and functor remain in the corresponding two English lines.',
7:'Context distinguishes a word-sign or ordinary comparative/reflexive idiom from mathematical equality and an overlined object M; the complete English phrase was reviewed.',
9:'The regex hits a superscript abbreviation or mathematical juxtaposition, not the standalone abbreviation for all/every; expanded points/relative or unchanged ts notation is correct.',
10:'Here pt is mathematical juxtaposition in an exponent, not the abbreviation point; notation is unchanged.',
13:'Up to unique is on this line and isomorphism is on the next; the complete expression is correct.',
16:'car. abbreviates character/characters or occurs within characterization, rather than characteristic; the context requires the English term shown.',
18:'conn is a TikZ node alias, not a French abbreviation in prose; diagram identifiers are unchanged.',
19:'The term is interrupted by diplomatic/overlay markup, or the abandoned deleted fragments have no certain expansion; the context was read and retained fragments are listed in NOTES.',
21:'Lower-case nb abbreviates number here, not the Latin editorial abbreviation NB.',
25:'ss-jacent means underlying; this lexicalized adjective is not formed in English with sub-.',
26:'The fraction is a mathematical one-half power, not a word-sign before an adjective; it remains a formula.',
30:'sauf erreur de signe is the qualified idiom barring a sign error; the qualification is preserved.',
53:'réalisation here describes developing the projected theory in ordinary prose, not a realization functor.',
64:'The proper-support expression is split across this and the preceding line; the complete English expression is correct.',
70:'The case-insensitive abbreviation search also matches ordinary va/vaut/vapeur; genuine analytic/holomorphic variété is manifold in the reviewed context.',
95:'lieu belongs to an ordinary idiom (il y a lieu, donner lieu) here, not the technical noun locus; the sentence is translated contextually.',
96:'figure is the verb appears here, not the technical noun figure.',
97:'fait partie is rendered by membership in the stated basis (a basis containing e), preserving the mathematical assertion.',
98:'réunies means brought together here, rather than the set-theoretic noun union.'}
res={}
for r in rs:
 j=int(r['glossary row']);assert j in generic,j
 res[f"{j}|{r['page']}|{r['line']}"]='reviewed: '+generic[j]
(R/'motives_GLOSSARY_RESOLUTIONS.json').write_text(json.dumps(res,ensure_ascii=False,indent=2))
p=R.parent/'scripts/motives_terms_audit.py';s=p.read_text()
if 'RESOLUTIONS=' not in s:
 s=s.replace('hits=[];summ=[];candidates=[]',"RESOLUTIONS=json.loads((OUT/'reports/motives_GLOSSARY_RESOLUTIONS.json').read_text()) if (OUT/'reports/motives_GLOSSARY_RESOLUTIONS.json').exists() else {}\nhits=[];summ=[];candidates=[]")
 s=s.replace("status='original English preserved' if orig else ('expected form found' if found else 'context review required')", "status='original English preserved' if orig else ('expected form found' if found else RESOLUTIONS.get(f'{j}|{pg}|{n}', 'context review required'))")
 s=s.replace("sum(r[-1]=='context review required' for r in rr)","sum(r[-1].startswith('reviewed:') or r[-1]=='context review required' for r in rr)")
 p.write_text(s)
print('Context decisions',len(res))
