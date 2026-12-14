"""C2. Run beside replay.py. Regenerate register candidates from local copies."""
import re,csv,datetime
from pathlib import Path
P=Path(__file__).resolve().parent
B=P.parents[1]; W=P.parents[3]; I=W/'input/B'; L=W/'input/new/txt'
me='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31'
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
def readpat(pat):
    return next(L.glob(pat)).read_text().splitlines()
def parts(s):return re.split(r'\xa0{8}',s)
def table(s):return list(csv.reader((B/(s+'.tsv')).open(),delimiter='\t'))
def save(name,h,rows):
    with (P/(name+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(h)
        for r in rows:
            assert len(r)==len(h),(r,h)
            w.writerow(r)
lab='subsec:sa48-grid'
eid='E:SA32:B-200099'
d1='\n'.join(readpat('03*tex.txt'))
d1old='\n'.join(readpat('06*tex.txt'))
c2=(B/'chapters/32_cocones.tex').read_text()
def block(a):return re.split(r'\\(?:subsection\{Several replacements|paragraph\{Which one-point)',a.split('label{par:sa44-grid}')[1])[0].split()
assert block(d1)==block(d1old)
print('D01 rectangle text 003 and 004 equal. C2 changes',[(a,b) for a,b in zip(block(d1),block(c2)) if a!=b][:14])
print('Only 004 has grid addition:',lab not in d1old and lab in d1)
h,*rs=table('INVENTORY')
r=next(x for x in rs if x[0]=='B-02561')
r0=next(parts(s) for s in readpat('05*INV*') if s.startswith('B-02561'))
r1=next(parts(s) for s in readpat('04*INV*') if s.startswith('B-02561'))
print('D02 prior and later fields changed', [h[i] for i in range(len(h)) if r0[i]!=r1[i]])
save('D02_history',h,[r0,r1])
ev=[parts(s) for s in readpat('02_TOME*') if s.startswith(lab)]
assert len(ev)==2
print('D03 historical',len(ev),'events')
pro=[parts(s) for s in readpat('01_TOME*') if lab in s]
assert len(pro)==1
save('D04_history',table('PROVENANCE')[0],pro)
out=['Verified successive replacements on each disjoint fork and square separately. Weak boundary maps follow by Thomason on opposites. The overlapping generated sieves persist unchanged. Collapsing the square by Hatcher 0.17 gives the next wedge summand. Corrected Xll appendix locator to 157-3/347,349–352.'.replace('Xll','XII'),'Replayed both supplied grid programs with exact JSON agreement and reproduced the rejected three-point corner error. The five higher-dimensional tests gave 20 anchors, 4,004 least-upper-corner checks and 1,017 repeated predecessor occurrences. Independently verified the contraction on 18,270 objects and 120,542 arrows in 558 nonempty interior slices. See records/C2_LATE_GRID.']
ev.extend([[lab,now,me,typ,out[j],eid] for j,typ in enumerate(['targeted proof check','computation or formal certificate'])])
save('CHECK_EVENTS_candidate',table('CHECK_EVENTS')[0],ev)
for i in [4,8,9]:
    assert r1[i].startswith(r0[i]),i
    if i==4:r[i]=r1[i]
    else:
        add=r1[i][len(r0[i]):]
        if add not in r[i]:r[i]+=add
r[8]+=' '+me+', '+now+'. '+' '.join(out)
r[9]=r[9].replace('scans 348–352','157-3, scans 347, 349–352')+' A. Hatcher, Proposition 0.17, p.15. R. Thomason, Proposition 4.3, p.314 and proof pp.315–316.'
r[10]+=' Successive cosieve pushouts keep the remaining adjoints and each such total pushout adds one sphere.'
r[13]+='; prop:six-object-pushout; subsec:sa48-grid'
save('INVENTORY_candidate',h,[r])
pr=pro[0]
pr[2]+='; Allen Hatcher'
pr[3]+='; Hatcher2002'
pr[4]='Appendix to XII, ms. 12–16, 157-3/347,349–352. Thomason, Prop. 4.3 and Cor. 4.4 p.314 and proof pp.315–316. Hatcher, Prop. 0.17 p.15.'
pr[5]+=' The C2 exposition cites the complementary sieve proof and the quotient lemma explicitly.'
pr[6]='Compared French transcripts and Appendix edition with the rectangle, Thomason with both closed Dwyer pushouts, Hatcher with the common CW subcomplex. See records/C2_LATE_GRID/COMPARISON.md.'
pr[7]=me
pr[8]=now
save('PROVENANCE_candidate',table('PROVENANCE')[0],[pr])
mth=[['GrothendieckDerivateursAppendix','XII, Appendix, ms. pp.12–16, 157-3/347,349–352','The two-dimensional rectangle, fork and square, with change in one corner. Chapter 1 corrects the sphere calculation and pushout argument.'],['Thomason1980','Prop.4.3, Cor.4.4 p.314 and proof pp.315–316','Use the nerve comparison for both closed inclusions by passage to opposites. Use preservation of the full complement in its proof.'],['Hatcher2002','Prop.0.17 p.15','In the pushout of nerves, collapse the common square and then compare each summand to its original CW complex.']]
save('METHOD_CREDITS','label precedent locator method status'.split(),[[lab,*s,'Targeted primary text comparison, records/C2_LATE_GRID/COMPARISON.md.'] for s in mth])
save('PROJECT_METHODS','label work date model_with_setting locator method'.split(),[[lab,'DER_XIIapp','2026-11-10','GPT-6 Astra (OpenAI), ChatGPT Pro mode','DER_XIIapp_blocks.tex lines 315–342. DER_XIIapp_report.md lines 3–4.','One replacement with remaining coordinates fixed at sinks gives one S³.'],[lab,'SERIES_BOOK_VI TOME_VI_B','2026-12-11',ev[0][2],'004 D01 lines 7675–7826, D03 lines 803 and 805, D05 lines 859–947.','Simultaneous replacements, persistence across shared predecessors, monotone slice contraction.']])
