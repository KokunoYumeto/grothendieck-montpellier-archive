# Open Decisions — Task 113_VI_F (cote 134-6, scans 93–104)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-6_scan093.tex` to `134-6_scan104.tex`, *Pursuing Stacks* typescript pp. 410–421) were written by Grothendieck in English; the base `fr/` and `en/` files were byte-identical, including three pre-existing English `\illegible{checked: ...}` tags (`scan095` L55, `scan102` L39, `scan103` L37) and three English editorial margin descriptions (`scan096` L29, `scan100` L19, `scan102` L22).
   - *Decision:* Kept Grothendieck's diplomatic English prose verbatim in both `pages/fr/` and `pages/en/`, localized all 33 `\illegible{checked: ...}` editorial notes and all 3 editorial margin descriptions into French in `pages/fr/` and English in `pages/en/` (removing the false deletion at `scan103` L37 where only a floating ink blot sits above `o` in `k-Mod`), and recorded all 131 actual English-file edits in `CHANGES_EN.tsv` (omitting only the two margin notes `scan096` L29 and `scan100` L19 where `en/` was already in English and unchanged).

2. **Literal `x` characters over spaces inside `\xout{...}`:**
   - *Case:* Base transcriptions on `scan100` L12, L36, L37, L38 and `scan103` L20, L22, L40 transcribed typewriter `x`-overstrikes across word spaces and blank calligraphic slots as literal letter `x` inside `\xout{...}` (e.g. `\xout{Ixleavextoxthexreaderx(ifxneeded)}`, `\xout{orxequivalentlyxstill}`).
   - *Decision:* Normalized x-ed word spaces inside `\xout{...}` to ordinary spaces, matching the diplomatic convention used on neighboring pages (`scan093` L38, `scan094` L35, `scan097` L21, `scan099` L30, L51).

3. **Medium-confidence overtypes and obscured underlying ink:**
   - Five `EXTRA` entries are marked `confidence = medium`:
     - `EXTRA-VI-C113010` (`scan093` L39): bold handwritten `n` over an obscured typed letter in `envisioned`.
     - `EXTRA-VI-C113029` (`scan095` L36): handwritten caret `\^{}` over a struck/covered typed mark after `A`.
     - `EXTRA-VI-C113032` (`scan095` L50): handwritten outer parentheses and capital `X` over a heavily inked x-height typed `x` in `\underline{Z}^{(X(a))}`.
     - `EXTRA-VI-C113092` (`scan101` L58): handwritten `small direct limits` written over typed `direct p...` whose 16-character typewriter-grid span matches `direct products` (`d-i-r-e-c-t` and `p-r-o` visible, tail obscured by heavy pen ink).
     - `EXTRA-VI-C113118` (`scan103` L31): bold handwritten `k'` over an obscured typed letter with ascender and lower loop.
   - Mechanical key-bounce shadows (`scan097` L09 `The`, `scan102` L24 `The`, `scan103` L40 `k-Modules`) and ink-filled `o` bowls (`scan094` L24 `or`, `scan097` L24 `lows`) were verified on tight closeups and not turned into fabricated overtypes; the false overtypes at `scan097` L09 and `scan103` L40 were cleaned to plain text.
   - All 33 genuinely obliterated characters/groups where underlying ink cannot be read reliably on 680 px closeups are settled as `\illegible{checked: ...}` rather than guessed. Zero `\unsure{...}` tags remain across the 12 pages.
