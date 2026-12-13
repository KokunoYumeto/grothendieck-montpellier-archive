import fitz,urllib.request,hashlib
url='https://dml.cz/bitstream/handle/10338.dmlcz/101753/CzechMathJ_31-1981-3_3.pdf'
raw=urllib.request.urlopen(url,timeout=18).read()
assert hashlib.sha256(raw).hexdigest()=='737a6a0e7ecb7e435ec03019ae36832ac630ae15be2eb4b650fe020d48821486'
d=fitz.open('pdf',raw);print(len(d))
for p in [2,3,4,5,6,len(d)-1]:
 print(p,d[p].get_text()[:81])
 d[p].get_pixmap(matrix=fitz.Matrix(1.1,1.1)).save('/tmp/read23_akr'+str(p)+'.png')
