"""Prepare import candidates in this folder only. December 11 2026 UTC.
GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
import csv,hashlib,pathlib,datetime,re
P=pathlib.Path(__file__).resolve().parent
B=P.parents[1]; I=B.parents[1]/'input/B'
D=next((I/'draft').glob('HEXAGON*'))
def read(f):return list(csv.DictReader(open(f),delimiter='\t'))
def write(name,fields,rows):
 with open(P/name,'w') as out:
  w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow(fields);w.writerows(rows)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
model='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=model+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker blind31'
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
rows={r['source_id']:r for r in read(B/'INVENTORY.tsv') if r['source']=='idea'}
def data(key):
 return {
 'D35':(175,41,9,224,'2968–2983','Chapter 34, §4','par:d35-free; par:san-tests; prop:san-restriction; ce:san-reflection; thm:san-reflection; prop:san-path; ce:mc-change; prop:bis37-coarse',
 'Total and strict fibre tests differ, as do the two comma tests. The free split fibration gives the under-comma theory. For spaces, passing to locally constant systems reflects general diagrams.',
 'Grothendieck VI pp.21, 32–33, 56, 70–72. Hatcher, Theorem 1.7 p.29, uses this covering. The draft compares its strict fibres with those of a point.',
 'The specified split extension is forced by the chosen lifts. The two endpoints distinguish comma directions. For the point over the circle the fibre map includes zero in the discrete integers over 1, and has empty source elsewhere. Both total spaces contract.'),
 'D37':(177,43,11,219,'2304–2321','Chapter 34, §5','par:d37-mate; ce:mc-change; prop:mc-change; par:mc-coeff; prop:mc-adj; thm:biloc33-comma; par:d38-constants; par:d39-scope',
 'In a strict pullback the left mate for the under-comma localization is invertible for a smooth vertical map or a proper change of base. A universal homotopy retraction alone can fail to preserve the raw comma test.',
 'Grothendieck VI pp.126, 162–169. Maltsiniotis, Proposition 5.3 and Theorem 5.4 pp.36–37, dual convention. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_VI-b on p.126 and DER_VI-c on p.163.',
 'At the blind arm of the fork the pulled-back source is empty and the target has one object. Properness makes the functor on under-categories universally weak by the outgoing lift test, enabling cancellation. The mate itself is the pulled-back unit on a split input.'),
 'D38':(178,44,12,226,'2995–3006','Chapter 34, §§5–6','par:d38-constants; par:mc-coeff; par:d37-mate; ce:mc-detection; eq:derivator-pointwise-kan; eq:explicit-left-mate; par:mc-lc',
 'For spaces the integral of a constant a over S is BS times a, with counit the projection. Disjoint unions, pointwise detection, the two Kan adjoints and the specified pointwise mates play distinct roles.',
 'Grothendieck VI pp.130–134, 157–158, 164–165, 204. Groth, Definition 1.5 p.322. Hatcher, Examples 1B.1, 1B.7 and Theorem 1B.8 pp.88–90. The two worked shapes also appear in the Book VI draft.',
 'The two-point counit is a fold. The infinite cyclic group gives the circle times a. Against all constants one detects invertibility after localization and hence membership only under strong saturation. Separate the finite and arbitrary coproduct axioms.'),
 'D39':(179,45,13,227,'3007–3020','Chapter 34, 34.14 and §5','prop:mc-adj; prop:san-restriction; par:mc-lc; par:d39-scope',
 'Postcomposition is left adjoint to derived inverse image for the under-comma marking. Project first and invert the replacement unit on the original base. Total postcomposition alone gives no general formula for a compatible coarse restriction.',
 'Grothendieck VI pp.134–151, 198–199, 203–204 and XII p.53. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_VI-c on pp.142–146 for the endpoint test and second triangle.',
 'Over [1] the free fibration of the last endpoint is the interval. Pulling the unit back at zero gives the empty-to-point map. Projection and naturality prove the triangles for the corrected counit.'),
 'D40':(180,46,14,228,'3021–3032','Chapter 34, 34.16 and §5','prop:d40-raw; par:mc-products; prop:mc-adj; prop:san-restriction; prop:choice-proper; prop:wk27-split',
 'A smooth pair computes the fine slice product. One factor passing the contractible pullback test suffices for all other factors. The projection composite always acts by multiplication by the presentation on a replaced variable.',
 'Grothendieck VI pp.154–156, 199–202 and XII Theorem 3(a) p.51. GPT-6 Astra (OpenAI), ChatGPT Pro mode, DER_VI-c, development p.202, VIc-C100, supplies the stronger theorem and its transport method.',
 'The two endpoint product is empty and replacing the last endpoint gives a point. In the stronger assertion the first unit is weak over Y by the common fibre. In each under-comma the other comparison transports to a constant diagram and composes to the two actual projections.')
 }[key]
keys=['D35','D37','D38','D39','D40'];inv=[];ev=[];led=[];projects=[]
for key in keys:
 l,e,a,s,post,place,parts,claim,names,reason=data(key)
 label=parts.split(';')[0]
 assert (D/'IDEAS.tsv').read_text().splitlines()[l-1].startswith(key+'\t')
 assert (D/'CHECK_EVENTS.tsv').read_text().splitlines()[e-1].startswith(key+'-example')
 assert key in (D/'editorial/audit/D33-D58.md').read_text().splitlines()[a-1]
 local='IDEAS.tsv '+str(l)+', POST.tex '+post+', SOURCES.tsv '+str(s)+', CHECK_EVENTS.tsv '+str(e)+', editorial/audit/D33-D58.md '+str(a)
 r=dict(rows[key])
 r.update(statement=claim,place=place,printed_label=label,status='proved',checks=model+', Book VI draft, 4 December 2026. '+local+'. '+who+' | '+now+' | targeted proof and example check, records/C2_D35_40/READING.md.',credited_to=names,reason=reason,processing_state='mathematical scope recorded; production tracked separately',printed_components=parts)
 inv.append(r)
 ev.append([label,now,who,'targeted proof check',reason+' See records/C2_D35_40/READING.md and SCANS.tsv. No human expert review recorded.',key])
 led.append([r['row_id'],local,claim,label,parts,reason,names,'Candidate for import after the corresponding insert is present.'])
 projects.append([label,D.name,'4 December 2026',model,local,reason])
write('INVENTORY_candidate.tsv',list(inv[0]),[r.values() for r in inv])
write('CHECK_EVENTS_candidate.tsv','statement_id date who type outcome original_statement_id'.split(),ev)
write('LEDGER.tsv','row_id draft refined_statement candidate_label components comparison credit condition'.split(),led)
projects += [
 ['par:d37-mate','DER_VI-c','November 2026',model,'DER_VI-c_blocks.tex lines 357–381, 442–463 and 926–932','Identify the actual mate on a good representative, then cancel universal projections on the two under-commas.'],
 ['prop:mc-adj','DER_VI-c','November 2026',model,'DER_VI-c_claims.csv VIc-A007 to VIc-A012, commentary on VI pp.142–146','The last endpoint exposes failure of the pulled-back inverse. The second triangle follows by the two projections.'],
 ['prop:d40-raw','DER_VI-c','November 2026',model,'DER_VI-c_blocks.tex p202 lines 863–914, DER_VI-c_claims.csv line 214 VIc-C100','Map the split presentation over the under-comma to the constant diagram by transport. This proves that the two projections give the canonical comparison.']]
write('PROJECT_METHODS.tsv','label work date model_with_setting locator method'.split(),projects)
print(now,len(inv),len(ev))
