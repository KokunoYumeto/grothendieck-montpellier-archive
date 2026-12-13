"""Materialize only three exact selected passages from the verified source ZIP.
The selection and commentary were written during the outage, then byte-bound
against restored source members. No original transcription is modified.
"""
from pathlib import Path
import csv,hashlib,json,re,zipfile,datetime
R=Path(__file__).resolve().parents[1];REC=R/'records/C2_INTEGRATION'
SOURCE=Path('/tmp/series_book_i_c2/recovery/TOME_I_A.zip')
NATIVE=R.parent/'records/C2/CLOUD_RECOVERY_20261211T0500Z/A_visual_HIS.native.txt'
text=NATIVE.read_text();now=datetime.datetime.now(datetime.timezone.utc).isoformat()
selections=[('A42_NETWORK_GERMS','42','42_scan004.tex',2,8,'Compatible germs and the role of the local injectivity hypothesis.'),('A22_DIFFERENTIAL_COORDINATES','22','22_scan025.tex',3,16,'Ordinary coefficient differentials: the direct sum versus the product.'),('A34_ARBITRARY_VALUATION','34','34_scan081.tex',15,15,'The unrestricted valuation choice and the exact assertion repaired by the checked counterexample.')]
rows=[];receipt=[];supported={'uline','deleted','inserted','unsure','illegible'}
with zipfile.ZipFile(SOURCE) as z:
 for pid,cote,name,a,b,why in selections:
  block=text.split('Passage '+pid,1)[1]
  comment=block.split('Commentary for the printed reader:\n',1)[1].split('\n\n',1)[0].strip()
  if pid=='A22_DIFFERENTIAL_COORDINATES':
   comment=comment.replace('The proof below also explains the finite-dimensional adjustment that first kills the values $D(t_j)$.','The proof below uses the equivalent coordinate argument: it chooses new basis directions outside the finite supports of the parameter derivatives and of the coefficients already chosen.')
  rows.append(dict(id=pid,cote=cote,page_file=name,first_line=a,last_line=b,why=why,commentary=comment))
  pieces={};entry={'id':pid,'cote':cote,'page_file':name,'first_line':a,'last_line':b,'selections':{}}
  for kind,marker,end in [('his_french','French text, exactly as read:\n','\n\nAligned English'),('his_english','Aligned English, exactly as read:\n','\n\nCommentary')]:
   member=f'{kind}/{cote}/{name}';raw=z.read(member);ls=raw.decode().replace('\r\n','\n').split('\n');selected='\n'.join(x for x in ls[a-1:b] if not x.lstrip().startswith(('%','\\scanpage')))
   old=block.split(marker,1)[1].split(end,1)[0].strip();assert selected.strip()==old,(pid,kind,'native/source mismatch')
   pieces[kind]=selected
   entry['selections'][kind]={'member':member,'member_sha256':hashlib.sha256(raw).hexdigest(),'selected_utf8_sha256':hashlib.sha256(selected.encode()).hexdigest(),'line_count':b-a+1,'matches_preserved_native_text':True}
  # Unknown commands are not silently dropped: only the five supplied archive
  # marks are defined by the narrow adapter; TeX's halt-on-error is retained.
  head='Grothendieck, cote '+cote+', '+name[:-4].replace('_',r'\_')+', lines '+str(a)+'--'+str(b)+r'. Supplied transcription and aligned English: \url{https://github.com/KokunoYumeto/grothendieck-montpellier-archive}'
  intro=''
  if pid=='A22_DIFFERENTIAL_COORDINATES':intro=r'''For the next passage put $A=K[[t_1,\ldots,t_n]]$. From a hypothetical splitting one obtains a derivation $D:A\to A\otimes_K\Omega_{K/k}$ restricting to the coefficient differential. Replacing it by $D-\sum_jD(t_j)\partial/\partial t_j$ kills all parameter derivatives and preserves that restriction. This explains the opening fragment in the quoted page; the full proof below gives an equivalent coordinate argument.

'''
  content=intro+r'\begin{hisblock}{'+head+'}\n'+r'\begin{hisfrench}'+'\n'+pieces['his_french']+'\n'+r'\end{hisfrench}'+'\n'+r'\begin{hisenglish}'+'\n'+pieces['his_english']+'\n'+r'\end{hisenglish}'+'\n'+r'\end{hisblock}'+'\n'+r'\begin{hiscommentary}'+'\n'+comment+'\n'+r'\end{hiscommentary}'+'\n'
  (R/'his'/f'{pid}.tex').write_text(content);entry['generated_sha256']=hashlib.sha256(content.encode()).hexdigest();receipt.append(entry)
with (R/'HIS_PASSAGES.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['id','cote','page_file','first_line','last_line','why','commentary'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
front=text.split('8. Proposed HIS_FRONT.tex\n',1)[1].split('\n\n9.',1)[0].strip()+'\n'
front+=r'''\par\smallskip
In the passages, a stroke marks a cancellation, angle brackets an insertion,
and a superscript question mark an uncertain reading. All supplied alternatives
are retained, separated by their original vertical bar. The label ``illeg.''
retains the supplied count or description. The edition does not choose among
uncertain alternatives. The rendering adapter implements only these five marks.
'''
(R/'HIS_FRONT.tex').write_text(front);(R/'his/front.tex').write_text(front)
for name,anchor,pid in [('02_networks.tex',r'Write \(x\rightsquigarrow z\)','A42_NETWORK_GERMS'),('07_power_series.tex',r'\paragraph{Proof claim: Grothendieck\'s coefficient-map obstruction.}','A22_DIFFERENTIAL_COORDINATES'),('11_valuation.tex',r'\begin{proposition}[An arbitrary choice can fail; the Gauss choice works]','A34_ARBITRARY_VALUATION')]:
 p=R/'chapters'/name;s=p.read_text();marker='\\hispassage{'+pid+'}'
 if marker not in s:
  if name=='07_power_series.tex':anchor="\\paragraph{Proof claim: Grothendieck's coefficient-map obstruction.}"
  assert anchor in s,(name,anchor);s=s.replace(anchor,marker+'\n\n'+anchor,1);p.write_text(s)
p=R/'READING_FLAGS.tsv'
with p.open(newline='') as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;flags=list(r)
if not any(x['cote']=='34' and x['page_file']=='34_scan081.tex' and x['line']=='15' for x in flags):
 flags.append({'cote':'34','page_file':'34_scan081.tex','line':'15','transcription_has':r"donc l'image de $I' \to I$ est d'indice fini dans $V$",'likely_reading':r"donc l'image de $I' \to I$ est d'indice fini dans $I$",'why':'The image of the displayed homomorphism has index in its target group I, whereas V is the valuation ring. Internal mathematical indication only: no handwritten scan has been inspected in this continuation, and the text of record remains unchanged.','how_sure':'likely'})
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(flags)
(REC/'HIS_EXACT_SELECTION_RECEIPT.json').write_text(json.dumps({'at':now,'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2; integrate_tome_a','native_source':str(NATIVE.relative_to(R.parent)),'native_sha256':hashlib.sha256(NATIVE.read_bytes()).hexdigest(),'source_zip_sha256_verified_by_restore':'797c8f33f9f050137d04e9c9c87b5da969c2c8b716ecfaf1702f35553fbb7e2f','selections':receipt,'source_words_modified':False,'commentary_change':'A22 now accurately names the coordinate-avoidance proof actually printed below; its explicit preamble proves the equivalent adjustment that kills parameter derivatives.','new_independent_mathematical_check':False,'build_and_visual_pass':False,'limit':'Selection and binding only; typography and final PDF review are separate.'},ensure_ascii=False,indent=2)+'\n')
print('Three exact passages materialized; no source-word change; build/visual pending.')
