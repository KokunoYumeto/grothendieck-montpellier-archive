"""Prepare candidate tables only. No changes to the central registers."""
from pathlib import Path
import csv,datetime,json,hashlib
folder=Path(__file__).resolve().parent
b=folder.parents[2]
root=next(d for d in b.parents if (d/'input'/'B'/'index'/'ENTRIES_TOME.tsv').exists())
src=root/'input'/'B'
def load(path):
    with path.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def write(name,rows):
    with (folder/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
I={row['row_id']:row for row in load(b/'INVENTORY.tsv')}
E={r['eid']:r for r in load(src/'index'/'ENTRIES_TOME.tsv') if r['eid'].startswith('E:SA32:B-item-')}
prev=load(b/'READING_FLAGS.tsv')
assert any(d['page_file']=='157-4_scan100.tex' and d['line']=='23' for d in prev)
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind37'
date=datetime.datetime.now(datetime.timezone.utc).isoformat()
notprinted='not printed, nonmathematical record'
r='par:xiv-readings'
s='prop:size13-slices'
f='prop:xiv-fibres'
rows=[]
events=[]
findings=[]
def add(i,loc,stmt,why,labels='',status='known, cited'):
    ident='B-%05d'%i
    d=I[ident].copy()
    sid=d['source_id']
    rec=json.loads(E[sid]['text'].strip().rstrip(','))
    assert sid=='E:SA32:B-item-'+str(197366+i) and rec['id']=='SA32-'+str(197366+i)
    assert rec['statement']==d['source_title']
    primary=labels.split(',')[0] if labels else 'not printed'
    if primary==s: place='Chapter 36, 36.23'
    elif primary==f: place='Chapter 37, One fibre in three forms'
    elif primary==r: place='Chapter 37, From the squares to the factorization sequence'
    else: place='Chapter 37, documentary apparatus'
    if not labels: status=notprinted
    credit='Alexander Grothendieck, Montpellier 157-4. SA32 '+rec['id']+', K157-4-'+('07' if i<=3276 else '08')+'.'
    if i in (3293,3294):credit+=' Künzer, Malgoire and Maltsiniotis, XIV, 7 October 2010 edition, p. 6.'
    if i==3268:credit+=' Suspension and loop adjunction as in Groth 2013, Prop. 3.17, cited in §37.1.'
    check=f'{who}, {date}. Source comparison, records/C2_Q_BLIND/reading/FINDINGS.tsv.'
    d.update(statement=stmt,place=place,printed_label=primary,status=status,checks=check,credited_to=credit,
             reason='Montpellier 157-4, '+loc+'. '+why,processing_state='Adjudicated at stated scope',printed_components=labels)
    rows.append(d)
    findings.append(dict(row_id=ident,source_id=sid,locator=loc,reading=stmt,action=why))
    events.append(dict(statement_id=primary if labels else sid,date=date,who=who,type='targeted proof check',
                       outcome='Reading and scope check. '+loc+'. '+stmt+' '+why,original_statement_id=sid))
add(3257,'098–105, particularly 104:4–16 and 105:13, 106, 108–114',
    'XIII ends with a claimed implication, a proposed change of rank and an unfinished Lemma 3. The cover of XIV precedes four circled sheets interleaved with three typescripts.',
    'The comparison lemma stops before specifying its maps. The separate leaves 109, 111 and 113 complete no argument. See Chapter 36, 36.22–24 for the mathematical scope.')
add(3264,'110:41–43, 112:16,20',
    'The boxed eighteen is followed by a question proposing twelve. Neither count is asserted here.',
    'Both alternatives occur on the image. The two question marks on the next drawing concern maps, independently of this count.',r)
add(3266,'100:21–31, XIII p. 93',
    'The monotone projection from the poset of bounded filtered subcategories has target I.',
    'Its fibres are specified for i in I. The first order test is comparison of i and j. Reuse the existing reading flag at 100:23.',s)
add(3267,'102:18 and 103:6–9, XIII pp. 95–96',
    'The hypothesis on the resumed index is largeness of I over π.',
    'The final occurrence of I on p. 95 is written like the first. The display on p. 96 repeats the case with π. Preserve the literal form on the former page.',s)
add(3268,'108:35, 110:32–35,54–61 and 112:16,24–26,46–48,57',
    'Under the chosen degree convention adjunction gives i+j+k. The two induced maps are r₁ from X₂₁ and r₀ from X₁₂.',
    'The lower square on 112 identifies q₁ as the map to X₁₀. This fixes the types for both fibres. It leaves the ink of the lower grid and its two question marks intact.',f+', sec:xiv-fibres','proved under the hypotheses of the printed statement')
add(3269,'109, A 3, second paragraph, K157-4-07 S04a',
    'The typed occurence has a single r. The usual spelling is occurrence.',
    'Reused prose outside the mathematical page transcriptions. Preserve the typescript.')
add(3270,'109, A 3, second paragraph, K157-4-07 S04b',
    'The typescript shows aigüë. Either aiguë or aigüe would use one diaeresis.',
    'The witness does not choose between the two normalizations. No change is proposed to the source.')
add(3271,'111, typed p. 422, second paragraph, K157-4-07 S04c and K157-4-07_2 S07',
    'The typed rattrapper corresponds to rattraper.',
    'Both spellings under review on this page occur inside the long second paragraph. This corrects the paragraph locator in the first note.')
add(3272,'111, typed p. 422, second paragraph, K157-4-07 S04d and K157-4-07_2 S08',
    'The typed first-person present me résouds corresponds to me résous.',
    'The d before s is present. The occurrence precedes the final paragraph, contrary to the first note’s locator.')
add(3275,'109, A 3, last two paragraphs and 113, A 2, opening',
    'The pages name Récoltes et Semailles and the Promenade. The May and June indication refers to the preceding year.',
    'The added second month and the relative date concern the letter. No date for the mathematical drawings or external edition match follows.')
add(3276,'098:10–27, 100:12–17, 104:6,12, XIII pp. 91, 93, 97',
    'Accessibility enters the closure proof through a specific hypothesis on the objects at the bounded stage.',
    'The note on p. 97 distinguishes the implication b to a from the stronger closure argument. It supplies no deduction from bare derivator axioms or resolution of the background register question.',s,'proved under the hypotheses of the printed statement')
add(3277,'115, 117:6–8, 124:6–8, 125–126, 127:7–13 and 131:5–15',
    'The reused page 423 is separate. The tentative square axioms precede XV and its proposed transfinite construction.',
    'The cover of XV begins a new discussion. Formula (1.14) describes iteration and (1.15) gives the first-stage requirement. No first-stage construction is inferred from their announcement.')
add(3286,'125:3–7, 126:3–17, 136:8, 154:11, 169:20–21, 199:3–5, 231:5, 242:8 and 244:6–8',
    'The cover references lead to Theorem 1 on p. 10, Theorem 8.4 on p. 105 and the revision of localizer axioms on p. 116.',
    'The opening and closing pages 43 and 73 concern accessible parts. The terminal number in the localizer range remains uncertain. The question on the title sheet proves no theorem.',r)
add(3287,'117:19–22, 129:13,16,24,29,35–44, 130:20–26 and 131:5',
    'The second base leg is p₂. The transition starts at Xα(f) and is i₁(pα(f)). The compatible pβ(f) induce the map from the colimit at a nonzero limit ordinal.',
    'The first successor display also needs iα(f) in the composite. Formula (1.14) confirms the transition. The universal property in the slice gives the limit-stage statement.',r,'proved')
add(3292,'127:16–17,26,29,39, 128:8,19–20,28–37 and 129:4,13',
    'The revised notation separates the object Xα from the arrow iα. The shorthand Σα with superscript C₀ remains uncancelled on p. 2.',
    'The transposition marks and revisions occur locally. No uniform substitution is warranted.')
add(3293,'124:8, XIV p. 8, 058:4,8, XIII p. 51 and XIV 2010 edition p. 6',
    'The editors read quillénisable. The manuscript reference to XIII p. 51 supports that reading.',
    'The definition there concerns diagram categories and its margin singles out finite posets. The adjoining qualification about uniformity is cancelled. The exact hand remains less certain than the reference.',r+', par:xiv-two')
add(3294,'123:4, XIV p. 7, 131:24,29 and 132:5–8, XV pp. 5–6',
    'The edition reads additive. The sum on XV p. 5 is the pushout explicitly called a somme amalgamée on the next page.',
    'The intervening correction strokes and abbreviated word do not support a diagnosis of spelling errors. The additive interpretation is tested separately in Chapter 37.')
assert len(rows)==len(events)==17
write('INVENTORY_candidate.tsv',rows)
write('CHECK_EVENTS_candidate.tsv',events)
write('FINDINGS.tsv',findings)
print(len(rows),date)
flags=[]
def flag(n,l,old,new,why,c='likely'):
    row=dict(cote='157-4',page_file='157-4_scan%03d.tex'%n,line=str(l),transcription_has=old,likely_reading=new,why=why,how_sure=c)
    assert (src/'his_french'/'157-4'/row['page_file']).read_text().splitlines()[l-1]
    assert all(d==row for d in prev if d['page_file']==row['page_file'] and d['line']==row['line'])
    flags.append(row)
flag(102,18,'I grand devant I','I grand devant π','The final letter resembles I. The same case resumes on XIII p. 96, scan 103:6–9 with π.')
flag(108,35,'Different candidates for the loop exponent and the final degree','Use the same k in the loop exponent and i+j+k.','The two shifts contribute j and k by the suspension and loop adjunction. The blackened letters remain uncertain.','certain for the formula')
flag(110,34,'X₀₀ or X₁₀ and q₀ or q₁ at the left of X₁₁','X₁₀ and q₁','The rightward comparison with the two factors on line 49 and the lower square on 112:46–48 determine the source of p₀ and the map to it.')
flag(110,59,'Z(r₁) in X₂₂ or X₂₁ and Z(r₂) or Z(r₀) in X₁₂','Z(r₁) in X₂₁ and Z(r₀) in X₁₂','The sources in lines 33–34, the inclusions on lines 56–57 and the span on line 61 give these types. Keep the overwritten subscripts as written.')
flag(112,57,'X₂₀ or X₂₂ in the upper right of the last grid','X₂₂ if this is the common fibre corner','The comparison on line 16 and the relative position in the array on 110:33 suggest this reading. No global redrawing is justified.','possible')
flag(117,20,'p₁ on both legs to Y₀','p₂ from Y₂ to Y₀','The next sentence on XIV p. 1 names p₁ and p₂ separately. See also the labels on scan 119:17–18.')
flag(123,4,'additife, additive or additif','additive','The 7 October 2010 edition, p. 6, prints additive. The termination after the inserted category symbol shows correction strokes.')
flag(124,8,'quarrinable, quarrable or quarrifiable','quillénisable','The 2010 edition p. 6 prints this word. XIII p. 51, scan 058:4,8 defines the condition and singles out finite posets. The adjacent uniformity phrase is cancelled.')
flag(126,7,'inaccessibles or accessibles','accessibles','The reference starts at XV p. 43, scan 169:20–21, on accessible parts. The last corollary at p. 73, scan 199:3, still concerns that subject.')
flag(126,11,'116 or 146 followed by a doubtful upper endpoint','116 as the first page','XV p. 116, scan 242:8 begins the revision of the notation for localizer axioms. The upper endpoint is left unresolved.')
flag(129,13,'iα(p) as the first map applied in the successor formula','iα(f)','The starting map in the diagram immediately below is iα(f). The object to which the next step applies is Xα(f).')
flag(129,24,'i₁(iα(f)) in (1.12) and again on line 29','i₁(pα(f))','The source must be Xα(f), as on line 16 and in (1.14), XV p. 5, scan 131:5.','certain in context')
flag(129,38,'limite projective des pα′(f)','The map from the inductive colimit induced by the compatible pα′(f).','The objects on line 35 form a direct system over Y. Scan 130:26 uses filtered colimits in the fibres of the target functor.','certain in context')
flag(131,29,'sommes algamées','sommes amalgamées','The display on line 24 forms X amalgamated with B over A. Scan 132:5–8 names this pushout explicitly. The handwritten contraction alone does not establish a spelling error.')
write('READING_FLAGS_candidate.tsv',flags)
print('flags',len(flags))
