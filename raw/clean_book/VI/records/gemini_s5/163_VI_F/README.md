# Task `163_VI_F` Return Summary

## Method
All 12 handwritten pages of *Les Dérivateurs* (`157-5`, scans `401`--`404`, `415`--`419`, `440`--`442`; 322 FR lines and 322 EN lines) listed in `ITEMS.tsv` were visually verified line by line from 4 overlapping full-resolution horizontal strips per page, without OCR. All four slanted marginal annotations (`scan404` L11, `scan440` L29, `scan441` L11, `scan442` L5) were rotated upright before reading. Every correction, resolved uncertainty, and settled illegibility was verified on tight enlarged closeups (`<= 680` px on the longer side) saved in `out/closeups/` (`EXTRA-VI-C163001.jpg`--`EXTRA-VI-C163097.jpg`) and visually inspected via contact sheets for accurate framing. Exact 1:1 line counts, `$` parity, and brace balance are preserved on all 12 modified FR and 12 modified EN pages.

## Counts
- Pages read: 12 / 12 (`FULL_READ.tsv`: 12 rows, all `read = yes`)
- Modified pages: 12 FR, 12 EN
- `EXTRA.tsv` rows: 97 (90 `high`, 7 `medium`, 0 `low`)
- Closeups in `out/closeups/`: 97 JPEGs (1:1 bijection with `EXTRA.tsv`, all `<= 680` px)
- `CHANGES_FR.tsv` rows: 97
- `CHANGES_EN.tsv` rows: 95 (2 FR-only refinements: `du type` -> `de type` on `scan417` L12; `Par ` -> `\overtyped{D}{P}ar ` on `scan441` L3)
- `READING_FLAGS.tsv` rows: 12 (`his slip`: 12 `sure`)
- `CHECK_EVENTS.tsv` rows: 12 (`who = CODEX_LOCAL:163_VI_F`)
- Remaining `\unsure{...}` in FR / EN: 10 / 10 (down from 106 / 106 in base)
- Settled `\illegible{checked: ...}` in FR / EN: 15 / 15 (0 raw `\illegible{N}` remaining; base `\illegible{1}` on `scan419` L23 was fully read as `utile`; 3 base `\illegible{N}` plus 12 densely obliterated cancelled spans settled with French descriptions in FR and English descriptions in EN)

## Key Substantive Findings
- `157-5_scan401.tex` L9, L15, L20, L35: Resolved closing `)` on L9 (edge mark is not a prime), restored uncancelled `Donc Reste` on L20, recorded overwritten `$\overtyped{I}{J}'$` on L35, resolved `\deleted{\varphi(i)}` on L15, and flagged authorial slips `vu=\mathrm{id}_j` (L15) and unprimed `\varphi(i)\in J', i.e. i\in I'` (L18).
- `157-5_scan402.tex` L3, L5, L13, L16: Resolved `\inserted{enfin}`, `\deleted{(et \unsure{$v_\beta$|$u_\beta$} pour}`, `faut`, `\tau_{\beta,\alpha}`, and `\deleted{\varphi(i}`; settled three opaque blots (`\deleted{\in J}`, both `v_{\beta\deleted{+1}}`); flagged reversed subscript order `\tau_{\beta,\alpha}` / `\tau'_{\beta\alpha}` on L5.
- `157-5_scan403.tex` L5, L9, L18, L21: Restored uncancelled `Une` on L9, corrected `\deleted{\unsure{vient à être}\ \unsure{en}}` -> `\deleted{n'ont à être \unsure{en|re}}` on L21, resolved `\overtyped{\beta'}{\alpha}` and `\deleted{\varphi}`, and flagged three authorial slips (`\tau'_{\alpha,\beta}:i_\beta\longrightarrow i_\alpha` on L7, `\alpha=\alpha'_0+1` on L15, `il n'y a en tenir compte` on L21).
- `157-5_scan404.tex` L13, L16, L21, L28: Corrected critical mathematical misreading `(par restriction sur $\alpha$)` -> `(sans restriction sur $\alpha$)` on L13; resolved `\deleted{\varphi}`, `\deleted{\beta}`, `ces`, and `\overtyped{des}{dans}`; verified rotated margin note L11 verbatim.
- `157-5_scan415.tex` L9, L12, L14, L20, L28: Corrected `$\mathbb{J}$` -> `$\overtyped{I}{J}$`, `$\deleted{\unsure{\varphi}}J'$` -> `$\overtyped{\varphi}{J}'$`, `\unsure{donc}` -> `soit`, and removed spurious prime in `\overline{u}^{\prime}_\alpha` -> `\overline{u}_\alpha`; resolved `\deleted{\overline{j}_\alpha}`, `OPS`, `;`, `\overtyped{\beta}{\alpha}`, `-def`, `ordinal infini`.
- `157-5_scan416.tex` L8--L23: Resolved 20+ uncertainties on this densely cancelled draft leaf, including `\unsure{aux}` -> `à ces` (L17, parallel to L14), `tout cardinal` -> `tt cardinal` (L8, L11), `cel`/`impliquent` -> `cela`/`implique` (L11, flagged as singular-verb agreement slip), `\overtyped{1}{2})` and `\overtyped{2}{1})` (L8/L11, flagging duplicate `2)` on L14), `(resp. devant $\pi$)`, `préord.`, `envisagé`, `\deleted{$J$ l'étant ]}`, `$J$ l'étant.`, and `$I'\to J'$`.
- `157-5_scan417.tex` L9, L12, L15, L21: Corrected `du type` -> `de type` (L12); resolved `filtrante`, colon `:`, `\deleted{stab}`, `grd`, `\inserted{ég.lmt}`, `pas eu`, `était`, `seulement`.
- `157-5_scan418.tex` L12, L13, L17: Corrected misread `(aaaa)` on L17 and resolved L13 tag to `$(****)$`; resolved `j_{\alpha_0}`, `ainsi`, `vérifiées`; flagged authorial slip `dans $J$` (for `$J'$`).
- `157-5_scan419.tex` L12--L51: Recovered dropped word `si` on L35 (`donc si`); fixed unmatched parenthesis on L48 (`\operatorname{Ob}(\underline S(\pi)\, ,` -> `\inserted{\operatorname{Ob}}\underline S(\pi),`, where the curved stroke is the insertion caret); fully read `\illegible{1}` on L23 as `utile` (`\deleted{$\pi$ étant utile pour $M$,}`); resolved `\overtyped{d}{c}'`, `\overtyped{b}{a}'`, `\deleted{\underline S}`, and `$x$`.
- `157-5_scan440.tex` L7--L27: Corrected `\unsure{sont en évidence}` -> `sont évidentes` (L27); resolved `\deleted{\underline S}`, `de`, `\deleted{et}`, `a`; settled illegible mark under `M` on L7.
- `157-5_scan441.tex` L3, L9, L12: Corrected `$\therefore$` -> `où` (L3) and `alors` -> `donc` (L9); resolved `\overtyped{D}{P}ar`, `\deleted{\mathrm{Ob}}`, `tels`, `\deleted{sous-catég}`, `similaire`; verified rotated margin note L11 verbatim; flagged both authorial slips writing `\underline S` for `\underline T` on L3.
- `157-5_scan442.tex` L3, L5, L6: Resolved `\deleted{$f$}`, unaccented `cela` in rotated margin note L5, and abbreviated `véritablemt` on L6; flagged authorial gender-agreement slip `vraie` (L3, continuing masculine `l'énoncé`).

## Breakdown by page
- `157-5_scan401.tex`: 8 EXTRA (`EXTRA-VI-C163001`--`EXTRA-VI-C163008`), 2 flags (L15; L18)
- `157-5_scan402.tex`: 8 EXTRA (`EXTRA-VI-C163009`--`EXTRA-VI-C163016`), 1 flag (L5)
- `157-5_scan403.tex`: 4 EXTRA (`EXTRA-VI-C163017`--`EXTRA-VI-C163020`), 3 flags (L7; L15; L21)
- `157-5_scan404.tex`: 7 EXTRA (`EXTRA-VI-C163021`--`EXTRA-VI-C163027`), 0 flags
- `157-5_scan415.tex`: 10 EXTRA (`EXTRA-VI-C163028`--`EXTRA-VI-C163037`), 0 flags
- `157-5_scan416.tex`: 19 EXTRA (`EXTRA-VI-C163038`--`EXTRA-VI-C163056`), 2 flags (L11; L14)
- `157-5_scan417.tex`: 9 EXTRA (`EXTRA-VI-C163057`--`EXTRA-VI-C163065`), 0 flags
- `157-5_scan418.tex`: 5 EXTRA (`EXTRA-VI-C163066`--`EXTRA-VI-C163070`), 1 flag (L17)
- `157-5_scan419.tex`: 10 EXTRA (`EXTRA-VI-C163071`--`EXTRA-VI-C163080`), 0 flags
- `157-5_scan440.tex`: 6 EXTRA (`EXTRA-VI-C163081`--`EXTRA-VI-C163086`), 0 flags
- `157-5_scan441.tex`: 8 EXTRA (`EXTRA-VI-C163087`--`EXTRA-VI-C163094`), 2 flags (L3; L3)
- `157-5_scan442.tex`: 3 EXTRA (`EXTRA-VI-C163095`--`EXTRA-VI-C163097`), 1 flag (L3)
