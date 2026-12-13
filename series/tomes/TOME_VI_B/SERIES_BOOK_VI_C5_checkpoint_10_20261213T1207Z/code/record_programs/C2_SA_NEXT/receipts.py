"""Summarize source locations. Preserve no public paper or manuscript copies."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json,re
D=Path(__file__).resolve().parent
book=D.parents[1]
root=D.parents[3]
inputs=root/'input/B'
def raw(k,p,format,at):
    data=p.read_bytes()
    return [k,str(p.relative_to(inputs)),format,hashlib.sha256(data).hexdigest(),len(data),'',at]
rows=[]
for k,folder,at in [
('GrothVIHotC2','GrothendieckDER_VI','Electronic ed. 9 November 2001, pp. 52–74. Editorial notes at pp. 56, 58, 60, 65–66, 68.'),
('Hovey1999','Hovey1999','Discussion after Proposition 1.1.8 p. 5, Lemma 1.1.12 pp. 6–7, Lemma 1.2.2(iii) pp. 7–8, Proposition 1.2.3 p. 8, Definition 1.2.4(2),(4) pp. 8–9.'),
('QuillenLinear33','QuillenRetypeset2022','Chapter I, §1 p. 19, path objects. Some symbols in the supplied text are degraded. Compare Hovey for the exact condition.'),
('Maltsiniotis2020','Maltsiniotis2020','Proposition 3.2.3 pp. 159–160, Corollary 3.2.4 p. 160, Proposition 3.2.16 p. 164, Remark 3.2.19 p. 165.'),
('Thomason1980','Thomason1980','CM5 pp. 318–320, Theorem 4.9 p. 321.')]:
    rows.append(raw(k,inputs/'library'/folder/(folder+'.txt'),'Supplied text',at))
rows.append(raw('StacksSplitC2',inputs/'stacks/categories.tex','TeX','Categories §4.36. Example 4.36.1, Definition 4.36.2, Lemma 4.36.3. Tags 02XV, 02XW, 02XX.'))
for i in [*range(104,113),124,130,131,*range(137,176),182]:
    p=inputs/'his_french/157-2'/('157-2_scan%d.tex'%i)
    rows.append(raw('GrothVIHotC2',p,'TeX transcription','VI, manuscript p. %d, scan %d.'%(i-55,i)))
for k,f,at in [
 ('BrownBiloc33',D/'BrownBiloc33.json','Part I, §4, Lemma 1 p. 428 and Lemma 2 pp. 428–429. OCR of selected pages of the author-hosted scan.'),
 ('Cisinski2009LocallyConstant',D/'Cisinski2009LocallyConstant.json','Theorem 3.13 and Remark 3.14, pp. 608–609. Author-hosted journal PDF.'),
 ('Cisinski1999Dwyer',root/'runtime/sources/CisinskiDwyer45.json','Numdam original, pp. 227–229. Construction after Lemma 1.')]:
    meta=json.loads(f.read_text())
    if k=='Cisinski1999Dwyer':
        assert hashlib.sha256(f.with_suffix('').read_bytes()).hexdigest()==meta['sha256']
    rows.append([k,meta['url'],'PDF',meta['sha256'],meta.get('byte_count',meta.get('bytes')),meta['pdf_pages'],at])
with (D/'SOURCE_RECEIPTS.tsv').open('w') as f:
    f.write((book/'records/C2_32/SOURCE_RECEIPTS.tsv').open().readline())
    csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
with (D/'SEARCH.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['utc','path','rows','pattern','hits','ids'])
    for src in ['field/HEXAGON.tsv','our_papers/OUR_PAPERS.tsv','index/LIBRARY.tsv','index/ENTRIES_TOME.tsv']:
        q='fibrant replacement|fine locali[sz]ation|locally constant functors|coarse locali[sz]ation|two insertions|fibrant.replacement'
        table=list(csv.DictReader((inputs/src).open(),delimiter='\t'))
        hits=[next(iter(r.values())) for r in table if re.search(q,str(r),re.I)]
        w.writerow([datetime.now(timezone.utc).isoformat(),src,len(table),q,len(hits),' '.join(hits)])
print(len(rows),'receipts',len(set(r[0] for r in rows)),'keys')
