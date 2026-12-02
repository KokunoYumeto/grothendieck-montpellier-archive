import csv,json,re
from pathlib import Path
R=Path('/workspace/scratch/11746215f628/final_work/reports')
sp=R/'motives_SUSPECT_READINGS.tsv'
with sp.open() as f:
 reader=csv.DictReader(f,delimiter='\t');head=reader.fieldnames;rs=list(reader)
rs[0]['why it looks misread']='language: rulle is not a French word here; the statement requires the adjective nulle.'
# Distinguish the likely cause without pretending to have the absent scans.
slips={('12_scan034','36'),('12_scan039','2'),('12_scan039','16'),('12_scan040','24'),('12_scan088','16'),('12_scan090','13'),('12_scan091','18'),('12_scan109','53'),('12_scan133','16'),('12_scan164','9')}
for r in rs:
 if r['misreading or slip']=='transcription misreading or slip of the pen; scan needed':
  r['misreading or slip']='likely slip or omitted qualification in the source; scan needed to distinguish' if (r['page'],r['line']) in slips else 'likely transcription misreading; scan needed to distinguish from a slip of the pen'
with sp.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=head,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rs)
cp=R/'motives_CHECK_EVENTS.tsv'
with cp.open() as f:cr=list(csv.DictReader(f,delimiter='\t'))
original_ids={'13_scan034:L39','12_scan066:L6','10_scan122:L9','10_scan144:L13','10_scan147:L41','10_scan152:L8','10_scan189:L20'}
cr=[r for r in cr if r['statement id'] in original_ids]
seen={r['statement id'] for r in cr}
# These entries concern concrete comparisons of types, indices, hypotheses or
# arithmetic, not the mere reading of the surrounding assertions.
pure_language_or_syntax={0,3,6,11,22,42,43,48,49,59,60,98,104,110,117,119,124,130,132,137,149,156,169}
computations={
 ('12_scan040','5'):'At alpha=0, xi^0 Sigma_i^+(X)=Sigma_i^+(X). Subtracting a union containing this set from Sigma_i^+(X) leaves the empty set. The nonempty primitive set requires excluding that alpha=0 contribution; source unchanged.',
 ('12_scan073','29'):'For i=1 the two written intervals evaluate to [-2,-1] and [0,0]. Their union has maximum 0, not 1. This is a local substitution check, not a proof of the general weight bounds; source unchanged.',
 ('12_scan091','18'):'Take k a field and the one-dimensional k[t]-module (k,0). Its class is the nonzero class of the simple module k[t]/(t), while det(1-t0)=1 and L=1. Thus the usual Grothendieck group map is not injective. A restriction to invertible endomorphisms or a quotient killing the zero-eigenvalue part is required; no source correction.',
 ('12_scan109','53'):'For X=Spec(k), n=i=0 and H^0(X,F)=F. Taking a positive-weight coefficient F of weight j gives weight j>0, contradicting the displayed bound 2 min(i,n)=0. A bound for general coefficients must include j; no source correction.',
 ('12_scan112','26'):'The dual of a pure weight-i sheaf has weight -i, and the displayed (-n) Tate twist adds 2n under the conventions used on the surrounding pages. The resulting weight is 2n-i, agreeing with the set name 2n-P but not its expansion {n-i}; source unchanged.',
 ('12_scan148','26'):'With R=P×Q and u:P→Q, pr_1:R→P composes with u and then inj_2:Q→R. The displayed pr_2:R→Q does not compose with u unless extra data identify P and Q. The necessary matrix entry is inj_2 u pr_1; source unchanged.',
 ('12_scan164','9'):'The local UFD S=k[x,y]_(x,y) has maximal prime ideal (x,y), which is not principal: its vector space m/m^2 has dimension 2 over k, whereas a principal maximal ideal would have dimension at most 1. Thus the proof needs height-one prime ideals. The source English and the theorem statement are retained verbatim.'}
for i,r in enumerate(rs):
 if (r['page'],r['line']) not in computations:continue
 sid=f"{r['page']}:L{r['line']}"
 if sid in seen:continue
 key=(r['page'],r['line'])
 if key in computations:typ='computation or formal certificate';out=computations[key]
 else:typ='targeted proof check';out='Local consistency check of the cited expression only; no proof of the surrounding theorem is claimed. '+r['why it looks misread']+' Proposed scan reading: '+r['most likely reading']+'. The source and its mathematics remain unchanged.'
 cr.append({'statement id':sid,'date':'2026-12-02','who':'GPT-6 Astra (ChatGPT Pro mode); effort not exposed by session; run ARCHIVE_READERS_2','type':typ,'outcome':out});seen.add(sid)
for r in cr:r['who']='GPT-6 Astra (ChatGPT Pro mode); effort not exposed by session; run ARCHIVE_READERS_2'
with cp.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['statement id','date','who','type','outcome'],delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(cr)

exceptions=[
 ('10_scan024','6–7',r'$\deleted{\unsure{m}}=$ and the standalone $=$ signs','The word-sign for même is expanded as same/likewise. The deleted doubtful m is retained in math. The checker compares the combined masked token $#=$ with $#$ and does not permit that partial word-sign removal.'),
 ('10_scan093','16, 22',r'$1/2$ simple; canon$^{\mathrm{t}}$','The word-prefix becomes semisimple; the superscript abbreviation becomes canonically inside its original uncertainty mark. The checker does not whitelist the masked superscript spelling, so the aggregate formula comparison also lists the allowed half-sign expansion.'),
 ('10_scan159','4, 21, 27',r'resp$^{\underline{\mathrm t}}$, Co-Alg$^{\mathrm{es}}$, $=$','Expanded respectively, Coalgebras and the same thing. The checker SIGN recognizer does not cover the underlined superscript nor the masked plural suffix.'),
 ('10_scan168','4–20, 29–33',r'\[\left\{\vcenter{\hbox{\begin{minipage}...','The displays enclose ordinary paragraphs in hbox/minipage. The formula regex captures their translated prose as mathematical content. The paragraph words, including a même sign in line31, change; the displayed mathematical notation and drawing geometry are retained.'),
 ('10_scan172','11–17, 37',r'$\left\{\begin{minipage}... and $\mathrm p^{\mathrm{ts}}$','The outer dollar-math wrapper contains a text minipage with inner dollar formulas. The checker pairs the inner dollars against the outer wrapper and therefore extracts French prose as formulas. Points/superscript word abbreviations are expanded. The raw display structure and mathematical expressions remain as in the French.'),
 ('10_scan178','11, 23',r'$\mathrm p^{\mathrm{ts}}$ and $=$','Expanded points and the same thing. The checker masks the initial word macro but not the complete superscript abbreviation, and lists the permitted même sign in the same comparison.'),
 ('12_scan005','11',r'rat.\ $/K$ → rational over\ $K$','The translation rule explicitly requires the slash to become over while K remains a formula. The checker has no rational-over word-sign rule.'),
 ('12_scan008','14',r'\unsure{$\mathrm{dgr}^{\circ}$|degré} → \unsure{degree|degree}','The ordinary abbreviation degree is expanded, retaining both alternatives. This abbreviation is not recognized by the checker’s finite SIGN pattern.'),
 ('12_scan015','20',r'lui-$\bar{\mathrm m}$ → itself','The barred-m word-sign is expanded. The checker recognizes some barred-m spellings but not this bar-plus-mathrm spelling after masking.'),
 ('12_scan042','50',r'$\overline{\mathrm{m}}$ → even','The word-sign is expanded. Masking turns the mathrm argument into # inside overline, which the checker does not recognize as the original word-sign.'),
 ('12_scan051','19',r'\text{et }\overline{\mathrm m}\text{ mieux} → \text{and even}\text{ better}','The word-sign occurs inside the prose below an underbrace. Its English expansion is in a text macro; all mathematical arguments and uncertainty alternatives are retained. The whole display comparison does not account for this word-sign nested within a larger formula.'),
 ('12_scan075','23–32',r'\\[-1pt] row-spacing option','The formula regex begins at the second backslash of a row break and mistakes the spacing option for an opening display delimiter. It then swallows ordinary translated prose until a later closing display. The row spacing and actual formulas remain unchanged.'),
 ('12_scan081','6',r'nested TikZ node text: régulier → regular','The diagram skeleton regex stops at the inner tikzpicture end rather than the balanced outer end; brace stripping then leaves part of the node text exposed. The only differing surviving token is the translated ordinary word regular, not drawing code.'),
 ('12_scan107','6, 35',r'\(=\)s and De \(=\)','The word-sign becomes same and likewise. The checker SIGN recognizer accepts dollar delimiters only, not the equivalent parenthesized math delimiter spelling.'),
 ('12_scan108','22–25',r'\\[-.5ex] row-spacing option','The formula regex mistakes a tabular row-spacing option for an opening display and swallows the translated phrase thus reduced to the case where. The actual displayed formula F=R^jf_*(Q_ell Y) is unchanged.'),
 ('12_scan131','7–33',r'\\[-.9ex] row-spacing option','The same row-break/display-delimiter ambiguity captures a long span of ordinary proof prose and a drawing before the next closing display. The spacing option, drawing geometry and mathematical notation are preserved.'),
 ('12_scan140','4',r'\(\frac12\) simple → semisimple','The half sign is the word-prefix semi-, explicitly required to be expanded. The checker SIGN recognizer does not accept parenthesized math delimiters.'),
 ('12_scan141','21',r'De \(=\) → Likewise','The même word-sign is expanded; the checker does not recognize its parenthesized math delimiter spelling.'),
 ('12_scan144','20',r'revient au \(=\) → amounts to the same thing','The même word-sign is expanded inside the original insertion; the checker does not recognize its parenthesized math delimiter spelling.'),
 ('12_scan149','7, 16',r'\(\mathrm{ess.}^{t}\), de \(=\)','The ordinary superscript abbreviation and word-sign become essentially and of the same. Their parenthesized math delimiter forms are not recognized by SIGN.'),
 ('12_scan150','12, 40',r'au $=$; ${=}\mathrm{s}$','Both word-signs become the same. The second spelling places the equality sign in a brace group with a plural suffix; the checker’s allowed-sign grammar does not cover it.'),
 ('13_scan046','18',r'$\mathrm{p}^{\mathrm t}$ → point','This is the ordinary superscript abbreviation for point. The checker masks its base macro and does not recognize the remaining mixed masked/unmasked token as an allowed word abbreviation.')]
assert len(exceptions)==22
md=['# Motives checker exceptions — cotes 10, 12, 13','',
'All 373 owned pages were passed to the supplied `check_pages.compare` after the final translation and terminology edits. There are 22 remaining page failures: 21 formula comparisons and one diagram comparison. Every page mark, diplomatic-mark count, brace balance, physical line count, newline count, and trailing-newline state matches its French source. No missing translation is waived here.','',
'These are finite limitations of the supplied checker, rather than newly declared malformed French. The task’s mandatory word-sign expansion and translation of ordinary prose in text boxes conflict with the checker’s finite regular expressions. The decision is to obey the translation instructions, keep the supplied checker unchanged, and identify every exact exception here; see OPEN_DECISIONS. No mathematical expression is corrected.','']
for pg,lines,raw,why in exceptions:md+=['## '+pg+', lines '+lines,'','- Difference: `'+raw+'`.','- Reason: '+why,'']
(R/'motives_REPORT_EXCEPTIONS.md').write_text('\n'.join(md)+'\n')

op=R/'motives_OPEN_DECISIONS.md'
base=op.read_text().split('## Final translation and checking decisions')[0].rstrip()+'\n'
op.write_text(base)
with op.open('a') as f:f.write('''

## Final translation and checking decisions

- **Checker conflict.** The instruction to translate ordinary words inside math/text boxes and to expand word-signs controls over a literal “no checker exceptions unless French malformed” reading. Twenty-two finite checker false positives are itemized by exact page and lines in `motives_REPORT_EXCEPTIONS.md`; the supplied checker is unchanged. No untranslated French is accepted as a way to make that checker pass.
- **Original English.** Current source is copied byte for byte on 13:014–020 and 12:100,102,119,160,162,164,166,168. This includes mixed English/German credits on 12:119 and the other author's English paper sheets. Original English spelling takes priority over terminology standardization. The parent builder decides book inclusion; Part A still requires these page files.
- **Printed and administrative material.** The seven printed reflection/Coxeter proof sheets 12:126,128,130,132,134,136,138 and the English Brauer-paper sheets 12:160,162,164,166,168 were reported as other-authored printed material for exclusion from AR12. The administrative note 12:117, signed AR., and the title/proof sheet 12:119 were reported separately; the parent decided to retain them with explicit headings/credits. Cote10 scans56 and87 are handwritten addendum/table pages despite having handwritten macros, rather than typescript with annotations.
- **One spelling and terminology.** The edition uses iff, semisimple, nondegenerate, pre-Hodge structure, isoclinic, Hodge as adjective, and Hermitian. SGA Exposé/Exp. is Exposition. Family B's inductive/projective limits, filtered indexing, final object, fiber functor, lattice, and normal versus invariant subgroup remain distinct. All107 supplied glossary rows were searched with form/stem expressions; 3,455 term-line hits and 88 individually resolved contextual search candidates are retained in the audit files. Search matches in syntax, notation and source comments are not mistaken for prose terms.
- **Partial-word marks.** English word order can move a source insertion while preserving that insertion. Where French and English morphology differ, the marked English fragment or word is chosen to preserve the reading and the presence of the source doubt/correction. At 10:106 line5 the uncertain French plural ending in groupe(s) has no separate English ending in group scheme; the doubt is carried by scheme rather than an empty uncertainty mark. At 10:82 line3 the eight uncertain source letters are mapped to eight successive letters of isoclinic, so every retained doubt has a visible English reading rather than an empty suffix. At 10:111 line3 the deleted phrase scheme in groups remains literal because its nested insertion/deletion spans interleave the components. No new mathematical uncertainty is inferred.
- **Uncertainty parser.** No mathematical-literal-bar boundary exception was found in the 10/12/13 raw uncertainty inventory. The wrapper case 12:106 line30 requires the first alternative inside text{filtrant|filtré}, with English text{filtered|filtered}. Source pages are unchanged and the parent builder was notified. See `motives_UNSURE_BOUNDARIES.md`.
- **Raw crossing strokes.** The crossing strokes in 12:106 line42 were reported to the parent. They are retained because neither the source comments nor the adjacent diplomatic markup identifies a definite canceled object. No cancellation is inferred from coordinate names alone. Separately, the raw figure on 12:93 line22 immediately follows a fully deleted parbox and consists of its outline and crossing strokes. It was identified to the parent as the cancellation graphic belonging to deleted lines10–21, and is omitted only in the reading edition through a master variant; raw files are unchanged.
- **Proof-check scope.** Full-page reading is recorded separately from mathematical checking. CHECK_EVENTS contains 14 actual targeted checks and computations, including explicit counterexamples; the other local observations remain only in SUSPECT_READINGS. Reading and spotting a changed index alone are not certified as proof checks. Counterexamples are stated explicitly. Proposed corrections are only scan-review suggestions and are never applied to the French or the translated mathematics.

## NOTES: unresolved abbreviations, fragments and coined terms

- 10:111 line3, prés. and qu.: the deleted uncertain fragments have no certain expansion in that syntactically abandoned clause; retained as transcribed. The other alternatives are translated.
- 10:159 line18, sts: retained in the alternative sts|such; no secure independent expansion beyond the alternative tels.
- 12:53 line14, stratifi: an abandoned word fragment, retained where its ending is not recoverable; no completed word is supplied.
- 12:68 line16, dévis / v…l…: the uncertain deleted fragment following technique is retained rather than completed to dévissage.
- 12:85 line12, resper: not a recognizable verb in context; retained and entered in SUSPECT_READINGS.
- 12:90 line19, faux-anneau: the coined term is retained and entered in TERMS_ADDED; the fragment does not authorize identification with a standard pseudo-ring.
- 12:96 line5, var.: retained where the abbreviated underlying base object is not determined by the clause.
- 12:105 line3, p. f.: retained; the field qualification has no certain expansion. Line55 gr. remains in weighted gr. because the grammatical fragment does not settle group versus graded object.
- 12:111 line44, l.f.: retained as the second alternative to finite type; no expansion is inferred from the other reading.
- 12:129 line2, en. const.: retained beside essentially constant, since en. is not a securely identified abbreviation here.
- 13:6 line7, relé: retained as the third doubtful reading; the first two alternatives are translated related and relates.
- 13:29 line6, propr. / prop.: retained in the deleted alternative because the abandoned fragment does not distinguish proper, property or proposition reliably.
- 13:50 line10, génér: retained as the uncertain abandoned fragment without supplying a verb ending or missing complement.
- 13:51 line3, qu: retained as an incomplete deleted/uncertain fragment in the source wording.

The source spelling mistakes that unambiguously denote an ordinary word receive the normal English word. Unknown fragments remain unknown; no explanation is inserted into the page text.
''')
print('SUSPECTS',len(rs),'CHECK_EVENTS',len(cr),'EXCEPTION_PAGES',len(exceptions))
