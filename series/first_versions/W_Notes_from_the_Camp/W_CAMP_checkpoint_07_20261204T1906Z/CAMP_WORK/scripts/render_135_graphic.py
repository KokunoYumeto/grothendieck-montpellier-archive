from pathlib import Path
import re,fitz
r=Path('/workspace/scratch/177ff9398e5b/HEXAGON_SERIES_W_CAMP');s=(r/'his_french/135/135_scan037.tex').read_text();a=s.split('\\begin{tikzpicture}[x=.02cm,y=-.02cm]')[1].split('\\end{tikzpicture}')[0]
pat=re.compile(r'\\fill\[black!(\d+),even odd rule\]\s*(.*?);',re.S)
parts=[];xs=[];ys=[]
for m in pat.finditer(a):
 val=round(255*(1-int(m[1])/100));paths=[]
 for segment in m[2].split('cycle'):
  coords=re.findall(r'\((-?[\d.]+),(-?[\d.]+)\)',segment)
  if coords:
   xs += [float(x) for x,y in coords]; ys += [float(y) for x,y in coords]
   paths.append('M'+' L'.join(x+','+y for x,y in coords)+' Z')
 parts.append(f'<path fill="rgb({val},{val},{val})" fill-rule="evenodd" d="'+ ' '.join(paths)+'"/>')
left=pat.sub('',a).strip();assert not left,repr(left[:100]);assert len(parts)==2963
svg='<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1300" viewBox="0 0 '+str(max(xs)+1)+' '+str(max(ys)+1)+'">'+'<rect width="100%" height="100%" fill="white"/>'+''.join(parts)+'</svg>'
out=Path('/workspace/scratch/177ff9398e5b/CAMP_WORK/audit/decorative/135_image.png');doc=fitz.open(stream=svg.encode(),filetype="svg")
pdf=fitz.open("pdf",doc.convert_to_pdf())
pix=pdf[0].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False)
pix.save(str(out));print('Rendered all',len(parts),'fill paths;',out)
