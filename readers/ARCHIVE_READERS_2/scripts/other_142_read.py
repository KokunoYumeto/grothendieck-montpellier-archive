import pathlib,sys,re,csv,json
R=pathlib.Path('archive_work');O=pathlib.Path('final_work');lo=int(sys.argv[1]);hi=int(sys.argv[2]);mode=sys.argv[3] if len(sys.argv)>3 else 'both';hs=list(csv.DictReader((R/'changes/HUNKS.tsv').open(),delimiter='\t',quoting=csv.QUOTE_NONE));op=O/'reports/topology_other_overrides.json';ov=json.loads(op.read_text()) if op.exists() else {}
for n in range(lo,hi+1):
 p=R/'french/142'/f'142_scan{n:03}.tex'
 if not p.exists():continue
 page=p.stem;fr=p.read_text().splitlines();ep=pathlib.Path('translation_other_142_snapshot')/p.name;en=ep.read_text().splitlines();assert len(fr)==len(en)
 for i in range(len(en)):
  if f'{page}:{i+1}' in ov:en[i]=ov[f'{page}:{i+1}']
 print('\n###',page)
 for i,(f,e) in enumerate(zip(fr,en),1):
  if not f.strip():continue
  if mode!='hunks':
   print(i,'FR',f)
   if e!=f:print(i,'EN',e)
 for h in hs:
  if h['page']!=page:continue
  print('HUNK',h['hunk'],'OLD FR',h['French before (line numbers)'],'NOW FR',h['French now (line numbers)'])
  print('BEFORE',h['French before']);old=h['the English now standing there'];print('EN OLD',old)
  if (not old or 'find it' in old or 'find it' in h['English lines']) and h['French before (line numbers)']!='-':
   b=(R/'french_before/142'/p.name).read_text().splitlines();oe=(R/'english/142'/p.name).read_text().splitlines();a,z=map(int,h['French before (line numbers)'].split('-'))
   if len(b)==len(oe):print('BASE EN DIRECT',' ⏎ '.join(oe[a-1:z]))
   else:
    fi=[i for i,x in enumerate(b) if x.strip()];ei=[i for i,x in enumerate(oe) if x.strip()];assert len(fi)==len(ei)
    jj=[j for i,j in zip(fi,ei) if a-1<=i<z];print('BASE EN DIRECT',' ⏎ '.join(oe[min(jj):max(jj)+1]) if jj else '(blank)')
