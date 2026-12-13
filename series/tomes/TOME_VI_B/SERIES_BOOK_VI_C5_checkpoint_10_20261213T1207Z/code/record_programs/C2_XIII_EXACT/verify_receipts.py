"""Check the retained receipt rows against the local copies in scratch."""
from pathlib import Path
import csv,subprocess,hashlib
root=Path('../../../../').resolve()
work=root/'runtime'/'bpcheck'
files={'BartonXIII':work/'barton.html','MeierXIII':work/'meier.html','CurienXIII':work/'curien2.pdf','WeibelKBook':work/'WeibelII.pdf','QuillenLinear33':root/'reading'/'XIII'/'quillen.pdf'}
for row in csv.DictReader(open('COUNTABLE_SOURCE_RECEIPTS.tsv'),delimiter='\t'):
    k=row['key'];f=files[k];b=f.read_bytes()
    assert len(b)==int(row['byte_count'])
    assert hashlib.sha256(b).hexdigest()==row['sha256']
    if row['format']=='PDF':
        meta=subprocess.check_output(['pdfinfo',str(f)]).decode().splitlines()
        n=next(int(z.split(':')[1]) for z in meta if z.startswith('Pages:'))
        assert n==int(row['pdf_pages'])
    print(k,len(b),'receipt OK')
