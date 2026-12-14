"""December 11 2026 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution),
SERIES_BOOK_VI_C2, TOME_VI_B, blind31. Generate evidence from the local packet.
"""
import csv,hashlib,pathlib,datetime
P=pathlib.Path(__file__).resolve().parent
B=P.parents[1]; I=B.parents[1]/'input/B';D=next((I/'draft').glob('HEXAGON*'))
def read(f):return list(csv.DictReader(open(f),delimiter='\t'))
def write(name,fields,rows):
 with open(P/name,'w') as out:
  w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow(fields);w.writerows(rows)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
img={int(r['page']):r for r in read(P/'FACSIMILE_HASHES.tsv')}
notes={
77:'The square on p.21 uses strict fibres and over-commas for proper objects. The dual construction follows immediately. It does not assert an unqualified equivalence of the tests.',
88:'On p.32 the walking arrow invalidates automatic local constancy. Distinguish split presentations from the full subcategories.',
111:'The boxed adjunction proposed on p.56 calls for a strict reading of preservation of the selected lifts. Arbitrary cartesian-preserving functors do not give literal uniqueness.',
175:'The two replacements of Corollary 2 at p.120 cannot agree on every fine class. See ce:san-reflection.',
181:'The crossed fine conclusion and the question near the foot of p.126 distinguish total preservation from the raw comma test. The fork is the later example, absent from this leaf.',
201:'On p.146 the naturality square involves the projection. Its top and bottom arrows are replacement units.',
209:'The initial endpoint object has empty fibre over the final endpoint. This is the example on p.154 itself, directly above the corrected corollary.',
211:'Corollary 2 on p.156 identifies the composite with multiplication by the presentation, then imposes smoothness for the product formula.',
213:'The comma calculation of both objects on p.158 precedes the transition to constant coefficients. The canonical map requires an additional check.',
217:'Theorem 4 on p.162 is for a cartesian square. Use the corrected first hypothesis, smoothness of the vertical map. Properness of the horizontal map is a separate sufficient condition.',
219:'Proposition 5 on p.164 corrects membership to invertibility in the localization. Strong saturation is the proviso.',
223:'On p.168 the lower row is a change between undercategories of bases. The lifted categories over its source and target are what is compared.',
224:'On p.169 the new projection stays weak universally. Both vertical comparisons being weak proves cancellation in both directions.',
255:'On p.201 the desired comparison is distinguished from the proved cases in the margin. The argument below uses the first replacement after pullback.',
256:'On p.202 properness suffices for the other replacement. The suspected failure without either assumption is answered positively in the commentary, with the weakly fibred factor retained.',
257:'The diagram at p.203 distinguishes three postcompositions. The lack of a compatible general coarse restriction is a limit of the construction there.',
258:'On p.204 the constant test and the stronger locally constant statement have different hypotheses. The final square is unfinished.'}
srows=[]
for n,r in img.items():
 t=I/f'his_french/157-2/157-2_scan{n:03}.tex';assert t.exists()
 q=P/'temp'/f'{n}.png'
 if q.exists():assert sha(q)==r['png_sha256']
 srows.append([n,n-1,n-(56 if n<100 else 55 if n<250 else 54),r['source'],r['png_sha256'],sha(t),notes[n]])
write('SCANS.tsv','scan footer ms_page source image_sha256 french_sha256 comparison'.split(),srows)
W=read(P/'CHECK_EVENTS_candidate.tsv')[0]
m=[
 ('par:d35-free','GrothVIHotC2','VI pp.21, 32–33, 56 and 70–72, 157-2/077,088–089,111,125–127','Grothendieck','The adjunction over a split fibration is obtained by transport in the chosen splitting. The arrow exposes the local-system restriction.'),
 ('par:d35-free','Hatcher2002','Theorem 1.7 and its proof p.29','Hatcher','Use the exponential covering and compute the strict fibre over its chosen point.'),
 ('par:d37-mate','GrothVIHotC2','VI Theorem 4 pp.162–163 and direct proof pp.168–169, 157-2/217–218,223–224','Grothendieck','Universal weakness of the under-comma comparison allows cancellation independently of pointwise detection.'),
 ('par:d37-mate','Maltsiniotis2005Lifts','Proposition 5.3 and Theorem 5.4 pp.36–37','Maltsiniotis','The base-change comparison on commas in the other variance, with the smoothness condition.'),
 ('par:d38-constants','GrothVIHotC2','VI Proposition 5 pp.164–165 and recap p.204, 157-2/219–220,258','Grothendieck','Transpose maps against all constants and evaluate the first coefficient at the point.'),
 ('par:d38-constants','Hatcher2002','Examples 1B.1 and 1B.7 and Theorem 1B.8 pp.88–90','Hatcher','Compare the circle and the classifying space of the free cyclic group as Eilenberg–Mac Lane spaces.'),
 ('par:d38-constants','Groth2013','Definition 1.5 p.322, source lines 390–402','Groth','The four derivator conditions specify comparison arrows. Der 1 here has the finite formulation.'),
 ('par:d39-scope','GrothVIHotC2','VI pp.198–199 and 203–204, 157-2/252–253,257–258','Grothendieck','Keep the two adjunctions of the fine theories separate from the total marking and the comparison with local systems.'),
 ('prop:d40-raw','GrothVIHotC2','VI pp.154–156 and 199–202, 157-2/209–211,253–256','Grothendieck','Compare fibres before and after the unit on one factor, then descend a product of smooth presentations.'),
 ('prop:d40-raw','GrothendieckDerivateursXII','XII Theorem 3(a) p.51 and Definition 4 and margin p.52, 157-3/102–103','Grothendieck','The contractible-base pullback test applies to each point in a category with an initial object.'),
 ('prop:d40-raw','Cisinski2006','Sorites 3.3.8(2), p.145','Cisinski','Products preserve the marked arrows in either variable.'),
 ('prop:d40-raw','ZhangWk27','Lemma 2.4 p.4','Zhang, crediting Maltsiniotis','Pass the diagonal adjunction through finite product localization.')]
write('METHOD_CREDITS.tsv','label precedent locator method status'.split(),[[l,k,loc,how,'Targeted check, records/C2_D35_40/READING.md. See PROJECT_METHODS.tsv for project precedents.'] for l,k,loc,n,how in m])
prov=[]
for l in dict.fromkeys(t[0] for t in m):
 group=[t for t in m if t[0]==l];label='Proposition 34.16 (One factor with locally constant transport)' if l=='prop:d40-raw' else 'Chapter 34 §4' if l=='par:d35-free' else 'Chapter 34 §5'
 prov.append([label+' ['+l+']','uses',' / '.join(t[3] for t in group),'; '.join(t[1] for t in group),' / '.join(t[1]+' '+t[2] for t in group),' '.join(t[4] for t in group)+(' The result and the transport argument for arbitrary Y are in DER_VI-c, block p202, VIc-C100 by GPT-6 Astra (OpenAI), ChatGPT Pro mode.' if l=='prop:d40-raw' else ' Project precedents and examples in PROJECT_METHODS.tsv.'),'records/C2_D35_40/READING.md, SCANS.tsv, SOURCES.sha256, PROJECT_METHODS.tsv. No human referee recorded.',W['who'],W['date']])
write('PROVENANCE.tsv','statement role names sources locators new_and_whose read checked_by checked_at'.split(),prov)
sources=[D/x for x in ['IDEAS.tsv','SOURCES.tsv','POST.tex','CHECK_EVENTS.tsv','HIS_PASSAGES.tsv','editorial/audit/D33-D58.md','editorial/audit/PAGE_CROSSWALK.tsv','editorial/audit/PAGE_ROWS_R_D33_D58.tsv','records/157-2.flags.tsv']]+[D/f'editorial/records-by-author/{x}.tsv' for x in ['D35','D37','D38','D39','D40']]
sources+=[I/f'his_french/157-2/157-2_scan{n:03}.tex' for n in sorted(set(img)|{73,78,89,104,110,112,125,126,127,128,187,188,189,199,200,204,210,216,218,220,221,222,252,253,254})]
sources+=[I/f'his_french/157-3/157-3_scan{n}.tex' for n in [102,103,104]]+[I/'his_english/157-2/157-2_scan181.tex']
sources+=[next((I/'library'/key).glob(ext)) for key,ext in [('C2_Hatcher2002','*.txt'),('D11_C2_Quillen1973','*.txt'),('Malt2005Asphericite','*.txt'),('Cisinski2003','*.txt'),('Cisinski2006','*.txt'),('Groth2013','*.tex')]]
sources += [I/'notes'/x for x in ['DER_VI-b__DER_VI-b_blocks.tex','DER_VI-c__DER_VI-c_blocks.tex','DER_VI-c__DER_VI-c_report.md','DER_VI-c__DER_VI-c_claims.csv']]
with open(P/'SOURCES.sha256','w') as fp:
 for x in sources:
  print(sha(x),' ../../../..'+str('/input/B/'+str(x.relative_to(I))),file=fp)
print(len(sources),len(srows),len(prov),len(m))
