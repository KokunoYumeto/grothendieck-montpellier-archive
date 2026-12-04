from pathlib import Path
import csv
ROOT=Path('/workspace/scratch/177ff9398e5b/CAMP_WORK')
def commit(c,rows,body,flags=()):
 c=str(c)
 with (ROOT/'records'/('READING_'+c+'.tsv')).open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(['cote','page_file','what_the_page_does','main_statement','section_or_why'])
  for n,a,b,s in rows:w.writerow([c,f'{c}_scan{n:03}.tex',a,b,s])
 (ROOT/'READING'/(c+'.md')).write_text(f'# Cote {c}\n\nFull supplied French pages read beside the available English by GPT-6 Astra, middle-cote reader, 4 December 2026. Semantic records composed after reading.\n\n'+body+'\n')
 if flags:
  with (ROOT/'records'/('FLAGS_'+c+'.tsv')).open('w',newline='') as f:
   w=csv.writer(f,delimiter='\t');w.writerow(['cote','page_file','line','transcription','likely_reading','why','confidence'])
   for n,line,a,b,why,conf in flags:w.writerow([c,f'{c}_scan{n:03}.tex',line,a,b,why,conf])
 print('Committed',c,len(rows),'read pages')
