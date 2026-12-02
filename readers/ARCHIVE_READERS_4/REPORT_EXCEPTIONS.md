# Exceptions to the supplied comparison checker

The unmodified supplied `tools/check_pages.py` reports 30 flagged pages out of 275. All 275 pages have matching line counts, scan/page marks and transcription-mark counts. Every flag is listed below, and no flag is silently discarded.

These flags are limitations of the supplied regular-expression parser: valid row-spacing commands and escaped dollar signs can be mistaken for mathematical delimiters; nested prose boxes and diagram labels can be treated as formulas; prescribed word-sign and abbreviation expansions can be rejected. They are **not** a claim that the French manuscript was reread or corrected.

The prompt restricts exceptions to malformed French while also requiring these legitimate translations. Those requirements conflict in these cases. The recorded decision is to preserve the faithful English and the original checker output, explain the exact differences, and supplement the checker with line/mark/diagram review and saved structural checks. See `OPEN_DECISIONS.md` and the review-specific reports.

## 36_scan008, source line(s) 19

**Difference:** French $\hat{\mathrm m}$ is written as same in English

Hat-m is a word sign for même; translation rules require writing it out, but supplied SIGN regex allows bar/overline m only.

## 36_scan031, source line(s) 62

**Difference:** French $\widehat{\mathrm m}$ is written as likewise in English

Widehat-m is a word sign for même; translation rules require writing it out, but supplied SIGN regex only recognizes bar/overline m.

## 36_scan032, source line(s) 31

**Difference:** Prose beside the literal escaped dollar \$ is misclassified as math

The supplied MATH regex treats the escaped \$ inside a deletion/doubt as an opening math dollar, so subsequent translated prose enters its formula comparison. Both source and translation have matching delimiters after restoring line64.

## 36_scan048, source line(s) 6

**Difference:** \\[-.6ex] is parsed as a math display opener by the supplied checker

The optional spacing after a tabular row break (also line8) is valid LaTeX; the unanchored \[ regex starts at its second backslash and absorbs following translated prose. True formulas and drawing code match.

## 36_scan054, source line(s) 3,51,66,71

**Difference:** \\[-2pt], \\[-4pt], \\[-9pt] are misread as display openers

Valid tabular optional row spacing is parsed by the supplied formula regex from the second backslash; this absorbs translated prose. True formulas and drawing code match.

## 36_scan081, source line(s) 22

**Difference:** Bare = after text{unsure{du|de}. } is translated into the word-sign same/likewise rather than retained as mathematical equality.

TRANSLATION_RULES and glossary $=$=meme rule. Here the sign introduces the corresponding primed inclusion chain. The checker cannot recognize this mixed text/math form as a word sign.

## 39_scan010, source line(s) 16

**Difference:** formulas

French `nilp$^{\mathrm{ts}}$` is expanded as English `nilpotent` inside the same uncertain, underlined alternative. The superscript is an abbreviation ending, expressly required to disappear by TRANSLATION_RULES. The checker masks `\mathrm{ts}` to `#`, leaving `$^{#}$`, which its SIGN regular expression does not recognize.

## 53_scan003, source line(s) 22

**Difference:** superscript word ending

The French p with superscript t is translated as point; the checker masks the ending as $^{#}$ and does not recognize it as a permitted word abbreviation.

## 53_scan006, source line(s) 6,9

**Difference:** superscript word endings

French abbreviation endings for p(t) and généris(t) are written out in English; no mathematical power was removed.

## 53_scan007, source line(s) 19,21,23,38,42

**Difference:** superscript word endings; same sign

loc(l), pass(ge), and p(ts) are ordinary abbreviated words; the isolated = on line 38 means même. The checker does not accept their particular masked forms.

## 53_scan008, source line(s) 15,25

**Difference:** rational-over shorthand; same sign

rat $/k$ becomes rational over $k$ at line 15; même at line 25 becomes the English word. The counter-based checker may attach the extra $k$ to an earlier identical occurrence.

## 53_scan009, source line(s) 13,17

**Difference:** rational-over shorthand; same sign

rat $/k$ becomes rational over $k$ at line 13; même at line 17 becomes the English word. The counter-based checker may attach the extra $k$ to an earlier identical occurrence.

## 53_scan010, source line(s) 29–39 (words at 31–32,34–35,37–38)

**Difference:** text boxes inside mathematics

The display contains parbox prose and nested inline mathematics. Ordinary French prose is translated; the checker masks text macros but not parbox contents.

## 53_scan011, source line(s) 37;40–47 (words at 42–45)

**Difference:** word endings; text boxes inside mathematics

The v^r/v^s alternatives at line 37 mean valeurs and are expanded. Lines 40–47 contain translated parbox prose that the formula masker does not remove.

## 53_scan012, source line(s) 10–17 (words at 12–15)

**Difference:** text boxes inside mathematics

The array contains prose in parboxes with nested inline mathematics. The French prose is translated and the formulas are retained; the checker treats the unmasked prose as mathematics.

## 53_scan026, source line(s) 19–29 (prose at 23,26)

**Difference:** display-regex false start

The MATH regex starts a display at the second backslash of a row break with optional spacing, \[-2pt], and consumes text through the later display terminator. The resulting comparison wrongly includes translated prose.

## 53_scan031, source line(s) 37

**Difference:** ordinary word outside a text macro in math

French de after the inserted affine in an inline formula is ordinary prose and becomes of. The checker leaves that bare word unmasked.

## 71_scan010, source line(s) 14,16,26

**Difference:** superscript word endings

Transcribed abbreviation endings for mutuellement / relativement are expanded into ordinary English words; the masked superscripts are not accepted by the checker.

## 75_scan006, source line(s) 41,49

**Difference:** word ending; semi- word sign

trivially replaces both superscript endings on line 41. The fraction 1/2 before direct on line 49 means semi-, hence semidirect; it is not a mathematical factor.

## 75_scan009, source line(s) 47,89

**Difference:** semi- word sign

The fraction 1/2 before direct means semi-, hence semidirect on both lines. The supplied SIGN expression accepts some forms of one-half but not \frac{1}{2}.

## 75_scan014, source line(s) 44–58 (words at 47–48);89–104 (word at 97)

**Difference:** ordinary node text inside a display

French node labels naming a vector space / projective space are translated. The checker does not mask ordinary node text inside the larger mathematical display.

## 75_scan016, source line(s) 31–35

**Difference:** minipage inside math; word endings

The prose minipage begins inside a dollar-math wrapper, so the regex pairs its nested dollar signs incorrectly and reports translated prose as formulas. The abbreviation endings in fidèlement and application on line 35 are also legitimately written out.

## 75_scan019, source line(s) 16–51 (prose at 33,50)

**Difference:** minipage inside math

A minipage is enclosed in math delimiters and contains both prose and inner diagrams. Its ordinary prose is translated; the flat regex compares that prose as part of a formula.

## 75_scan027, source line(s) 8,27

**Difference:** ordinal word; same sign

2 with superscript ième before mb is translated as second side, with no superscript left. The inserted = on line 27 means the same.

## 104_scan009, source line(s) 17–27 (prose at 22)

**Difference:** display-regex false start

The regex mistakes the second backslash in a row break \[-.8em] for a display opener and consumes the subsequent ordinary sentence. That French sentence is translated.

## 104_scan016, source line(s) 2

**Difference:** ordinal word with alternatives

The second property is written with 2 and three uncertain French ordinal endings. English retains three unsure alternatives second|second|second, with no mathematical superscript.

## 151_scan034, source line(s) 6–9 (false math span); 4 (word signs)

**Difference:** formulas

The French source line break `\\[-.35em]` is mistaken by MATH's unguarded `\\\[` alternative for a display opener. The resulting overlong span includes French `que` versus English `that`, ordinary translated prose. The separately reported `$=$` is the word sign for même, correctly expanded. All real formulas and drawing commands are preserved.

## 151_scan035, source line(s) 45–54, especially 47

**Difference:** diagrams

An outer TikZ picture contains an inner TikZ picture in a node. TIKZ's nonrecursive regex stops at the inner `\end{tikzpicture}` on line 51, so its brace-stripping skeleton retains ordinary node text `un rev.` versus `a covering` from line 47. The only unequal fragments of the compared skeleton are those translated words. The drawing code is unchanged.

## 151_scan070, source line(s) 25 and 27

**Difference:** formulas

French `$=^{\mathrm s}$` means mêmes and becomes `same`; `$\frac12$` before simplicial becomes `semi-`. Both are required word-sign expansions. The latter is recognized by SIGN, but `$=^{\mathrms}$` after whitespace removal is not, because the regex allows `=\mathrm{s}` but not the superscript-braced variant.

## 151_scan073, source line(s) 4

**Difference:** formulas

French `$=^{\mathrm s}$` becomes `same` in “the same axioms.” It is the same unrecognized superscript plural word sign as 151_scan070.
