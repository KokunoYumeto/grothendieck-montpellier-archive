# Exceptions to the unchanged supplied page checker

The unchanged checker reports 70 flagged pages out of 925. Every remaining flag is reconciled below against its exact French and English line. Its own output remains unaltered in REPORT.tsv.

These are explicit source-syntax cases or false positives where the supplied translation rules require expanded prose or permit translated diagram labels. Decision D02 records why such valid translations were retained. No unlisted failed English page is accepted. CHECKER_EXCEPTIONS.tsv provides the machine-readable evidence, and validation/REPORT_EXCEPTION_COVERAGE.tsv joins that evidence to every remaining flag.

---

# Original-checker exceptions: mixed cotes

All321 assigned pages were semantically read. All321 have matching physical line counts, scan/page marks, transcription-mark counts, drawing skeletons, and brace differences. The original supplied checker reports18 pages, all solely for its formula extraction/normalization limitations;303 pages pass. No checker code was modified. The source mathematics was not corrected.

The task requires translation of word-signs and abbreviations. Restoring those signs merely to satisfy the checker would violate the explicit translation rules; these exceptions retain the required translations. Raw report files are CHECK_37.tsv, CHECK_78.tsv, CHECK_103.tsv, CHECK_134-1.tsv, CHECK_111.tsv and CHECK_162-5.tsv.

## 37_scan016, French line(s) 14

- French excerpt: `\(\mathbb{il}\)`
- English excerpt: `\(\mathbb{it}\)`
- Reason: The mathbb argument is the ordinary French pronoun il inside a sentence, not a mathematical identifier. The rules require translating ordinary words; the checker does not mask mathbb.

## 37_scan038, French line(s) 9–43; prose at17

- French excerpt: `\\[0.8em] ... Références pour SGA 5`
- English excerpt: `\\[0.8em] ... References for SGA 5`
- Reason: MATH regex starts a false display at the second backslash of a line-break spacing command and consumes prose through the next real display end. The layout and mathematical tokens match.

## 78_scan015, French line(s) 28–35; prose at30,32

- French excerpt: `\\[-2pt] ... qui induit un \uline{isom}orph. ... Si on a fixé`
- English excerpt: `\\[-2pt] ... which induces an \uline{isom}orphism. ... If one has fixed`
- Reason: Same regex error: line-break spacing is read as a display opener, so correctly translated prose is compared as mathematics.

## 78_scan022, French line(s) 4

- French excerpt: `au $\overline{\mathrm{m}}$`
- English excerpt: `to the same thing`
- Reason: Required expansion of the même word-sign. The checker masking turns the inner braced mathrm into #, making the remaining overline unrecognizable to SIGN.

## 78_scan033, French line(s) 4

- French excerpt: `ess$^{\rm t}$; gén\unsure{$^{\rm t}$|$^{\rm mt}$}; $\overline{\mathrm m}\ \alpha$`
- English excerpt: `essentially; general\unsure{ly|ly}; the same $\alpha$`
- Reason: Required expansion of superscript abbreviation endings and même word-sign. The checker fails to recognize unbraced rm endings and cannot normalize a word-sign sharing a math span with alpha.

## 78_scan038, French line(s) 4,6

- French excerpt: `ident$^{\rm é}$; quand $\overline{\mathrm m}$`
- English excerpt: `identity; still`
- Reason: Required expansion of an accented superscript word ending and même. Neither normalized spelling is accepted by the limited SIGN regex.

## 78_scan057, French line(s) 9,14

- French excerpt: `\unsure{$=$ dans le g|-- dans le g}; \text{produit }\tfrac12\text{ direct, }`
- English excerpt: `\unsure{even in the g|-- in the g}; \text{semi-}\text{direct product, }`
- Reason: The equals sign is a word-sign; the one-half glyph before direct is explicitly translated semi- by the glossary. SIGN cannot remove a word-sign embedded inside a larger display. The restored display line alignment is exact.

## 78_scan076, French line(s) 2

- French excerpt: `$\text{canon}^{t}.$`
- English excerpt: `$\text{canonically}$`
- Reason: Required expansion of a superscript abbreviation ending. The checker compares the trailing superscript/punctuation with the translated full word.

## 78_scan085, French line(s) 6

- French excerpt: `$\text{trivial}^{t}.$`
- English excerpt: `$\text{trivially}$`
- Reason: Same superscript-abbreviation normalization limitation.

## 78_scan095, French line(s) 15

- French excerpt: `$\overline{\mathrm M}$ conclusion`
- English excerpt: `Same conclusion`
- Reason: Required expansion of uppercase même word-sign; SIGN handles only lowercase m.

## 78_scan096, French line(s) 15–17

- French excerpt: `\\[-1.5ex] ... (Pas de centre)`
- English excerpt: `\\[-1.5ex] ... (No center)`
- Reason: The MATH regex falsely opens a display at a line-break spacing command, and then compares surrounding translated prose as mathematics.

## 78_scan110, French line(s) 26

- French excerpt: `\text{et }\overline{\mathrm m}\text{ pour }`
- English excerpt: `\text{and }\text{even}\text{ for }`
- Reason: Required même expansion within a mathematical display. SIGN recognizes only an entire isolated sign span, not an embedded word-sign.

## 78_scan113, French line(s) 2

- French excerpt: `\vcenter{\hbox{\begin{minipage}{.91\linewidth} ... Soit ... anneau`
- English excerpt: `\vcenter{\hbox{\begin{minipage}{.91\linewidth} ... Let ... be a ring`
- Reason: The theorem prose is inside a vcenter/hbox/minipage nested in math delimiters. The checker treats all that prose as mathematical text, and does not mask the minipage. Formula tokens and mark counts match.

## 78_scan121, French line(s) 40

- French excerpt: `$3^{\mathrm e}$ degré`
- English excerpt: `$3^{\mathrm{rd}}$ degree`
- Reason: The superscript is the French ordinal suffix, translated as English rd. The checker distinguishes unbraced mathrm e from a masked braced argument.

## 103_scan009, French line(s) 10

- French excerpt: `$1^{\mathrm{er}}$ cycl\unsure{\phantom{e}|e}; $1^{\mathrm{er}}$ trimestre`
- English excerpt: `first cycl\unsure{\phantom{e}|e}; first term`
- Reason: French lexical ordinals are translated first, without a residual mathematical 1. The checker does not whitelist a numeral plus ordinal word suffix.

## 162-5_scan022, French line(s) 8–23; prose at8,10,18,20

- French excerpt: `\\[-0.4ex] ... sur ... Revient à la donnée ... On définit alors`
- English excerpt: `\\[-0.4ex] ... on ... Amounts to the datum ... We then define`
- Reason: The MATH regex falsely starts at line-break spacing and consumes prose down to the next true display end. Drawing and formula tokens match.

## 162-5_scan023, French line(s) 10–27; prose at10,15,17

- French excerpt: `\\[-0.8ex] ... sur un ... une ... Cette différentielle est connue`
- English excerpt: `\\[-0.8ex] ... on a ... a ... This differential is known`
- Reason: Same regex false display from line-break spacing, including translated prose and a required même word-sign expansion.

## 162-5_scan024, French line(s) 3–18; prose at3,13,15

- French excerpt: `\\[-1.1ex] ... dérivation d'Algèbre ... c'est un ind-module`
- English excerpt: `\\[-1.1ex] ... derivation of Algebra ... it is a quasi-coherent ind-module`
- Reason: First of three false displays opened at line-break spacing; ordinary translated prose is misclassified as mathematics.

## 162-5_scan024, French line(s) 27–35; prose at31

- French excerpt: `\\[-1.2ex] ... est definie par`
- English excerpt: `\\[-1.2ex] ... is defined by`
- Reason: Second false display; the line-break spacing is not a display opener.

## 162-5_scan024, French line(s) 40–54; prose at44

- French excerpt: `\\[-1.2ex] ... que le deuxi\unsure{è|e}m\unsure{e|.} mb`
- English excerpt: `\\[-1.2ex] ... that the r\unsure{i|i}ght-han\unsure{d|.} side`
- Reason: Third false display; the ordinary mathematical prose abbreviation deuxième membre is translated right-hand side with its doubt marks preserved.

## Source-English protection

37_scan054 and37_scan055 are the only pages in this assignment marked already English. Their output bytes equal both supplied French and supplied English. Original English passages on other pages, including the bilingual SGA vocabulary lists and third-party Quillen texts, were also preserved during semantic review.

## Source syntax and attribution

The original checker compares French and English defects alike and does not itself flag source syntax shared by both. Known examples include the malformed split-dollar alternative in162-5_scan015 and the empty `$$` in78_scan116; these were reported to the book builder for edition-only syntax treatment. Suspected mathematical readings remain unchanged and are documented only in SUSPECT_READINGS.tsv and genuine CHECK_EVENTS.tsv.

Incoming letters37_scan009,014,075–076 and096 do not have an explicit statement that the body is mechanically typed. They are retained under the shared D04 decision, with neutral or explicitly signed-author headings. Handwritten tags alone are not treated as proof of mechanical medium.

---

# Checker exceptions: cotes 79 and 81

The unmodified supplied checker reports 26 pages in cote 79 and 1 in cote 81, all under `formulas`; every other assigned page passes. Every assigned English page has the exact French physical line count. These 27 pages have been checked individually. The residual flags arise from required prose translation and from the checker’s masking/parser limitations, not from an unreported mathematical change.

The explicit rules for word-signs, superscript abbreviations, ordinary words in diagrams, and movement of inserted adjectives take precedence over a contradictory checker result. Reintroducing French word-signs would violate those rules. The original reports are retained as `check79.tsv` and `check81.tsv`; the checker was not modified.

Line references below are stable IDs of the form `cote_scanNNN:line`, counted in the immutable supplied French page. Short excerpts are exact. Where one line has several equivalent signs, the reason identifies them.

| Source ID | French excerpt | English excerpt | Reason |
|---|---|---|---|
| `79_scan007:17` | `\tfrac12\text{ local}` | `\text{semi-local}` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan011:14` | `${}^{1}\!/\!{}_{2}$ local` | `semi-local` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan038:14` | `$\tfrac12$ symplectiques` | `semi-symplectic structures` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan045:9` | `simpl$^{\mathrm t}$. transitif` | `simply transitive` | The explicit abbreviation rule requires the full English word without the superscript ending; the checker treats the ending as mathematics. |
| `79_scan045:11` | `$\overline{\mathrm m}^{\mathrm s}$ groupes d'autom` | `same automorphism groups` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan046:23` | `$\overline{\mathrm m}^{\mathrm s}$ \unsure{images}` | `the same \unsure{images}` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. The second barred-m before noyau on this line is translated the same way. |
| `79_scan059:3` | `strict$^{\mathrm{mt}}$` | `strictly` | The explicit abbreviation rule requires the full English word without the superscript ending; the checker treats the ending as mathematics. |
| `79_scan059:9` | `plus $\overline{\mathrm m}$ que` | `even more than` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan078:8` | `$\tfrac12$-symplectique` | `semi-symplectic` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan078:12` | `bases $\tfrac12$ symplectiques` | `semi-symplectic bases` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan078:16` | `il suffit $\overline{\mathrm m}$` | `it even suffices` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan082:2` | `$\overline{\mathrm m}\ \lambda_0(\lambda)$` | `even take $\lambda_0(\lambda)$` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. The néc superscript abbreviation on the same line is necessarily under the superscript rule. |
| `79_scan082:13` | `$\frac12$ local` | `semi-local` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan091:2` | `Modules symplectiques libres de rang 2` | `Free symplectic modules of rank 2` | Ordinary French in diagram parboxes is translated. The checker does not mask parbox prose; the mathematical and drawing code is retained. |
| `79_scan091:4` | `Modules $\frac12$ symplectiques libres de rang 2` | `Free semi-symplectic modules of rank 2` | Both diagrams on this line contain translated parbox prose, unmasked by the checker. The half-prefix is also translated under the explicit rule. All groupoid-label prose is translated; mathematical and drawing code is retained. |
| `79_scan095:39` | `\inserted{$2^{\text e}$}` | `\inserted{second}` | The explicit abbreviation rule requires the full English word without the superscript ending; the checker treats the ending as mathematics. |
| `79_scan096:24` | `\inserted{$1/2$ direct}` | `\inserted{semidirect}` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. The indépend superscript ending on this line is expanded to independently. |
| `79_scan096:35` | `$1/2$ direct` | `semidirect` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan107:4` | `\text{un }\overline{\mathrm m}\text{ sommet }` | `\text{the same}\text{ vertex }` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. The second barred-m on this display line is translated even. |
| `79_scan127:4` | `\text{en lui }\overline{\mathrm m}\text{, donc satisfait}` | `\text{to itself}\text{, hence satisfies}` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan156:23` | `\text{non can.}^{\mathrm t}` | `\text{noncanonically}` | The explicit abbreviation rule requires the full English word without the superscript ending; the checker treats the ending as mathematics. |
| `79_scan156:26` | `la $\overline{\mathrm m}$ structure` | `the same structure` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan157:34` | `produit $½$ direct` | `semidirect product` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan158:30` | `\text{ dans lui-}\overline{\mathrm m}` | `\text{ into itself}` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan181:7` | `lui-$\overline{\mathrm m}$` | `itself` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan181:18` | `\text{ dans lui-}\overline{\mathrm m}` | `\text{ to itself}` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan182:11` | `\text{lui }\overline{\mathrm m}\text{ est alors bijectif}` | `\text{itself}\text{ is then bijective}` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan188:3` | `le $\overline{\mathrm m}$ pour` | `the same for` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan188:12` | `\text{le }\overline{\mathrm m}\text{ pour }` | `\text{the same}\text{ for }` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan196:18` | `\unsure{$\mathrm{tot}^{\mathrm t}$\|$\mathrm{tt}^{\mathrm t}$}` | `\unsure{totally\|totally}` | The explicit abbreviation rule requires the full English word without the superscript ending; the checker treats the ending as mathematics. Both doubtful alternatives are retained. |
| `79_scan209:13` | `\\[-2pt]` | `\\[-2pt]` | Checker parsing defect: it recognizes the second backslash of a row-spacing command as an opening display delimiter and swallows subsequent ordinary prose. The diagram line is identical. |
| `79_scan209:16` | `mais l'ens des homothéties apparaît` | `but the set of homotheties appears` | Ordinary prose swallowed by the erroneous display match beginning at source line 13. This prose must be translated; the actual formulas are unchanged. |
| `79_scan226:14` | `néc.$^{\mathrm t}$` | `necessarily` | The explicit abbreviation rule requires the full English word without the superscript ending; the checker treats the ending as mathematics. |
| `79_scan226:22` | `de $\overline{\mathrm m}$` | `likewise` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan226:31` | `\{\lambda,\mu\}\text{-jauge }\inserted{\text{bijective}}` | `\inserted{\text{bijective }}\{\lambda,\mu\}\text{-gauge}` | TRANSLATION_RULES expressly permits moving an inserted adjective to its English position. The checker compares the order of its opaque word masks and reports a spurious formula change. |
| `79_scan247:7` | `\text{produits }1/2\text{-directs si }` | `\text{semi}\text{direct products if }` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan251:31` | `1/2\text{ direct}` | `\text{semidirect}` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan253:7` | `\text{produits }1/2\text{ directs}` | `\text{semidirect }\text{products}` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan253:16` | `$\overline{\mathrm m}$` | `likewise` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. This line contains two such signs, translated likewise and same thing. |
| `79_scan253:20` | `de $\overline{\mathrm m}$` | `likewise` | The explicit word-sign rule requires writing out the barred-m sign for même; this form is not recognized by the checker. |
| `79_scan253:26` | `\text{prod. }1/2\text{ directs}` | `\text{semidirect }\text{products}` | The explicit half-prefix rule translates the word-sign as semi-; the supplied checker mistakes this prose sign for a mathematical fraction. |
| `79_scan254:24` | `\mathrm{surj}.` | `\mathrm{surjective}` | The ordinary adjective surj. is expanded to surjective. Its abbreviation stop lies outside the masked macro, so the checker treats its removal as a formula change. |
| `81_scan008:84` | `\rlap{ou $p=1$}` | `\rlap{or $p=1$}` | Ordinary French ou in an rlap label must be translated; rlap is not in the checker list of word-bearing macros. The mathematical formula is identical. |
| `81_scan008:104` | `\rlap{ou $p=1\Longrightarrow p=1$}` | `\rlap{or $p=1\Longrightarrow p=1$}` | Ordinary French ou in an rlap label must be translated; the mathematical implication is identical. |

## Source syntax retained in English

These are separate from the checker false positives. Source syntax and mathematical slips are retained in `english_new`; any edition-only compilation repairs must be recorded by the build process.

- `79_scan236:35–36`: a stray quote precedes the `tikzcd` option list, and further label quotes are malformed. The English retains them; the edition needs a syntax-only repair. `79_scan236:15` also has an unfinished literal parenthesis in a formula, which remains unfinished.
- `79_scan267:7`: the literal equation tag is `\tag*{(150}`. A previously supplied English closing parenthesis was removed to restore the source exactly.
- `81_scan011`: this page is protected by its “already English” state. Its diagram syntax/layout must be repaired only in the edition transform, with the original page unchanged.

All other likely source slips noticed during the full semantic reading are listed with exact lines in `SUSPECT_READINGS.tsv`. The translation does not silently adopt the proposed readings.

---

# Exceptions to the supplied page checker

The unmodified supplied checker flags 25 of the 262 assigned pages. All 262 have the French physical line count; all page markers, transcription-mark counts, diagram skeletons and net brace counts pass. The remaining flags are formula-comparison false positives. `CHECKER_EXCEPTIONS.tsv` gives exact differing French/English excerpts for all 73 affected lines. The table below accounts for every flagged page; no flagged page is omitted.

Explicit translation rules require writing out word-signs and abbreviation endings. Those rules take precedence over incomplete checker allowances. The original reports are retained as generated, not silently altered. The reader books separately receive source-syntax repairs under the parent build audit; those do not change these diplomatic page translations.

| Page | French/English line(s) | Reason and retained decision |
|---|---|---|
| 105_scan017 | 5, 7, 8, 9, 11, 12, 13, 15, 17, 18, 24, 26, 28, 40, 43, 45, 49, 51, 52, 54, 55, 56, 57 | Ordinary French service-notice words translated inside texttt. The checker treats array content as mathematics but does not mask texttt words. |
| 105_scan026 | 10, 12, 14, 15, 18, 20, 21, 22, 25, 27, 28, 31, 34 | Ordinary French notice words translated inside texttt in the log array; texttt is absent from the checker’s word-macro mask. Timestamps, numerical data and code tokens retained. |
| 105_scan028 | 65 | The ordinary output string BONJOUR becomes HELLO. Program syntax is unchanged; texttt is not masked by the checker. |
| 106_scan009 | 144, 145, 146, 147, 148, 149, 153 | Ordinary French form/log labels translated in texttt arrays. The checker does not mask texttt words. |
| 106_scan012 | 5, 16 | The barred-m word sign for même is written out as even/the same. The checker’s SIGN pattern misses unbraced mathrm and plural-s variants after whitespace normalization. |
| 106_scan017 | 16, 17 | French ordinary output strings in FORMAT are translated. Executable identifiers and syntax remain; the checker does not mask texttt words. |
| 107_scan006 | 30 | French abbreviation fonct with an uncertain superscript ending becomes the whole word functorial inside the preserved unsure mark. The checker’s SIGN pattern does not recognize this parenthesized-math form. |
| 107_scan008 | 15 | French néc with an uncertain superscript ending becomes the whole word necessarily inside the preserved unsure mark. This parenthesized-math form is outside the checker’s SIGN allowance. |
| 161-2_scan016 | 17 | ens with a superscript abbreviation ending is expanded to set-theoretically. Word masking replaces the ending by #, which the SIGN expression then fails to recognize. |
| 161-2_scan037 | 41, 62, 76 | L41/L62: superscript word endings in loc/local are expanded to locally. L76: the ordinary French word pur in a legacy rm superscript is translated pure, retaining the superscript and uncertainty. The checker masks neither legacy rm words nor all expanded word endings. |
| 161-2_scan038 | 65 | Nested inline dollar mathematics within text inside outer dollar mathematics confuses the non-nesting regex. It captures à/couvrent as formula characters; these are ordinary translated words. |
| 161-2_scan044 | 14 | The ordinary arrow label isom is expanded to isomorphism under legacy rm. The checker’s word-macro list handles braced mathrm, not the rm declaration. |
| 161-2_scan049 | 6, 9 | L6: barred-m word signs become likewise. L9: the superscript abbreviation ending in compatibilité is expanded. The checker’s SIGN pattern does not cover these masked/unbraced spellings. |
| 161-2_scan053 | 2 | Nested dollar mathematics within text macros makes the non-nesting regex classify French prose such as composantes connexes as formula content. The actual symbols and delimiters are preserved. |
| 161-2_scan066 | 13 | The plural barred-m word sign is written out as same. SIGN does not cover the unbraced mathrm m plus s form after masking. |
| 161-2_scan073 | 25 | The inserted superscript-ending abbreviation th^é is expanded to theories inside the preserved inserted mark. SIGN fails after the text ending is masked as #. |
| 161-2_scan096 | 13 | The uppercase barred-M word sign becomes Same. SIGN only recognizes lowercase m spellings. |
| 161-2_scan110 | 5, 16, 25 | L5: the ordinal word-sign 2 with unsure superscript e/o becomes unsure{second\|second}. L16/L25: barred-m becomes the same/likewise. These spellings exceed the checker’s SIGN alternatives. |
| 161-3_scan011 | 34 | The barred-m word sign becomes same. Masking the nested braced mathrm produces overline{#}, which SIGN does not recognize. |
| 161-3_scan012 | 28 | The barred-m word sign becomes same. Masking the nested braced mathrm produces overline{#}, which SIGN does not recognize. |
| 161-3_scan013 | 3 | The barred-m plural word sign becomes same. Masking the nested braced mathrm produces overline{#}, which SIGN does not recognize. |
| 161-3_scan019 | 54 | The ordinary abbreviation n with superscript circle is expanded to number. SIGN does not permit the circ control sequence as an abbreviation ending. |
| 161-4_scan010 | 40, 44 | L40: ample rel/Y is expanded to ample relative to Y; the slash belongs to the prose abbreviation. L44: barred-m becomes same. These explicit translation rules exceed the checker’s SIGN handling. |
| 161-4_scan015 | 38 | The non-nesting dollar regex captures the ordinary word finies after nested mathematics inside text, then falsely compares finite as a formula change. |
| 161-4_scan025 | 30 | The uppercase barred-M plus plural-s word sign becomes Same. SIGN recognizes neither this uppercase form nor the unbraced plural suffix. |

## Source syntax and translation limits

- 161-2_scan090:L21 contains a mathematical Sigma alternative outside math mode in the French source; its diplomatic English retains that structure. The parent applies an edition-only delimiter repair.
- 161-2_scan107 contains a text-mode xi inside a deleted alternative. The parent applies the edition-only math-mode repair; the source reading is not changed.
- 161-2_scan011:L11 `\unsure{s|{}}` has balanced grouping. Its second alternative is an empty group, not a missing brace. No speculative syntax repair was made.
- 161-3_scan037:L40 was referred to the parent for nested aligned-display syntax in the full book. Its author-written English was restored exactly; the page translation is not rewritten to disguise a build issue.
- English-only missing math delimiters on 161-2_scan056 and scan099, the accidental double-prime escape on scan063, and the malformed initial helper output on 161-4_scan003 were repaired, not treated as exceptions.
- `UNCERTAIN_ABBREVIATIONS.tsv` locates retained unresolved fragments and alternatives; `decisions.md` explains preservation of original English and context-dependent terminology. These are translation limits, not unlisted checker failures.

