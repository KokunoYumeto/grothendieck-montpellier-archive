from c2_ch36 import *
D=A/'C2_XIII'
rows=[]
for name,key,url,where in [
 ('hu','HuMakkaiXIII','https://www.numdam.org/item/CTGDC_1994__35_2_99_0.pdf','Theorem 2.1 p.101 and 2.2 p.106'),
 ('ros','RosickyXIII','https://arxiv.org/pdf/2006.03251','Introduction p.1, Example 3.7(2) p.4'),
 ('bourn','BournXIII','https://www.math.muni.cz/~rosicky/papers/malcev5.pdf','Theorems 2.2 and 2.4, Remark 2.5 pp.3–5'),
 ('cell','MakkaiCellXIII','https://arxiv.org/pdf/1304.7572','Theorem 3.2 through Remark 3.8 pp.7–13'),
 ('quillen','QuillenLinear33','https://aareyanmanzoor.github.io/assets/books/homotopical-algebra-dyslexic.pdf','2022 retypesetting. Definition 1.1.1 pp.14–15, Definition 1.1.4 and Lemmas 1.1.1–7 pp.19–25, Theorem 1.1 and Corollaries pp.26–30, Theorem 1.2 p.39, Propositions 1.3.3–5 pp.46–54, Definition 1.5.1 pp.66–67, Propositions 1.5.1–2 pp.70–71.')]:
 p=Path('reading/XIII')/(name+'.pdf');rows.append(dict(key=key,source=url,format='PDF',sha256=digest(p),byte_count=p.stat().st_size,pdf_pages=int(re.search(rb'Pages:\s+(\d+)',subprocess.check_output(['pdfinfo',p]))[1]),pages_or_locus=where))
write(D/'SOURCE_RECEIPTS.tsv',rows)
p=B/'code/c2_sync.py';v=p.read_text();v=v.replace("B/'records/C2_R26_28/R29'):","B/'records/C2_R26_28/R29',"+','.join("B/'records/C2_XIII"+k+"'"for k in ['','_EXACT','_SIZE','_SHIFT','_SUP','_DIAGRAM'])+'):');p.write_text(v)
