from c2_31 import *
a=[];q=B/'records/C2_RESTRICTION'
for c,scans in [(2,[*range(175,211),214,220,221,223,224]),(4,[385,389])]:
 for k in scans:
  p=Path(f'input/B/his_french/157-{c}/157-{c}_scan{k:03d}.tex')
  a.append(dict(key='GrothVIHotC2'if c==2 else '157-4',source=str(p),sha256=digest(p),pages_or_locus='Transcribed witness at 157-'+str(c)+' scan '+str(k)+'. No claim of facsimile comparison.'))
p=next(Path('input/extra/notes').glob('DER_VI-b*blocks.tex'))
a.append(dict(key='AI-commentary',source=str(p),sha256=digest(p),pages_or_locus='VI, pp.123–130, in particular lines 892–985. Project commentary, separate from human inputs.'))
for x in json.loads((q/'second/sources.json').read_text()):
 if x['key']not in ['Groth2012v2','Cisinski2009LocallyConstant','NunesWk27']:continue
 a.append(dict(key=x['key'],source=x['url'],sha256=x['sha256'],pages_or_locus={'Cisinski2009LocallyConstant':'Cor.3.8, Prop.3.10, Cor.3.11, Thm.3.13 pp.607–608','Groth2012v2':'Theorem 1.34 pp.24–25.','NunesWk27':'Remark 6.16 p.26.'}[x['key']]))
write(q/'SOURCE_RECEIPTS.tsv',a)
