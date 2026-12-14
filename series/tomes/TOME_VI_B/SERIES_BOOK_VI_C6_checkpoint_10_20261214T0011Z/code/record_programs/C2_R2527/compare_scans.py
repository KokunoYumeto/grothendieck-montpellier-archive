"""Build SCANS.tsv from a temporary copy of the source PDF and the supplied French transcription files."""
from pathlib import Path
import hashlib,csv,re,fitz
font='https://grothendieck.umontpellier.fr/157-1.pdf'
f=Path('temp/157-1.pdf')
assert hashlib.sha256(f.read_bytes()).hexdigest()=='e9d514e74f5235ce37829fbed0b35ae33d774d2bfbfe6a2c5f5b4ec2f71c372a'
pdf=fitz.open(f)
french=Path('../../../../input/B/his_french/157-1')
notes={
47:'Fibre inclusion at the identity and the outgoing comma. Fix the source of the lift and vary its target.',
48:'The dual argument fixes the target. The coslice must involve X, as confirmed by the dual corollary on 64. Projection to the point has the two contractions.',
49:'The localization square is cartesian. The fibre of the induced functor on the pullback is the old lift category at the image arrow.',
50:'The proper or smooth hypotheses occur on different legs of the right mate. No local constancy is claimed by this formula.',
51:'The proper case uses the strict-fibre isomorphism across the top of the square and the two vertical comparisons, evaluated at one point.',
52:'The smooth base case uses the cube of slices. The converse is tentative. Use the refined two-stage form on 63–64.',
53:'Four forms include the coaspherical inclusion and fibres of the outgoing functor. The product square below is a separate exactness example.',
60:'Proposition 4 tests arbitrary coefficients by maps out of constant coefficients and left adjunction.',
61:'Theorem 1 identifies the augmentation with a comparison on the outgoing comma. For spaces the point detects equivalences of mapping spaces.',
62:'Theorem 2 reintroduces the fibre-to-slice and lift conditions for a specified derivator.',
63:'The base change in stages is essential. The crossed attempt would need all slice coefficients to descend from the original total category.',
64:'The retained proof first changes base to the slice and then to its terminal object, allowing every coefficient there. The left adjoint has the dual comparison.',
65:'The contractible-fibre application and stability are separate consequences. A variable family can have a proper projection without locally constant right image.',
70:'Proposition 1 separates the constant-coefficient formula at each point and invertibility along each edge. A pulled-back local system is another specific supply of coefficients.',
71:'The original left/right terminology and the challenge to arbitrary change of base lead to the walking-arrow problem. The terminology changes on 110.',
72:'Doubling the interval along its end does not supply the sought counterexample. The book proves the cosieve doubling in prop:hot30-fork.',
73:'Marginal qualification rejects the unrestricted converse and proposes testing between aspherical bases. Slices with a terminal object and points are used for necessity.',
74:'The cancelled converse would need a comparison for a direct image that need only be locally constant. See thm:hot30-images for the tested class.',
75:'The margin questions closure under composition. Fibrewise comparison of two direct images on one base uses a different argument.',
76:'The question for an arbitrary pullback of a base coefficient differs from the question for an arbitrary coefficient upstairs. See thm:hot30-unit.',
77:'Proposition 4 adds transitions to properness and the marginal specialization uses transport in a cofibred category. The dual case reverses transport.',
78:'The triviality discussion and Proposition 6 distinguish testing a map over one vertex per component from detecting its fibres from total weakness. The latter is questioned in the margin.',
79:'The lemma uses two commuting squares, first with strict fibre inclusions and then with transitions. It propagates a test along zigzags.',
90:'Both auxiliary bases in the revised condition are HOT-aspherical. The two arrows in the diagram give the restricted comparisons, not all maps in a general coefficient class.',
95:'Definition 2 begins the two tests. The second target in the supplied transcription lacks a slash. Read the transition by 70, 101 and 112, without silently changing the archival transcription.',
96:'The example attributes both tests to HOT-properness. The inclusion of the terminal vertex passes the first and fails the transition. See par:hot30-proper.',
101:'The proper case has the first test. Slice transitions are a separate question even before change of base.',
102:'The alternate route uses smoothness for the left direct image with a local constancy hypothesis. The author flags the background axioms. No new transition follows from smoothness alone.',
108:'Crossed printed matter, no mathematical step used. The supplied sequence has no French mathematical transcription for this sheet.',
109:'The implications diagram and Proposition 1 return to constant coefficients ahead of the revised weak terminology.',
110:'Definition 2 adds the weak qualifier. Propositions 2 and 4 ask about specific changes of base and direct images.',
111:'Proposition 5 distinguishes tests between HOT-aspherical bases, special point tests and persistence under all preliminary changes of base.',
112:'Proposition 6 and its corollary add equivalence of transitions. Composition is doubted in the body. The margin adds special hypotheses.',
113:'Universal equivalence is compared with a fibration having aspherical fibres. A warning distinguishes this from an equivalence only on total objects.',
114:'The input of Proposition 8 is 1-complete. Proposition 9 begins the stronger local-coefficient comparison.',
115:'The stronger condition tests coefficients locally constant on the total object. The paragraph on composition refers to that level. Proposition 10 below is cancelled.',
116:'The continuation of the crossed statement has no independent asserted force. The retained discussion separates two levels of completeness.',
117:'The diagram is conditional. A stronger formulation testing 1-complete input and output is distinguished from testing only aspherical bases.',
124:'The working diagram distinguishes the proper and smooth branches, with questions below. No unqualified identification of the two sides is inferred.',
126:'The working sheet compares coasphericity with weaker tests after base change. The fork separates these tests for spaces. The displayed question marks do not assert all converses.'}
sets={'R25':[*range(47,54),*range(62,66),126],'R27':[*range(70,80),90,101,102,*range(110,118),124],'context':[60,61,95,96,108,109]}
with open('SCANS.tsv','w') as out:
 w=csv.writer(out,delimiter='\t',lineterminator='\n')
 w.writerow(['group','scan_ordinal','url','pdf_footer','ms_page','french_sheet_comment','french_tex_sha256','comparison'])
 for name,ns in sets.items():
  for n in ns:
   p=pdf[n-1]
   footer=p.get_text().splitlines()[2]
   assert int(footer)==n-1
   q=french/f'157-1_scan{n:03}.tex'
   if n!=108:
    t=q.read_text()
    assert rf'\scanpage{{{n}}}' in t
    ms=re.findall(r'\\mspage\{([^}]+)\}',t)
    assert ms==([] if n in (124,126) else [str(n+6)])
    sheet=re.findall('archive sheet number: *([0-9]+)',t)[0]
    digest=hashlib.sha256(q.read_bytes()).hexdigest()
   else:
    ms=[];sheet=digest=''
   w.writerow([name,f'{n:03}',font+f'#page={n}',footer,*((ms or [''])),sheet,digest,notes[n]])
print('Scans compared', {k:len(v) for k,v in sets.items()})
