from pathlib import Path
from collections import Counter,defaultdict
import csv,json,re,sys
csv.field_size_limit(2**24)
base=Path('b/records/C2_BLIND31')
dir32=Path('b/records/C2_32')
def read(path):
    with open(path) as h:return list(csv.DictReader(h,delimiter='\t'))
idx={r['eid']:r for r in read('input/B/index/ENTRIES_TOME.tsv') if r['eid'].startswith('E:SA32:')}
prior={r['row_id']:r for r in read('b/INVENTORY.tsv')}
allrows=read(dir32/'INVENTORY_candidate.tsv')
rows={x['row_id']:x for x in allrows if x['place'].split()[-1] not in ('10','11','19')}
proven=read(dir32/'PROVENANCE_candidate.tsv')
checks=read(dir32/'CHECK_EVENTS_candidate.tsv')
tex=(dir32/'32_cocones.tex').read_text()
alltex=list(Path('b/chapters').glob('*.tex'))+[dir32/'32_cocones.tex',Path('b/records/independent_POG41/chapter.tex')]
labels=defaultdict(set)
for f in alltex:
    content=f.read_text()
    for m in re.finditer(r'\\label\{([^}]+)\}',content):
        labels[m[1]].add((f.name,content[:m.start()].count('\n')+1))
sec={}
for n,section in enumerate(tex.split('\\section{')[1:],1):
    for label in re.findall(r'\\label\{([^}]+)\}',section): sec[label]=n
ev=defaultdict(list)
for i,e in enumerate(checks,2):
    ev[e['original_statement_id']].append((i,e['statement_id']))
def get_json(v):
    try:return json.loads(v.strip().rstrip(','))
    except ValueError: return {}
metadata={id:get_json(idx[v['source_id']]['text']) for id,v in rows.items()}
def norm(s):return re.sub(r'\s+','',s or '')
def pages(d):
    out=[]
    if isinstance(d.get('scans'),dict):return [r for c,ss in d['scans'].items() for r in pages(dict(cote=c,scans=ss))]
    for no in d.get('scans',[]):
        path=Path('input/B/his_french')/d['cote']/f"{d['cote']}_scan{int(no):03d}.tex"
        out.append((int(no),path))
    return out
def original_label(d):
    return d.get('his_words',d.get('his_statement',''))
def preflight():
    for fld in ['row_id','source_id','statement','source_title']:
        print('duplicate '+fld,[(k[:80],v) for k,v in Counter(x[fld] for x in allrows).items() if v>1][:25])
    print('metadata',len(metadata),Counter(d.get('cote') for d in metadata.values()))
    for i,d in sorted(metadata.items()):
        v=rows[i]
        if not d:print(i,idx[v['source_id']]['text'][:100]);continue
        if not all(norm(prior[i][a])==norm(v[a]) for a in ['source_id','source','kind','source_title']):print(i,'prior mismatch')
        if norm(v['source_title'])!=norm(d['statement']): print(i,'title mismatch',v['source_title'][:50],d['statement'][:50])
        if not ev[v['source_id']]: print(i,'no event')
        if any(not p.is_file() for _,p in pages(d)):print(i,'missing',[(s,p.name) for s,p in pages(d) if not p.is_file()])
        if v['printed_label']!='not printed' and v['printed_label'] not in v['printed_components'].split():print(i,'missing label in component')
        for t in v['printed_components'].split():
            if not labels[t]:print(i,'label absent',t)
        if not any(sec.get(t,0)==int(v['place'].split()[-1]) for t in v['printed_components'].split()) and v['printed_components']:
            print(i,'place lacks printed components',v['place'],v['printed_components'])
    print('Events',sum(len(ev[x['source_id']]) for x in rows.values()))
    print('Duplicate check rows',Counter(tuple(x.values()) for x in checks).most_common(1)[0][1])
    print('Duplicate provenance',Counter(tuple(x.values()) for x in proven).most_common(1)[0][1])
if __name__=='__main__':preflight()

def ranges(arr):
    nums=sorted(set(arr))
    if not nums:return ''
    ans=[]
    a=b=nums[0]
    for n in nums[1:]+[10**6]:
        if n!=b+1:
            ans.append(str(a) if a==b else str(a)+'–'+str(b)); a=n
        b=n
    return ', '.join(ans)

def display(d):
    z=defaultdict(list)
    for n,p in pages(d):z[p.parent.name].append(n)
    return ' / '.join(c+(', scan ' if len(x)==1 else ', scans ')+ranges(x) for c,x in z.items())

def write(name,head,records):
    with (base/name).open('w',newline='') as f:
        out=csv.DictWriter(f,head,delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(records)
# Group numbering only indexes original credit strings in the fixed candidate.
groups=list(dict.fromkeys(x['credited_to'] for x in rows.values()))
special={
  2888:'See also XII ms.88–89 for the two definitions.',
  2891:'The comparison continues in Proposition 14, ms.140–143.',
  2901:'The corollary starts at scan 177:23 and lists the three tests on scan 178:16 ff.',
  2908:'Compare the other reading entry B-02901. The same endpoint is at scans 177–178.',
  2905:'The two cited lemmas are on ms.152–155, scans 203–206.',
  2922:'The disputed insertion is at scan 198, line 23. Compare Definition 3, scan 182.',
  2531:'The disputed localizer occurs at scan 237, line 23.',
  2973:'The identity test and localizer discussion occur at scan 237, lines 9–23.',
  2981:'The back-reference occurs at scan 237, line 11.',
  2982:'Compare ms.171, scan 221, with the pointer on ms.188, scan 238, line 12.',
  3039:'Compare ms.215–218, scans 265–268.',
  3059:'The two factorization directions are on scan 290.',
  3100:'The manuscript names Dwyer without a specific paper. The adjoint criterion is background.',
  3119:'The variance issue is on scan 345, line 19.',
  3124:'The marginal reference to XII p.101 is on scan 345, line 21, printed Appendix p.7 nn.5–6.',
  3278:'The comparison with the fixed-base argument in XII, ms.240–242, is editorial.',
}
# Cases where a generic reference to another part misses the source, and
# cases where the core locus is in the named material but the credit is terse.
strong={2874,2884,2893,2897,2900,2901,2903,2904,2905,2906,2907,2908,2909,2921,2922,
        2879,2880,2881,2886,3100,2531,3087,3088,3090,3278,3058,3059,3060,2547}
add={2509,2515,2517,2520,2530,2539,2541,2542,2545,2554,2555,2878,2888,2891,2895,2896,2898,2902,2910,
     2911,2931,2959,2960,2973,2982,3010,3022,3039,3041,3043,3053,3083,3098,3105,3119,3124}
precise={
  2874:'174:10–19 and 175:4–12',2884:'175:7',2900:'180:20',2901:'186:21 and 177:23–178:16',
  2902:'189:5–7',2908:'186:21 and 177:23–178:16',2921:'197:2',2922:'198:23',2923:'202:7–10',2924:'202:16–21',
  2925:'202:2',2941:'221:62',2949:'211:6–12 and 212:4–6',2950:'216:8–15 and 217:4',
  2531:'237:23',2973:'237:9–23',2981:'237:11',2982:'238:12',3049:'297:48',3062:'310:10',
  3090:'335:4',3100:'335:4',3119:'345:19',3123:'343:25–31',3124:'345:21',2551:'323:32–37',
  2532:'238:6–12',2937:'221:62–64',2547:'312:9 through 314:16',2940:'217:6',2951:'219:4–6',
  2880:'163:11–14',2879:'163:8–11',2881:'164:6',2886:'163:6 and 164:6–8',
  2555:'333:23–34 and 337:16',3105:'333:34 and 337:16',3094:'333:14',3099:'331:18–28',2932:'209:8–32 and 210:6',
}
def source_credit(n,d,orig):
    if n in [3103,3116,3117,3118,3122]:
        lead='22' if n==3103 else '23'
        lines={3103:'19, 63',3116:'44',3117:'45',3118:'46',3122:'57'}[n]
        return ('Montpellier '+display(d)+'. Indirect evidence in K157-3-'+lead+' mathematical notes, '+('lines ' if ',' in lines else 'line ')+lines+
          '. The separate typescript is absent from the supplied French transcription. No mathematical result attributed.')
    if n==3083:
        first='A. Grothendieck, Appendix to XII, Montpellier 157-3, ms.1–8, odd scans 327–341. The seven reused even leaves are documented separately in K157-3-22 mathematical notes, line 19.'
    elif n==2541:
        first='A. Grothendieck, Les Dérivateurs, XII, ms.240–242, Montpellier 157-3, scans 290–292. See also Montpellier 157-4, scan 117, final parenthesis.'
    elif n==3278:
        first='A. Grothendieck, Montpellier 157-4, scan 117, ms.1, final parenthesis on one intrinsic fibration.'
    else:
        names=[k for k,p in pages(d)]
        if min(names)>=327:
            first='A. Grothendieck, Appendix to XII, Montpellier '+display(d)+'.'
        else:
            first='A. Grothendieck, Les Dérivateurs, XII, Montpellier '+display(d)+'.'
    old=orig.partition('A. Grothendieck, ')
    tail=old[2].partition('. ')[2]
    # Some original credits contain "ms." immediately followed by a digit.
    if n==2922:tail="The historical check concerned a separate square at scan 201. The present identification follows the original index entry and scan 198."
    if n in (3058,3059,3060,2545,3043):
        tail='The localization comparisons use scans 299 and 301. '+tail
    return ' '.join(p for p in [old[0].strip(),first,special.get(n,''),tail] if p)

def audit():
    fixes=[];report=[]
    for key,v in sorted(rows.items()):
        n=int(key[-4:]); d=metadata[key]; events=ev[v['source_id']]
        group=groups.index(v['credited_to'])
        status=[]; context=[]; fix={'row_id':key}
        if n in strong:status.append('repair credit locator')
        if n in add:status.append('expand credit locator')
        if n in [3103,3116,3117,3118,3122]:status.append('indirect evidence only')
        if n==3083:status.append('indirect for seven interleaved leaves only')
        if status:fix['credited_to']=source_credit(n,d,v['credited_to'])
        if n==2922:
            fix.update(statement=r'In Corollary 1, the conclusion \(\varphi_Q\in W\) says that the given square is \(W\)-homotopy cocartesian.',
                       reason='Definition 3 tests the integral augmentation to the specified target. At ms.147 the insertion reads “cartésien”. The later slice pushout at ms.150 is another assertion.',
                       printed_components='par:sa45-lift prop:pog41-integrals prop:pog41-lifts')
            status.append('replace mismatched assertion')
            context.append('Historical event 279 treats scan 201:11. It does not verify item 200288. Retain that event as historical only and record the replacement separately.')
        if n==2551:
            fix['printed_components']=v['printed_components']+' par:sa42-trunc'
            status.append('supply local cross-reference')
        if n==2515:
            fix['printed_components']=v['printed_components']+' par:sa46-coproduct'
            status.append('add direct coproduct argument')
        if n==2540:
            context.append('The indexed explanation incorrectly assigns an initial object to all four comma types. The printed table correctly gives a terminal object and no initial one for the fork in row 3.')
        if n in (2901,2908):
            context.append('Same historical correction at scan 186:21, distinct index items. Count once as a textual issue. Retain both IDs.')
        if n in (3090,3100):
            context.append('Same line 335:4, two topics. Final objects and the Dwyer allusion are distinct.')
        if n in (2542,3026,3040):context.append('Cisinski 2010D, lines 159 and 3209–3215, gives a weak left derivator on finite direct categories satisfying Der 5. Candidate provenance 51 needs relocation to §4.')
        if n in (2552,3084,3087):
            context.append('The indexed assessment of the proposed example must be distinguished from its incorrect degree-two calculation. The chapter uses the degree-three obstruction.')
        if n in (3116,3117,3118):
            fix['reason']='The notes distinguish a reported form from an editorial proposal. This lexical record carries no mathematical claim and is not printed.'
        if n in (3103,3122):
            fix['reason']='The companion notes record allusions in the separate typescript. They do not identify an edition or a specific letter.'
        if n in (3103,3116,3117,3118,3122):
            context.append('No mathematical check event and no printed label expected. Source scan absent. The substitute notes document the reading only.')
        if n==3124:context.append('Notes 5–6 appear on printed p.7 below ms.11, but attach to the margin of ms.10.')
        if n==3278:context.append('The direct reference is 157-4 scan 117. The parallel discussion in 157-3 is supplementary.')
        if not status:status=['index and label agree']
        drift=[]
        for s,start,end in re.findall(r'(?:^|[; ])(\d{3}):(\d+)(?:[–-](\d+))?',d['lines']):
            for k,p in pages(d):
                if k==int(s) and p.is_file():
                    ll=p.read_text().splitlines()
                    if len(ll)<int(end or start):drift.append(f'{s} ends at {len(ll)}')
        if drift:
            context.append('Indexed coordinates are not portable to current TeX. '+', '.join(drift)+'.')
        assert v['source_id']==prior[key]['source_id'] and norm(v['source_title'])==norm(d['statement'])==norm(prior[key]['source_title'])
        assert all(labels[t] for t in v['printed_components'].split())
        assert set(t for _,t in events)<=set(v['printed_components'].split())
        full=[p for k,p in pages(d) if p.exists()]
        for p in full:
            assert ('\\scanpage{'+str(int(p.stem[-3:]))+'}') in p.read_text()
        rec=dict(row_id=key,source_id=v['source_id'],section=v['place'].split()[-1],source=display(d),index_location=d['lines'],
                 local_scan_files=str(len(full))+'/'+str(len(pages(d))),checked_anchor=precise.get(n,''),
                 event_rows=','.join(str(t[0]) for t in events),direct_provenance_rows=','.join(str(j) for j,p in enumerate(proven,2) if
                 any('['+l+']' in p['statement'] for l in v['printed_components'].split())),finding=' | '.join(status),notes=' '.join(context))
        report.append(rec)
        if len(fix)>1:fixes.append(fix)
    write('audit32.tsv',list(report[0]),report)
    write('fixes32.tsv',['row_id','credited_to','printed_components','statement','reason','printed_label'],fixes)
    print(len(report),'source rows,',len(fixes),'correction or enrichment rows')
if __name__=='__main__':audit()

def provenance_audit():
    # These are text-layer/TeX locators in input/B, not source PDF pages.
    groth={
        2:'DerXII5: 3729–3783, 6349–7089. DerXIIApp: 79–331.',
        4:'DerXII5: 6349–6889. 157-3 scans 191–195, especially 194.',
        5:'DerXII5: 6889–7089. 157-3 scans 196–197.',
        7:'DerXII5: 2017 ff., 3729–3783. 157-3 scan 162.',
        9:'DerXII5: 8203–8421. 157-3 scans 209–212.',
        10:'157-3 scans 162:13 and 163:4. The full inclusion sufficiency argument belongs to the chapter.',
        11:'DerXII5: 4079–4229. 157-3 scans 166–171.',
        12:'157-3 scans 229–236, especially 230, 231 and 235 for two distinct maps.',
        14:'DerXIIApp: 79–171, 331, 805, 873–877. 157-3 scan 345:21. The manuscript reference is on ms.10.',
        15:'157-3 scans 331:24–37, 333:14. The two-term calculation is expressly provisional.',
        17:'157-3 scans 327, 329, 331, 333:23–39, 335, 337:16. The conclusion in degree two is refuted by the chapter.',
        48:'157-3 scans 196:14 ff. and 197:2. DerXII5: 6889 ff.',
        73:'DerXII5: 3599–3783. 157-3 scans 162–164, especially 163:6–16, 164:6–8.',
        74:'DerXII5: 7089–7417, 8713–8823. Scan 198:23 is the homotopy cocartesian correction. The slice test is at 201:11.',
        75:'157-3 scans 281:5 ff., 282:7–16, 283:16–18, 284 and 289.',
        106:'157-3 scans 221:62–64, 228–240, notably 233, 237:23 and 238:12. Scan 238 points to p.71.',
        120:'157-3 scan 335:4. The manuscript deletes the stronger adjective. Both readings are distinguished in the chapter.',
        121:'157-3 scans 335–339 odd, 343:23–31, 345–347. The printed chapter uses suspension to prove its conclusion.',
        123:'157-3 scans 127–129, 218–220, 308–325. 157-4 scans 290 and 293–303. The truncated-sphere examples are additional arguments.',
        127:'157-3 scans 174–184, particularly 177:23, 178:16 and 182:13–23. DerXII5: 5199–5219.',
    }
    refs={
        3:'Cisinski2006: 37505–37524. Corollary 9.2.15 and Proposition 9.2.17, published pp.369–370.',
        6:'Cisinski2006: 37505–37524. Apply 9.2.17(a),(b) with n=1. Published pp.369–370.',
        8:'arXiv_math_0110316/chac-sche-chap3.tex: 960–990. Attribution to Thomason, Theorem 1.2, is explicitly indirect.',
        19:'C2_Hatcher2002: 17749, 24659. Künneth and Hurewicz.',
        20:'arXiv_math_0110316/chac-sche-chap3.tex: 960–990. Attribution to Thomason via the cited corollary.',
        23:'C2_Hatcher2002: 2593 ff. Theorem 1.20.',
        24:'arXiv_2205.02353/Dwyer-pushout-scat.tex: 543–554, 609–621. The generalization to discretely flat inclusions occurs in the later proof.',
        25:'arXiv_math_0110316/chac-sche-chap3.tex: 356–369, Fubini for homotopy colimits.',
        27:'C2_Hatcher2002: 11697, 24659, 25335, with §3.H for local coefficients.',
        28:'C2_Hatcher2002: 4999, 8513, 8809, 11697, 13139, 13409.',
        49:'stacks/TAGS.tsv: 1748–1753 and categories.tex: 4045–4557 ff. Tags 04VB, 04VC, 04VD, 04VE, 04VF, 04VG.',
        50:'Cisinski2006: 4257–4300, 23181–23187. Model saturation and Theorem 5.2.15 for accessible localizers.',
        51:'Cisinski2010D: 159, 167, 3209–3215. A weak left derivator with Der 5. Chapter citation at line 903 concerns fixed and varying bases.',
        52:'Baues1989: 47669–47739, IX (4.3), (4.4). Quadratic universal property and exterior comparison.',
        77:'C2_Hatcher2002: 11697, 13139–13159 and 24659.',
        103:'stacks/TAGS.tsv: 1748–1753. categories.tex: 4057, 4153, 4419, 4455, 4557.',
    }
    partial={
        13:'Goerss and Jardine, Simplicial Homotopy Theory, IV 5.2–5.3. The chapter locator matches. No matching text in the supplied catalogue was used.',
        16:'Steinberg, arXiv 1502.00959v3. The integral argument is labelled independently in the chapter. This historical comparison was not independently read from the paper.',
        18:'Mirzaii, Mokari and Ordinola, arXiv 2007.11177v2. Baues provides an independently checked parallel quadratic definition.',
        21:'Kallel and Karoui, arXiv math/0602283. The historical comparison is a geometric antecedent. The original theorem numbers were not independently checked here.',
        22:'Gepner, Haugseng and Nikolaus, arXiv 1501.02161v3. Orientation comparison cited by the chapter. Source text not rechecked here.',
        26:'Maltsiniotis, arXiv 1101.4144. The source registered elsewhere describes §§1.5.3 and 1.5.5. That does not itself certify the requested Propositions 2.12–2.13.',
    }
    out=[]
    for j,p in enumerate(proven,2):
        m=re.search(r'\[([^\[\]]+)\]$',p['statement'])
        if j not in (2,3) and not(m and sec.get(m[1],100)<7):continue
        label=m[1] if m else ''
        mapped='par:sa42-bases' if j==51 else label
        rowids=' '.join(sorted(k for k,v in rows.items() if mapped in v['printed_components'].split()))
        evidence={**groth,**refs,**partial}[j]
        verdict='historical reference only' if j in partial else 'manuscript comparison' if j in groth else 'source text comparison'
        out.append(dict(candidate_line=j,label=label,row_ids=rowids,comparison=verdict,evidence=evidence))
    write('provenance32.tsv',list(out[0]),out)
    amendments=[
        dict(candidate_line=14,locators=proven[12]['locators'].replace('Notes 5–6 at ms.11, print p.7.', 'Margin at ms.10, scan 345, line 21, printed p.7 notes 5–6.')),
        dict(candidate_line=51,statement='Chapter 32 §4 (Fixed and varying bases) [par:sa42-bases]'),
        dict(candidate_line=73,locators='Theorem 3, Definition 2 and Corollaries 1–3, ms.107–113, scans 158–164. See especially the proof at scans 163–164.'),
        dict(candidate_line=123,names='Alexandre Grothendieck'),
    ]
    write('provenance_fixes32.tsv',['candidate_line','statement','locators','names'],amendments)
    print(Counter(x['comparison'] for x in out))

if __name__=='__main__':provenance_audit()
