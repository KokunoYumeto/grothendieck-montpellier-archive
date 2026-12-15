"""Verify six proposed keys against precise primary locations, without retaining papers.
GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
import concurrent.futures,datetime,zipfile,subprocess,hashlib,csv,re
from pathlib import Path
from lit import load,base,sources,P
BI={'K':('FinKahle','Matthew Kahle, Topology of Random Clique Complexes, arXiv:math/0605536v3','Minimal cycle support and vertex links. The source uses integer coefficients. The proof of Theorem 3.6 counts edges via minimum degree.',{14:'Lemma 5.2.',15:'Proof of Theorem 3.6.'}),
'E':('FinErmanYang','Daniel Erman and Jay Yang, Random Flag Complexes and Asymptotic Syzygies, arXiv:1706.01488v2','Lemma 2.4(1)–(3) states the vertex lower bound, the degree bound under deletion and the edge count. The authors call these folklore.',{5:'Lemma 2.4.',6:'This result is folklore.'}),
'CL':('FinRelative','Claude Cibils, Marcelo Lanzilotta, Eduardo N. Marcos and Andrea Solotar, Jacobi–Zariski long nearly exact sequences for associative algebras, arXiv:2009.05017v3','Normalized relative bar over a subalgebra. The displayed contraction in the proof is right-linear over the larger algebra. Tensoring with a module thus preserves the contraction.',{3:'Proposition 2.3',4:'contracting homotopy'}),
'DI':('FinDirected','Karsten Dietrich, The finitistic dimension of algebras with a directed stratification, arXiv:1102.2577v1','Theorem 3.3(2) estimates global dimension using all strata. The printed chain-length estimate is a specialization using the bar method, not the cited theorem literally.',{6:'Theorem 3.3.',7:'global dimension'}),
'F':('FinArchiveTwenty','GPT-6 Astra (OpenAI), ChatGPT Pro mode, FINMON, 16 November 2026, checkpoint 20','Original p.1 finite-category convention applies throughout. All 23 statements and proofs read in the corresponding TeX. File and line hashes in EXTENDED.tsv.',{1:'16 November 2026',102:'3.6.',108:'3.16',110:'3.18',132:'3.50',134:'3.55',141:'3.69',194:'3.148',195:'3.150',214:'3.179',230:'3.202',302:'3.317',307:'3.325',314:'3.332',322:'3.339',323:'3.343',328:'3.349',331:'3.353',332:'3.354',336:'3.356',359:'3.383'}),
'PL':('FinArchivePlane','GPT-6 Astra (OpenAI), ChatGPT Pro mode, Finite categorical models of CP² and two-dimensional resolutions of S², 25 November 2026, checkpoint 27','Read sections/base_reductions.tex lines 9–83 and 240–337 and monoid/sections_p5_baseline.tex lines 3–29. Lemma 1.42 is the survivor of the trivial-action comparison.',{1:'25 November 2026',6:'Lemma 1.1',9:'Lemma 1.9',10:'Lemma 1.10',33:'Lemma 1.42'})}
sources['F']=base+'FINMON_paper.pdf'
def pull(k):
 if k!='PL':return load(k)
 z=zipfile.ZipFile(next((P.parents[3]/'input/messages').glob('SERIES_BOOK_VI_SOURCES*.zip')))
 n=next(n for n in z.namelist() if n.endswith('/FINMON_CP2_paper.pdf'))
 d=z.read(n); sources['PL']=z.filename.split('/')[-1]+'/'+n
 return k,hashlib.sha256(d).hexdigest(),subprocess.run(['pdftotext','-','-'],input=d,capture_output=True,check=True).stdout.decode().split('\f')
out=[]
for k,h,pp in concurrent.futures.ThreadPoolExecutor(4).map(pull,BI):
 key,name,reason,loc=BI[k]
 assert '@misc{'+key+',' in (P/'EXTRA.bib').read_text()
 for j,s in loc.items():assert s in pp[j-1],(key,j,s)
 print(key,h,len(pp)-1)
 out.append(dict(key=key,work=name,source=sources[k],sha256=h,read_at=' | '.join('p.'+str(j)+' '+s for j,s in loc.items()),scope=reason,status='verified',date_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')))
with open(P/'BIB_VERIFIED.tsv','w') as o:
 w=csv.DictWriter(o,list(out[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(out)
