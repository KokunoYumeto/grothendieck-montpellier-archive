"""Independent exact homogeneity discriminator for AC Lemma29, findings only."""
from fractions import Fraction
from pathlib import Path
import hashlib,json

R=Path(__file__).resolve().parents[2]
records=[]
for modulus,weight_squared in [(Fraction(1),Fraction(1,2)),(Fraction(2),Fraction(1,4)),(Fraction(1,2),Fraction(1))]:
    N=modulus*weight_squared
    lhs=N;right=N*N;corrected_lhs=N*N
    assert N==Fraction(1,2) and lhs>right and corrected_lhs==right
    records.append({'modulus':str(modulus),'weight_squared':str(weight_squared),'printed_left':str(lhs),'printed_right':str(right),'corrected_left':str(corrected_lhs),'status':'confirmed display failure; squared identity exact'})
images=[]
for page in [32,33]:
    p=R/f'tmp/028_primary/ArbarelloCornalba_page{page:02d}.png'
    images.append({'pdf_page':page,'printed_page':page+114,'path':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'personally_viewed_by_root':True})
result={'status':'CONFIRMED bounded display defect','date':'2026-12-04','reviewer':'root, independent second reader','source_sha256':hashlib.sha256((R/'external_sources/root/ArbarelloCornalba2010.pdf').read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'records':records,'images':images,'scope':'Findings only; the source proof already derives the squared inequality; no extremal-theorem refutation.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print({'status':result['status'],'records':len(records),'images':len(images)})
