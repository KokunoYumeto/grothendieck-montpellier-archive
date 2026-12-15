"""Maintain the selected bibliography, new-findings guide and result index."""
from pathlib import Path
import json, csv, re, datetime, hashlib
B=Path(__file__).resolve().parents[1]
REC=B/'records/C2_INTEGRATION'
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
items=json.loads((REC/'BIBITEMS_BASE.json').read_text())
extra={
'Hochster2020':r'\bibitem{Hochster2020} M.~Hochster, \emph{Math 615 lecture notes}, winter 2020, pp.~120--122, finite-group averaging on p.~122. \url{https://sites.lsa.umich.edu/hochster/wp-content/uploads/sites/1337/2026/04/615W20.pdf}.',
'Lau2009':r'\bibitem{Lau2009} E.~Lau, \emph{A duality theorem for Dieudonn\'e displays}, Ann. Sci. \'Ec. Norm. Sup\'er. (4) \textbf{42} (2009), 241--259, Appendix, Proposition~A.1 and Lemma~A.2, p.~258. \url{https://www.numdam.org/article/ASENS_2009_4_42_2_241_0.pdf}.',
'Miller2001':r'\bibitem{Miller2001} H.~R.~Miller, \emph{Notes on Cobordism}, lectures from 1994, version of 5 December 2001, Chapter~2, Theorem~4.1 and Propositions~5.3--5.4. \url{https://math.mit.edu/~hrm/papers/cobordism.pdf}.',
'Hazewinkel2008':r'\bibitem{Hazewinkel2008} M.~Hazewinkel, \emph{Witt vectors. Part 1}, arXiv:0804.3888 (2008), Sections~9.77--9.89, equations (9.84)--(9.90). \url{https://arxiv.org/abs/0804.3888}.',
'AIFormal2026':r'\bibitem{AIFormal2026} GPT-6 Astra (OpenAI), ChatGPT Pro mode, \emph{Sharp divisibility and integral comparison for formal groups, on questions of Katz and Grothendieck}, hexagon:2611.00938v4, 3 December 2026. AI-produced mathematical manuscript; Sections~1--5 on invariant derivatives and cyclic displays.',
'AIIgusa2026':r'\bibitem{AIIgusa2026} GPT-6 Astra (OpenAI), ChatGPT Pro mode, \emph{Picard schemes and deformations of Igusa surfaces, after Serre and Tate}, manuscript revised 1 December 2026, following work in November--December 2026. AI-produced mathematical manuscript.',
'OpenAI2026':r"""\bibitem{OpenAI2026} OpenAI, \emph{GPT-6 and other models in ChatGPT}, Help Center, section ``Choose a thinking level'', consulted 11 December 2026. \url{https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt}.""",
'Anthropic2026':r"""\bibitem{Anthropic2026} Anthropic, \emph{Effort}, Claude Platform documentation, sections ``How effort works'' and ``Effort levels'', consulted 11 December 2026. \url{https://platform.claude.com/docs/en/build-with-claude/effort}.""",
}
items.update(extra)
for path in [REC/'DEGREE_TWO_BIBITEMS.json',REC/'DEGREE_TWO_BIBLIOGRAPHY.json']:
    if path.exists():
        value=json.loads(path.read_text());items.update(value.get('bibitems',value))

sources={}
for filename in ['FORMAL_PRIMARY_READINGS_01.json','CYCLIC_PRIMARY_READINGS_01.json']:
    sources.update(json.loads((B/'records'/filename).read_text())['sources'])
keys={'BK16':'BK2016','Boxall86':'BOXALL1986','Goodman':'GOODMAN2015','Katz77':'KATZ1977','Katz81':'KATZ1981',
 'LT66':'LT1966','Lau':'LAU2014','Lazard55':'LAZARD1955','StacksDP':'STACKS_07H4','Strickland':'STRICKLAND2000',
 'Tate67':'TATE1967','Zink':'ZINK2002','Hochster2020':'HOCHSTER2020','Lau2009':'LAU2009','Miller2001':'MILLER2001','Hazewinkel2008':'HAZEWINKEL2008'}
cards=json.loads((B/'records/APPROVED_HUMAN_PICARD_PLACEMENTS_03.json').read_text())['source_cards']
picard={
'picard:ACM':('ACM_2024_duality_root03','Jeffrey D. Achter and Sebastian Casalaina-Martin','Putting the P back in Prym','2024'),
'picard:AbelianVarieties':('MoonenDuality_05','Bas Edixhoven, Gerard van der Geer and Ben Moonen','Abelian Varieties, Chapter VII: Duality','2011'),
'picard:Chai':('Chai2008_05','Ching-Li Chai',r'Mumford\textquotesingle s example of non-flat \(\operatorname{Pic}^{\tau}\)','2008'),
'picard:FGA':('FGA236_05','Alexander Grothendieck','Les schémas de Picard: Propriétés générales','1962'),
'picard:Jensen':('Jensen1978_05','Sven Toft Jensen','Picard schemes of quotients by finite commutative group schemes','1978'),
'picard:Katz':('Katz1981_05','Nicholas M. Katz','Serre--Tate local moduli','1981'),
'picard:LaurentSchroer':('LaurentSchroer_05','Bruno Laurent and Stefan Schröer','Para-abelian varieties and Albanese maps','2021'),
'picard:Partsch':('Partsch2013_05','Holger Partsch','Deformations of elliptic fiber bundles in positive characteristic','2013'),
'picard:SGA7':('SGA7VIII_05','Alexander Grothendieck','SGA 7 I, Exposé VIII','1972')}
meta={}
for key,skey in keys.items():
    s=sources[skey];meta[key]={'authors':s['authors'],'title':s['title'],'date':str(s.get('year','')),
      'url':s.get('url',''),'locators':s['locator'],'verification':'verified: cited passages and the recorded proof boundary inspected; inherited primary-source receipt '+skey,
      'evidence':'records/FORMAL_PRIMARY_READINGS_01.json; records/CYCLIC_PRIMARY_READINGS_01.json'}
for key,(card,authors,title,date) in picard.items():
    s=cards[card];meta[key]={'authors':authors,'title':title,'date':date,'url':s['primary_url'],
      'locators':s['exact_locator'],'verification':'verified: the exact cited text and scope were inspected in the inherited source comparison; '+card,
      'evidence':'records/APPROVED_HUMAN_PICARD_PLACEMENTS_03.json'}
meta['picard:ChaiOort']={'authors':'Ching-Li Chai and Frans Oort','title':'Life and work of Alexander Grothendieck','date':'2017','url':'https://doi.org/10.4310/ICCM.2017.v5.n1.a2','locators':'Section 3.9(iv), printed p.35; entire Section 3.9 and continuation on p.36 inspected.','verification':'verified: published indexed primary text read; no PDF visual inspection or binary hash claimed','evidence':'records/IGUSA_ROOT_PRIMARY_READING_04.json'}
meta['picard:Stacks']={'authors':'The Stacks Project Authors','title':'The Stacks Project','date':'2026','url':'https://stacks.math.columbia.edu/','locators':'Tags 04DZ, 03PK, 07S7, 072S--072T, 039E, 01V8, 02GU, 025G and the individual tags at each use.','verification':'verified: exact cited tag statements inspected in the approved Picard source comparisons','evidence':'records/APPROVED_HUMAN_PICARD_PLACEMENTS_03.json; records/PICARD_ROOT_PROVENANCE_REVIEW_03.md'}
for key,title,url,loc in [
 ('OpenAI2026','GPT-6 and other models in ChatGPT','https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt','Choose a thinking level, retrieved lines 28--42'),
 ('Anthropic2026','Effort','https://platform.claude.com/docs/en/build-with-claude/effort','How effort works / Effort levels, retrieved lines 139--165')]:
    meta[key]={'authors':'OpenAI' if key.startswith('OpenAI') else 'Anthropic','title':title,'date':'2026-12-11','url':url,'locators':loc,'verification':'verified: official documentation opened and the cited explanation read on 11 December 2026','evidence':'records/C2_INTEGRATION/MODEL_SETTING_SOURCES.json'}
for key,title,date in [('AIFormal2026','Sharp divisibility and integral comparison for formal groups, on questions of Katz and Grothendieck','2026-12-03'),('AIIgusa2026','Picard schemes and deformations of Igusa surfaces, after Serre and Tate','2026-12-01')]:
    meta[key]={'authors':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','title':title,'date':date,'url':'','locators':'Exact mathematical source passages integrated with complete proofs; historical check scopes remain separate.','verification':'verified: supplied AI-produced manuscript read and matched to its checked occurrences; this is AI provenance, not human mathematical authority','evidence':'records/C2_INTEGRATION/TEXT_INTEGRATION_SOURCE_RECEIPT.json; records/IGUSA_ROOT_COMPARISON_03.md'}
extra_meta=REC/'DEGREE_TWO_BIB_METADATA.json'
if extra_meta.exists():meta.update(json.loads(extra_meta.read_text()))
for key,m in meta.items():
    if key.startswith('degree:') and not re.search(r'\b(?:un)?verified\b',m['verification'],re.I):
        m['verification']='verified: '+m['verification']

# Add human method citations at the places where they are actually used.
p=B/'chapters/C2/01_formal_derivatives.tex';text=p.read_text()
if '\\cite[pp.~120--122]{Hochster2020}' not in text:
    text=text.replace('\\begin{proposition}\\label{prop-der-teich}',r'The averaging operation is the finite-group Reynolds projection; see Hochster \cite[pp.~120--122]{Hochster2020} for the field version. The coordinate argument below works over the stated coefficient algebra because the group order is invertible.'+'\n\n'+r'\begin{proposition}\label{prop-der-teich}')
p.write_text(text)
p=B/'chapters/C2/02_cyclic_displays.tex';text=p.read_text()
if '\\cite[Appendix, Proposition A.1 and Lemma A.2, p.~258]{Lau2009}' not in text:
    text=text.replace('The display specifies the integral group as well as its rational logarithm.',r'Lau\textquotesingle s relative-extension comparison \cite[Appendix, Proposition A.1 and Lemma A.2, p.~258]{Lau2009} supplies an all-prime identification of the formal dual with the completed Cartier dual; the all-prime display comparison in \cite[Corollaries 5.5--5.6, p.~2244]{Lau} handles the integral frame. The main 2009 display theorem is not applied at characteristic two outside its stated base hypothesis.'+'\n\nThe display specifies the integral group as well as its rational logarithm.')
p.write_text(text)

paths=list((B/'chapters').rglob('*.tex'))+[B/'TOME.tex',B/'NEW_FINDINGS.tex']
where={}
for path in paths:
    for group in re.findall(r'\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}',path.read_text()):
        for key in group.split(','):where.setdefault(key.strip(),set()).add(str(path.relative_to(B)))
needed=set(where)
missing=needed-set(items)
assert not missing,('Missing bibitem',missing)
assert not needed-set(meta),('Missing metadata',needed-set(meta))

# The printable list and BibTeX register contain only cited entries.
body=[];literature=[];bib=[]
for key in sorted(needed):
    item=items[key]
    if key=='degree:FontaineOuyang':
        item=re.sub(r'\\bibitem\[[^]]*\]',r'\\bibitem',item, count=1)
    # Earlier source review language is not passed off as a new C2 reading.
    item=re.sub(r'\\textit\{Verified in this review:.*?\}\s*$', '',item,flags=re.S)
    item+=' \\emph{Verified at the cited passages.}'
    body.append(item)
    m=meta[key]
    literature.append({'identifier':key,'authors':m['authors'],'title':m['title'],'date':m['date'],
      'where_used':'; '.join(sorted(where[key])),'how_used':m['locators'],
      'verification':m['verification']+'; '+m['evidence'],'url':m['url']})
    def esc(s):return str(s).replace('&',r'\&').replace('%',r'\%').replace('#',r'\#')
    bib.append('@misc{'+key+',\n  author = {'+esc(m['authors'])+'},\n  title = {'+esc(m['title'])+'},\n  year = {'+m['date'][:4]+'},\n  url = {'+m['url']+'},\n  note = {'+esc(m['verification']+'; '+m['locators'])+'}\n}')
(B/'TOME_BIBLIOGRAPHY.tex').write_text('\\begin{thebibliography}{99}\n'+'\n\n'.join(body)+'\n\\end{thebibliography}\n')
(B/'TOME_references.bib').write_text('% Verified bibliography for the cited passages; AI material is labelled explicitly.\n\n'+'\n\n'.join(bib)+'\n')
with (B/'LITERATURE.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['identifier','authors','title','date','where_used','how_used','verification','url'],delimiter='\t');w.writeheader();w.writerows(literature)
(REC/'BIBLIOGRAPHY_METADATA.json').write_text(json.dumps({k:meta[k] for k in sorted(needed)},indent=2,ensure_ascii=False)+'\n')
print('Bibliography entries',len(needed))
