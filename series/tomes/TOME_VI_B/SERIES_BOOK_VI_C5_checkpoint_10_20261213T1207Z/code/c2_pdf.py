import fitz,sys,statistics,collections,re,json,shutil,hashlib,math
from PIL import Image,ImageDraw
from pathlib import Path
from datetime import datetime,timezone
B=Path('b')
def sha(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
t=sys.argv[1];dest=B/'records'/sys.argv[2];dest.mkdir(exist_ok=True)
p=B/(t+'.pdf');f=fitz.open(p);r=1 if t.startswith('TOME_') else 0
meta={'file':p.name,'sha256':sha(p),'pages':len(f),'at':datetime.now(timezone.utc).isoformat()}
log=(B/(t+'.log')).read_text()
meta['bad_log']=[l for l in log.splitlines() if re.search(r'^!|undefined|Missing character|Label\(s\)|Rerun to get|multiply defined|Error:',l,re.I)]
meta['overfull']=list(re.findall(r'Overfull .[hv]box \(([0-9.]+)pt',log))
aux=(B/(t+'.aux')).read_text()
from c2_labels import aux_labels
labels=aux_labels(aux)
meta['num_labels']=len(labels)
keys=[]
for chapter in sys.argv[3:]:
 keys+=re.findall(r'\\label\{([^}]+)\}',(B/'chapters'/(chapter+'.tex')).read_text())
meta['missing_labels']=sorted(set(keys)-set(labels))
(dest/(t+'.labels.tsv')).write_text('label\tnumber\tpage\n'+''.join('%s\t%s\t%s\n'%(k,*labels[k])for k in keys if k in labels))
xs=collections.Counter();maxima=[];images=[];empty=[];ends=0
m=14;n=15;tile=(72,102)
def finish(im,base,last,tag):
 path=dest/(t+'-%s-%04d-%04d.jpg'%(tag,base,last));im.save(path,quality=86,optimize=True)
 images.append(dict(start=base,end=last,file=path.name,sha256=sha(path)))
def pix(pg,width):
 zoom=width/pg.rect.width;x=pg.get_pixmap(matrix=fitz.Matrix(zoom,zoom),colorspace=fitz.csGRAY,alpha=False)
 return Image.frombytes('L',(x.width,x.height),x.samples)
def small(pg):
 return pix(pg,144).resize(tile,Image.Resampling.LANCZOS)
for i,pg in enumerate(f):
 if i%(m*n)==0:
  sheet=Image.new('L',(m*(tile[0]+2),n*(tile[1]+2)),176);start=i+1
 j=i%(m*n);sheet.paste(small(pg),((j%m)*(tile[0]+2),(j//m)*(tile[1]+2)))
 if j==m*n-1 or i+1==len(f):finish(sheet,start,i+1,'all')
 vals=[l['bbox'][2] for b in pg.get_text('dict',flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES)['blocks']for l in b.get('lines',[])]
 if not vals:empty.append(i+1)
 xs.update(round(x,1)for x in vals);ends+=len(vals)
 maxima.append((i+1,len(vals),max(vals,default=0),vals))
edge=xs.most_common(1)[0][0]
meta.update(lines=ends,edge=edge,maximum_end=max(q[2] for q in maxima),no_text=empty,violations=[(i,n,y,x)for i,n,y,vals in maxima for x in vals if x>edge+4])
(dest/(t+'.edges.tsv')).write_text('pdf_page\tlines\tmax_line_end\tlines_beyond_4pt\n'+''.join('%s\t%s\t%.4f\t%s\n'%(i,n,y,sum(x>edge+4 for x in vals))for i,n,y,vals in maxima))
target=[1,25,149,340,591,613,614,863,1087,1272,1503,len(f)-1]
front=next((i+1-int(labels[k][1]) for k in keys[:1] for i in range(len(f)) if False),0)
# Read physical page destinations from the PDF link tree, in printed order.
chapters=[(name,k) for level,name,k,*_ in f.get_toc() if level==1 and k>=1]
meta['end_chapters']=chapters[-9:]
target=sorted(set(target+([1664,1665,1666,1684,1685,1686] if len(sys.argv)>5 else [])+[k for nm,k in chapters[-8:]]+[k for k in range(max(1,len(f)-154),len(f)-20,14)]))
for y in range(0,len(target),6):
 sub=target[y:y+6]; im=Image.new('L',(3*408,2*598),195)
 for i,k in enumerate(sub):
  x=pix(f[k-1],402);cx=(i%3)*408;cy=(i//3)*598;im.paste(x,(cx,cy));ImageDraw.Draw(im).text((cx+4,cy+580),str(k),fill=0)
 finish(im,sub[0],sub[-1],'detail');images[-1]['sample']=sub
meta['images']=images
for ext in ['pdf','log','aux','bbl','blg','toc','out']:
 a=B/(t+'.'+ext)
 if a.exists():shutil.copy2(a,dest/a.name)
assert sha(dest/p.name)==sha(p)
(dest/(t+'.json')).write_text(json.dumps(meta,indent=2))
print({k:v if k!='violations' else v[:8]for k,v in meta.items()if k!='images'},flush=True)
