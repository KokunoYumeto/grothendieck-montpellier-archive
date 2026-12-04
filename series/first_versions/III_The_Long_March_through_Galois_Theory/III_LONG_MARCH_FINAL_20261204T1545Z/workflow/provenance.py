"""Consolidate citations from retrieved source files without republishing source material."""
import csv, hashlib, re, os, io
from pathlib import Path
base=Path(__file__).resolve().parents[1]
d=base/'deliver'; w=base/'working/web'; planning=d/'planning'
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows={}
def add(title,url,h,where):
 if not re.fullmatch('[0-9a-f]{64}',h):return
 if url in rows:
  if rows[url][2]!=h:raise ValueError(('different files at one address',url))
  if where not in rows[url][3]:rows[url][3]+=' | '+where
 else:rows[url]=[title,url,h,where]
lit=read(d/'LITERATURE.tsv')
def locate(url):
 return next(((r['work'],r['statement_used']) for r in lit if url in r['where_read']),(None,None))
for r in read(planning/'external-retrieval-root.tsv'):
 n=r['local_working_name']; url=r['address']
 title,loc=locate(url)
 other={
 'MS148.pdf':('Montpellier, cote 148, folio images','Cote 148, supplied folios in the range 001–071, especially marked combinatorial drawings on 024, 027 and 033.'),
 'MS159.pdf':('Montpellier, cote 159, folio images','Cote 159, complete imaged sequence associated with the supplied leaves, especially the projective differential-operator formulas.'),
 'Fortman.pdf':('Real-moduli comparison retrieved during the search','Screened for the distinction between real structures and unlabelled conjugation. No theorem from this paper is used.'),
 'StixCusps.pdf':('J. Stix, On cuspidal sections of algebraic fundamental groups','Theorems 14, 17. The arXiv text is separately recorded.'),
 'BelyiDinamo.pdf':('arXiv:2609.19053, Belyi and dynamical comparison','Contemporary search lead. No theorem used.'),
 'GRH_Sutherland.html':('A. Sutherland, formalization dependency report','Online report on the Lean proof, certificate and dependency verification, introductory and statement sections.'),
 'GRH_LeanFRO.html':('Lean FRO and the Mathlib Initiative, certification notice','21 November 2026 notice and its explicit scope.'),
 'Statements.lean':('Short GRH project, public theorem statements','Declarations of RH and Dirichlet GRH, full statement module.'),
 'Main.lean':('Short GRH project, main declarations','Five top-level declarations and the audit of their dependencies.'),
 'MainInequality.lean':('Short GRH project, main inequality','Reduction through the declaration star_inequality.'),
 'OneSidedBound.lean':('Short GRH project, terminal reduction','eventually_primeRemainder_le_rpow and grh, lines 200 through end.')}
 if not title:title,loc=other.get(n,(n,r['fetch_result']))
 add(title,url,r['sha256'],loc)
for r in read(planning/'root/extra-retrieval.tsv'):
 title,loc=locate(r['url'])
 add(title or 'Voight and Zureick-Brown, The canonical ring of a stacky curve',r['url'],r['sha256'],loc or r['locator_or_error'])
for idx,r in enumerate(read(planning/'root/arithmetic-preprints.tsv')):
 loc=['Provenance, dates, human/AI credits and list of two manuscripts.','Theorem 1.1 and the argument assembled in §6.7, together with the first-moment computation.','Main theorem and §7.2, assembly from the distribution estimates.'][idx]
 title=['C. Pagano and Google DeepMind, project note','C. Pagano, The average 5-torsion in class groups of imaginary quadratic fields','C. Pagano, The second moment of 3-torsion in class groups of quadratic fields is bounded'][idx]
 add(title,r['url'],r['sha256'],loc)
for p in sorted(planning.glob('*/retrieved-source-checksums.tsv')):
 for r in read(p):
  v=list(r.values()); title,u,h,l=v[:4]
  title=locate(u)[0] or title
  add(title,u,h,l)
for r in read(planning/'groupoids/flagged-source-checksums.tsv'):
 uses=sorted({x['theorem'] for x in read(d/'RESULTS_CITED.tsv') if r['file'].split('/')[-1] in x['identifier']})
 add('Long March project, cote 149 research dossier, '+r['file'],r['url'],r['sha256'],', '.join(uses) or 'Dossier overview and statement-to-proof mapping.')
for r in read(planning/'result-pages-retrieved.tsv'):
 n=r['page'].split('/')[1]; lab={'0121':'121.99, tangent section and generic marking','0124':'124.23, the exit-tower question','0147':'147.4, sections over the rationals','0156':'156.2, peripheral endomorphisms','0160':'160.1, tower question','0165':'165, reconstruction and the versioned finite-field results','0710':'710.29, 710.48, cap independence and missing tensors'}[n]
 add('Montpellier results catalogue, chapter '+str(int(n)),r['address'],r['sha256_or_error'],lab+'; identified by numbered result within this chapter and pagination.')
commit='c108c2d9dafc621ea46450418bf107d6d94b440c'
ranges=['004, 006, opening of the first notebook','006–008, 347–356, 361–363, 483, 487–488','365–366, 518, 525–526','010–011, 121, 127, 130–139']
for i,loc in enumerate(ranges,1):
 n=f'LM_reader_draft_140-{i}.tex';add('A. Grothendieck, La Longue Marche, diplomatic French edition, tome '+str(i),'https://raw.githubusercontent.com/KokunoYumeto/grothendieck-longue-marche/'+commit+'/reader/'+n,sha(w/n),loc)
for n,l in [('LaLongueMarche_English.tex','Parallel translation of the four ranges in the preceding French volumes.'),('READER_SOURCES.md','Editorial source and pagination guide for the four separately issued notebooks.')]:
 add('Long March bilingual edition, '+('English translation' if n.endswith('.tex') else 'source guide'),'https://raw.githubusercontent.com/KokunoYumeto/grothendieck-longue-marche/'+commit+'/reader/'+n,sha(w/n),l)
for n,t,u,l in [('brown-mucuk.pdf','R. Brown and O. Mucuk, Covering groups of non-connected topological groups revisited','https://groupoids.org.uk/pdffiles/brown-mucuk-cov.pdf','Theorem 5.4 and Corollary 5.5.'),
 ('grh-guide.md','Short GRH, reading guide','https://raw.githubusercontent.com/lsernau/grh-lean/72fead102f663d5c7a407964a13dc0cf9d977207/grh/GUIDE.md','Reading guide §§1–4, routes to the arithmetic inequality and the final one-sided bound.'),
 ('montpellier-readme.md','Montpellier manuscript project, editorial methodology','https://raw.githubusercontent.com/KokunoYumeto/grothendieck-montpellier-archive/main/README.md','Opening methodology, transcription passes, translation and human/AI credits.')]:
 add(t,u,sha(w/n),l)
for r in read(planning/'galois/arxiv-version-receipts.tsv'):
 add(r['source']+' submission history',r['address'],r['sha256'],r['version_dates'])
out=d/'EXTERNAL_SOURCES.tsv'
with out.with_suffix('.tmp').open('w') as f:
 wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(['citation','address','sha256','pages_or_declarations_used']);wr.writerows(rows.values())
os.replace(out.with_suffix('.tmp'),out)
print(len(rows),'retrievals')
