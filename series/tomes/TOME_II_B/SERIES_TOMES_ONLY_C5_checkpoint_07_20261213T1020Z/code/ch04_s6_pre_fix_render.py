"""Preserve actual first-build overflow pages before the source correction."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
import fitz
R=Path(__file__).resolve().parents[1]
out=R/'records/layout/ch04_incidence'
receipt=out/'PRE_FIX_OVERFLOW_PAGES.json'
assert not receipt.exists()
result={'utc':datetime.now(timezone.utc).isoformat(),'editions':{}}
for name,pages in [('TOME',[319,320,323]),('TOME_WITH_HIS_TEXT',[324,325,328])]:
    pdf=R/(name+'.pdf'); doc=fitz.open(pdf)
    contents=[i+1 for i,p in enumerate(doc) if 'Appendix: finite purely inseparable descent of incidence' in p.get_text() and i<20]
    selected=sorted(set(pages+contents))
    rendered=[]
    for number in selected:
        path=out/f'{name}_pre_fix_p{number:03d}.png'
        doc[number-1].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save(path)
        rendered.append({'physical_page':number,'printed_page':doc[number-1].get_label(),'file':str(path.relative_to(R))})
    result['editions'][name]={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'rendered':rendered}
(out/'PRE_FIX_BUILD_REPORT.json').write_bytes((R/'records/BUILD_REPORT.json').read_bytes())
receipt.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
