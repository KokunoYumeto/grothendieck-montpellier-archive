import csv,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from middle_records import add,check,done
base=Path(__file__).resolve().parents[1]
add('LITERATURE',
['Grothendieck1956Fredholm, publisher bibliographic record','Metadata only: BSMF84,319–384,DOI10.24033/bsmf.1476','sec:bibliography-history','https://www.numdam.org/item/BSMF_1956__84__319_0/ ; bibliographic record and returned introductory page inspected, not the full proof; this unit makes no Fredholm theorem claim.'],
['Weil1951Arithmetic, publisher issue record','Correct identification of43/085 title/page range: Annals53(3),1951,412–444','sec:bibliography-history','https://www.jstor.org/stable/i307250 ; publisher issue contents explicitly listtitle,author,pages,date andDOI10.2307/1969564. Article proof not read; source-vs-transcription origin of78/1956 discrepancy unresolved.'],
['Atiyah1957Connections, primary article metadata','Completion of incomplete43/105 citation','sec:bibliography-history','https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf ; returned primary first page and metadata checked: Transactions85(1),181–207,1957. No full proof read or theorem used in this unit.'],
['Swan1960Induced representations, author bibliography','Titled forthcoming45/043 entry identified','sec:bibliography-history','https://www.math.uchicago.edu/~swan/bibliography.html item9 read: Annals71(1960),552–578. Full article not read; no theorem imported.'],
['Grothendieck1955Memoirs16, publisher contents','Separately paginated chapters; no unsupported total-page correction','sec:bibliography-history','https://doi.org/10.1090/memo/0016 publisher search result inspected: Introduction3–27,ChapterI28–196,ChapterII3–140. Full memoir/frontmatter not read. Raw329total preserved as documentarydata,not correctedto140.'],
['SGA1 publisher record','Seminar1960/61 distinct from printed1971and electronic2006 dates','sec:bibliography-history','https://link.springer.com/book/10.1007/BFb0058656 publisher contents/metadata read. Explicit example only: does not identify absent title of37/007 or claim any SGA1 proof read.'])
check('W-M089-inventory','raw page rereading and scope','RereadFR/EN24/077,43/085/087/105,45/043,37/007. 11+17+16+18=62referencepositions,not62distinct identifiedworks. All distinctsubjectdirections retained in thematic table. No unseenproof or missingitemtitleinvented.')
check('W-M089-Weil','bibliographic countercheck','Publisher1951issue53(3) listsWeilArithmetic412–444, correcting referenceidentificationfromraw78(1956). Noimageoforiginaltypescriptexamined,sooriginofnumericalerrorunresolved. Originalsourceunchanged;metadataflagwritten.')
check('W-M089-chronology','documentary qualification','37/007August1970finalprefaceleafhasno suppliedprecedingtitle. SGA1seminar1960/61,print1971,ebook2006 usedasseparateverifiedexample; noidentificationofmissingtitleor datesforneighboringannotations.')
done('sec:bibliography-history','sections/m43_bibliography_history.tex','W-M089','24/077;43/085,087,105;45/043;37/007','Primarypublisher/authorbibliographicrecords;no additionalproofclaims')
def append(name,header,rows):
 p=base/'records'/name;fresh=not p.exists()
 with p.open('a',newline='',encoding='utf-8') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  if fresh:w.writerow(header)
  w.writerows(rows)
append('FLAGS_43.tsv',['cote','page_file','line','transcription','likely_reading','why','confidence'],[
['43','43_scan085.tex','10','Arithmetic on algebraic varieties, Ann.ofMath.78,no3,1956,pp412–444','Bibliographic identification: Ann.ofMath.(2)53(3),1951,412–444','Primarypublisherissuehttps://www.jstor.org/stable/i307250 matchesauthor/title/pagerange. Whether error is already in typescript or introduced by transcription is unresolved; no raw edit.','High forworkidentity;unresolved fororiginalnumerals']])
append('SEARCH_MIDDLE.tsv',[],[
['2026-12-04','W-M089','arXiv/web','site:arxiv.org Grothendieck bibliography SGA publication history2026;WeilArithmeticonalgebraicvarieties412444;GrothendieckMemoirs16pagination;SwanInducedrepresentationsprojectivemodules1960;SGA1Springer2241971','Currentarchive/catalogueleads, publisherWeil1951issue, authorSwanlist, AMSseparatepaginationandSpringerSGA1metadatareturned.','Use verifiedmetadataonly. No currenttheoremaddedfrombibliography/catalogue. UntitledMilnor–Spanierentryremainsunidentified;prefacetitlemissing.']])
