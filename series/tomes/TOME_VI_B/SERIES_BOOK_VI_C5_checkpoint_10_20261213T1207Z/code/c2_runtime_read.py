"""Use downloaded documents only in local scratch. Log each response and digest."""
from pathlib import Path
import subprocess,hashlib,json,sys,concurrent.futures,re
import fitz
from c2_runtime_bib32 import candidate,folder
w=Path('runtime/sources')
w.mkdir(parents=True,exist_ok=True)
url={}
for k,(line,bib) in candidate.items():
 m=re.search(r'url\s*=\s*\{([^{}]+)\}',bib)
 if m:url[k]=m[1].replace('arxiv.org/abs','arxiv.org/pdf')
url.update(KKprinted='https://d-nb.info/1328192814/34',Cohn45='https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cohnfr.pdf',Lazard45='https://www.numdam.org/item/BSMF_1969__97__81_0.pdf',DKLT47='https://arxiv.org/pdf/math/0111283v1',SchwedeShipleyFB42='https://msp.org/agt/2003/3-1/agt-v3-n1-p11-p.pdf',BR44='https://arxiv.org/pdf/1010.1488',BHS44='https://arxiv.org/pdf/2106.16011',Matsuda46='https://www.jstage.jst.go.jp/article/bfsiu1968/9/0/9_0_1/_pdf',Bass44='https://www.ams.org/journals/tran/1960-095-03/S0002-9947-1960-0157984-5/S0002-9947-1960-0157984-5.pdf',GildenhuysStrebel47='https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BA578748C6209495EBBBFB13222A75AF/S0008439500065619a.pdf/on_the_cohomological_dimension_of_soluble_groups.pdf')
url.update({'tag'+t:'https://stacks.math.columbia.edu/tag/'+t for t in '04VB 00GH 00H9 062D 058G 00DV 00LY 00M7 001P 0G8M 05CU 00NX 00OQ 00NN 07NB 00IA 0BNF 019G 019J 019T 00HQ 00DS 062F 06XP 00DB'.split()})
url['kerodon00S6']='https://kerodon.net/tag/00S6'
def get(item):
 k,u=item
 dest=w/k
 p=subprocess.run(['curl','-fsSL','-o',str(dest),'-w','%{http_code}\t%{url_effective}','--max-time','35',u],capture_output=True,text=True)
 d={'key':k,'url':u,'response':p.stdout,'error':p.stderr.strip(),'sha256':'','bytes':0,'pdf_pages':0}
 if p.returncode==0:
  d['sha256']=hashlib.sha256(dest.read_bytes()).hexdigest()
  d['bytes']=dest.stat().st_size
  if dest.read_bytes()[:4]==b'%PDF':
   try:
    pdf=fitz.open(dest,filetype='pdf')
    d['pdf_pages']=len(pdf)
    (w/(k+'.txt')).write_text('\f'.join(pg.get_text().replace('\f',' ').replace('\0','') for pg in pdf))
   except Exception as e:d['error']=str(e)
 print(k,d['bytes'],d['pdf_pages'],d['error'][:70],flush=True)
 (w/(k+'.json')).write_text(json.dumps(d,indent=1))
 return d
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(6) as pool:
  list(pool.map(get,url.items()))
alternates=dict(BassALT='https://www.academia.edu/26161294/Finitistic_Dimension_and_a_Homological_Generalization_of_Semi_Primary_Rings',KSSjournal='https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805806933149892610-1805806933149892610-78daceb2945f69608cdc99da0ede171f.pdf',BRjournal='https://link.springer.com/content/pdf/10.1007/s00209-013-1265-3.pdf',CohnALT='https://www.maths.ed.ac.uk/~v1ranick/papers/cohnfr.pdf',CohnALT2='https://www.maths.ed.ac.uk/~v1ranick/papers/cohnfr.pdf?download=1',SSALT='https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/schwede-shipley2.pdf',HochsterALT='https://www.math.lsa.umich.edu/~hochster/711F06/L10.18.pdf',HochsterALT2='https://websites.umich.edu/~hochster/711F06/L10.18.pdf',KKALT='https://www.degruyter.com/document/doi/10.1515/ans-2011-0106/pdf',KKALT2='https://d-nb.info/1328192814/34#page=1')
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(get,alternates.items()))

# Links added in later retrieval batches.
supplemental={
  "BHSjournal": "https://www.academia.edu/129232019/Stratification_and_the_comparison_between_homological_and_tensor_triangular_support",
  "Bousfield1975Integral": "https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/AKB-Spaces.pdf",
  "CisinskiCatLRChains29": "https://cisinski.app.uni-regensburg.de/CatLR.pdf",
  "GoerssJardine22": "https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Goerss-Jardine2.pdf",
  "GrothendieckDerivateursXVI": "https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/der-ch16.pdf",
  "HSFB42": "https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/HS.pdf",
  "Hatcher2002": "https://pi.math.cornell.edu/~hatcher/AT/AT.pdf",
  "HatcherSerreSS": "https://pi.math.cornell.edu/~hatcher/SSAT/SSch1.pdf",
  "Lurie2009HigherTopos": "https://www.math.ias.edu/~lurie/papers/HTT.pdf",
  "LurieHA2017": "https://www.math.ias.edu/~lurie/papers/HA.pdf",
  "MazelGee2019Universality": "https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/mazel-gee19.pdf",
  "XII": "https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIb-012.pdf",
  "XIIApp": "https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIapp-19-06-03.pdf",
  "XIIc": "https://webusers.imj-prg.fr/~georges.maltsiniotis/groth/ps/Der-ChXIIc-30-03-03.pdf",
  "tag00M0": "https://stacks.math.columbia.edu/tag/00M0",
  "tag00M5": "https://stacks.math.columbia.edu/tag/00M5"
}
if __name__=="__main__":
 with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(get,supplemental.items()))
