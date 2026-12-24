# Open Decisions — Task 122_VI_F (cote 134-7, scans 77–88)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-7_scan077.tex` through `134-7_scan088.tex`, *Pursuing Stacks* typescript pp. 518–529, folios 76–87, sections 123–124) were written in English by Grothendieck; all 12 base `fr/` and `en/` files were byte-identical.
   - *Options:* (a) Keep identical diplomatic English prose in both `pages/fr/` and `pages/en/`, writing French editorial descriptions inside `\illegible{checked: ...}` in `pages/fr/` and English equivalents in `pages/en/`; or (b) leave `\illegible{checked: ...}` in English in both.
   - *Decision:* Applied option (a) across all 26 `\illegible{checked: ...}` entries (`EXTRA-VI-C122006`, `011`, `013`, `019`, `021`, `028`, `032`, `038`, `041`, `062`, `066`, `074`, `077`, `084`, `093`, `094`, `106`, `108`, `115`, `128`, `134`, `141`, `162`, `168`, `177`, `181`).

2. **Mechanical basket-shift lag after capitals (`Hot`, `Hotab`, `The`, `One`):**
   - *Case:* Grothendieck's typewriter exhibits recurrent Shift-release lag immediately following a capital letter, leaving a slightly lowered (or raised) partial strike of the next lowercase letter (`o`, `h`, or `n`) before it is re-struck cleanly on the baseline:
     - Normalized out of false base `\overtyped`/`\unsure` markup: `134-7_scan077.tex` L32 and L42 (`H\overtyped{e}{o}t$_1$(k)` -> `Hot$_1$(k)`, `EXTRA-VI-C122004`, `005`), `134-7_scan083.tex` L64 (`H\overtyped{o}{o}t_{0}(k)` -> `Hot_{0}(k)`, `EXTRA-VI-C122096`), `134-7_scan085.tex` L8 (`H\unsure{o}t$_{\circ}$(k)` -> `Hot$_{\circ}$(k)`, `EXTRA-VI-C122117`), `134-7_scan086.tex` L46 (`H\unsure{o}tab$_0$(k)` -> `Hotab$_0$(k)`, `EXTRA-VI-C122149`).
     - Inspected on closeups and left plain: `134-7_scan078.tex` L12 (`Hot`), `134-7_scan083.tex` L13 and L21 (`The`), `134-7_scan086.tex` L44 (`One`), `134-7_scan087.tex` L46 (`The`, raised `H` ghost above `h`), `134-7_scan088.tex` L15 (`The`, lowered `h` ghost) and L44 (`Hotab`).
   - *Decision:* Normalized all five base false-overtype/doubt tags to plain letters and left the remaining mechanical Shift-lag double-strikes plain, matching prior Book VI packets (`109_VI_F`, `110_VI_F`).

3. **Reinforced/clarified handwritten symbols with circled marginal labels and minor non-overtype artefacts:**
   - *Case:*
     - `134-7_scan083.tex` L36–48: handwritten `H` drawn heavily over earlier `\pi`, accompanied by marginal circled `H` (`\margin{\textcircled{H}}`); left as `\handwritten{H}` matching base rather than adding nested `\overtyped` on every repetition.
     - `134-7_scan087.tex` L11: bold handwritten `\Sigma` in `\handwritten{\Sigma}_{ab}` overwrites a faint earlier handwritten symbol (possibly `\Omega` or `L`), clarified by marginal circled `\Sigma_{ab}`; preserved base `\margin{$\Sigma_{ab}$ (circled)} ... $\handwritten{\Sigma}_{ab}$`.
     - `134-7_scan080.tex` L27: a stray typed `k` sits floating above the `i` of `\xout{induced by}`; removed the erroneous base `\handwritten{\unsure{k}}` placed after `powers.}` (`EXTRA-VI-C122053`) without inserting a stray inline `k`.
     - `134-7_scan088.tex` L9: in `context`, the typed `t` is squeezed at half-spacing between `n` and `e` (recovering from omitted `t` in `conext`); kept plain `context` since no letter is replaced.
     - `134-7_scan088.tex` L41: beneath the right-margin `e` of `here` sits a tiny dark ink flick (possibly a squeezed handwritten period at paragraph end); resolved `her\unsure{e}` -> `here` (`EXTRA-VI-C122179`) without fabricating punctuation.
     - Mechanical key-bounce / ambiguous heavy strikes inspected on closeups and left plain: `134-7_scan078.tex` L18 (`(S^i,S^n)`), `134-7_scan080.tex` L38 (`earlier`), `134-7_scan082.tex` L13 (`over`) and L46 (`X`), `134-7_scan085.tex` L40 (`afterwards,`).

4. **Step-shaped paragraph break sign on `134-7_scan087.tex` L26:**
   - *Case:* Grothendieck drew a step-shaped paragraph break mark both in the left margin and inline between `sense.` and `As for a formal autoduality,`.
   - *Decision:* Preserved base `\margin{$\ulcorner$ (paragraph sign)}...\handwritten{$\rceil$}` and the following paragraph break at L28 verbatim.

5. **Settled `\illegible{checked: ...}` items (26) and medium-confidence decodes (3); `0` remaining `\unsure`:**
   - All **41 / 41** base `\unsure` tags were resolved on enlarged closeups (`0` remaining `\unsure`).
   - Of **14** base `\illegible` tags, **5** were fully decoded (`EXTRA-VI-C122064` `11\overtyped{7}{\handwritten{5}}`, `090` `\xout{hence}`, `091` `\xout{by}`, `148` `\xout{so far}`, `169` `\xout{due}`), **1** was partially decoded (`EXTRA-VI-C122013` recovering `puzz` after 5 obscured `x`-struck characters), and **8** remained genuinely obliterated and were settled with `\illegible{checked: ...}`.
   - **26 items total carry `\illegible{checked: ...}`** (French in `pages/fr/`, English in `pages/en/`):
     - `EXTRA-VI-C122006` (`scan077` L43): 1 blackened character after `object`.
     - `EXTRA-VI-C122011` (`scan078` L14): 1 blackened word before `\inserted{may}`.
     - `EXTRA-VI-C122013` (`scan078` L16): 5 obscured `x`-struck characters before two spaces and `puzz`.
     - `EXTRA-VI-C122019` (`scan078` L36): 4 typed letters covered by bold handwritten `chem` in `schematic`.
     - `EXTRA-VI-C122021` (`scan078` L37): 1 blackened mark between `will` and `turn`.
     - `EXTRA-VI-C122028` (`scan079` L24): 2 typed letters covered by bold handwritten `Ab`.
     - `EXTRA-VI-C122032` (`scan079` L27): 1 pen-blackened letter after `well` (not `x`-struck `k`).
     - `EXTRA-VI-C122038` (`scan079` L34): 1 pen-blackened superscript mark above typed `\wedge` in $S^{n\wedge}$.
     - `EXTRA-VI-C122041` (`scan079` L37): 1 pen-blackened underlined character before `the prime field`.
     - `EXTRA-VI-C122062` (`scan081` L16): 2 letters struck by diagonal pen slashes before `in`.
     - `EXTRA-VI-C122066` (`scan081` L22): 1 word blackened by pen loops before `\inserted{are}`.
     - `EXTRA-VI-C122074` (`scan081` L43): 2 pen-blackened letters before space and `x`-struck `thi` at right edge (refuting base `With`).
     - `EXTRA-VI-C122077` (`scan082` L7): 1 pen-blackened letter inside `symbols`.
     - `EXTRA-VI-C122084` (`scan082` L23): 1 pen-blackened character after `\inserted[typed]{(total)}`.
     - `EXTRA-VI-C122093` (`scan083` L48): 1 pen-blackened character between `=` and `\handwritten{k}`.
     - `EXTRA-VI-C122094` (`scan083` L50): 1 typed letter covered by bold handwritten `k` in `\pi_n(X,k)`.
     - `EXTRA-VI-C122106` (`scan084` L32): 1 typed letter covered by bold handwritten `x` in `fix`.
     - `EXTRA-VI-C122108` (`scan084` L37): 1 typed letter covered by bold handwritten `z` in `Hurewicz`.
     - `EXTRA-VI-C122115` (`scan084` L53): 1 pen-blackened letter at end of `fibration` (not `x`-struck `s`).
     - `EXTRA-VI-C122128` (`scan085` L33): 1 obscured struck mark before the final comma of the display.
     - `EXTRA-VI-C122134` (`scan085` L40): 2 `x`-struck characters before `\overtyped{1}{\handwritten{2}}` (second resembles `1`).
     - `EXTRA-VI-C122141` (`scan086` L26): 3 `x`-struck letters after `indepen` at right margin (first shows `d` ascender, likely `dan` before `dant` on L27, middle obscured).
     - `EXTRA-VI-C122162` (`scan087` L31): 1 obscured `x`-struck letter after `help` (not literal `x`).
     - `EXTRA-VI-C122168` (`scan087` L46): 1 pen-blackened superscript mark after `-` in $D^-(Ab_k)$.
     - `EXTRA-VI-C122177` (`scan088` L39): 1 pen-blackened letter at end of `functor` (contextually plural `s`, solidly obliterated by ink).
     - `EXTRA-VI-C122181` (`scan088` L45): 1 pen-blackened word before typed `a` and handwritten `\inserted{s a}`.
   - **3 items carry `confidence = medium`:**
     - `EXTRA-VI-C122060` (`scan081` L7): `Ho\overtyped{m}{t}ab_0(k)` — typed `t` stem overlaps middle leg where `m` vs `n` sits (`m` matches `Hom`->`Hot` slip).
     - `EXTRA-VI-C122166` (`scan087` L39): `com\overtyped{)o}{pl}exes` + `coc\overtyped{ah}{ha}in` — `o`->`l` and `ah`->`ha` are certain; curved arc inside `p` matches AZERTY top-row neighbor `)` directly above `p`.
     - `EXTRA-VI-C122176` (`scan088` L39): ```r\overtyped{ie}{es}triction''` — `i`->`e` dot/stem is certain; underlying `e` crossbar inside `s` is slightly crowded.
