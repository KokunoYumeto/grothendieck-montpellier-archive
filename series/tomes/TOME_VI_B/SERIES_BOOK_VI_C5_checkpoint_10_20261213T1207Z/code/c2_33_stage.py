from c2_stage import *
import subprocess
u=Path('b/records/C2_33/components')
for name,body in re.findall(r'>>> FILE (\S+) <<<\n(.*?)>>> END \1 <<<',doc(5).split('>>> FILE SA32_FIRST')[0],re.S):
 assert (u/name).parent==u
 if name.endswith('.tsv'):body=body.replace('\xa0'*8,'\t')
 body=body.replace('\xa0',' ')
 if name=='fetch.py':body=re.sub(r"out=Path\('[^']+'\)","out=Path('input/rescd')",body).replace("web.urlopen(url,timeout=30).read()","__import__('subprocess').check_output(['curl','-fsSL','--retry','2',url])")
 if name=='prepare.py':body=body.replace("H=Path('/tmp/SERIES_BOOK_VI')","H=Path('.')").replace("H/'deliverables/SERIES_BOOK_VI/TOME_VI_B'","H/'b'").replace("H/'source_b/index","H/'input/B/index").replace("/workspace/library-files/SERIES_BOOK_VI_build/rescd42","input/rescd")
 (u/name).write_text(body.strip()+'\n')
(u/'power.tex').write_text(doc(3).split('power.tex\n')[1].split('power.tex.freeze')[0].strip().replace('\xa0',' ')+'\n')
print('power',digest(u/'power.tex'))
subprocess.run(['node','qa.js'],cwd=u,stdout=(u/'actual_qa.out').open('w'),check=True)
assert (u/'actual_qa.out').read_bytes()==(u/'qa.out').read_bytes()
