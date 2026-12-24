# Open Decisions — Task 111_VI_F (cote 134-6, scans 69–80)

1. **English-written typescript mirroring between `pages/fr/` and `pages/en/`:**
   - *Case:* All 12 pages (`134-6_scan069.tex` to `134-6_scan080.tex`, *Pursuing Stacks* typescript pp. 386–397) were written by Grothendieck in English; the base `fr/` and `en/` files were byte-identical.
   - *Options:* (a) Keep identical English prose in both `fr/` and `en/`, placing French editorial `\illegible{checked: ...}` descriptions in `fr/` and English equivalents in `en/`; or (b) leave editorial `\illegible{checked: ...}` descriptions in English in both.
   - *Decision:* Applied option (a) across all 24 `\illegible{checked: ...}` entries (`EXTRA-VI-C111004`, `EXTRA-VI-C111005`, `EXTRA-VI-C111008`, `EXTRA-VI-C111012`, `EXTRA-VI-C111014`, `EXTRA-VI-C111019`, `EXTRA-VI-C111029`, `EXTRA-VI-C111039`, `EXTRA-VI-C111042`, `EXTRA-VI-C111044`, `EXTRA-VI-C111045`, `EXTRA-VI-C111048`, `EXTRA-VI-C111049`, `EXTRA-VI-C111056`, `EXTRA-VI-C111063`, `EXTRA-VI-C111068`, `EXTRA-VI-C111072`, `EXTRA-VI-C111074`, `EXTRA-VI-C111078`, `EXTRA-VI-C111087`, `EXTRA-VI-C111094`, `EXTRA-VI-C111114`, `EXTRA-VI-C111115`, `EXTRA-VI-C111123`), keeping Grothendieck's English verbatim in both `pages/fr/` and `pages/en/` while keeping editorial descriptions strictly in French in `pages/fr/` and English in `pages/en/`.

2. **Typewriter overtypes vs. mechanical key-bounce, Shift-release ghosting, and clogged slug:**
   - *Case:* Visually distinct underlying characters in the same cell were recorded with `\overtyped{old}{new}` (e.g., `\overtyped{vi}{in}terpreted` on scan 73 L16, `formu\overtyped{o}{l}a` on scan 74 L42, `(\overtyped{A}{(}Ab)` on scan 76 L17, `\overtyped{is}{ca}n` on scan 78 L26, `\overtyped{5}{\handwritten{(}}B^{\wedge}` on scan 79 L25, `no\overtyped{th}{\handwritten{ne}}` on scan 80 L10). By contrast, several cells show only mechanical typewriter artifacts: Shift-release ghosting of uppercase `H` above lowercase `h` (`The` on scan 69 L28; `The` on scan 74 L10, also with lower key-bounce shadow), a clogged `o` typebar slug printing a dark dot inside `o` (`Hom` on scan 76 L33, `of` on scan 76 L36, `for` on scan 77 L14, `of` on scan 78 L30), and slight horizontal double-strike rebound (`(33)` on scan 77 L25; `equivalence` on scan 79 L31, where base `\unsure{\overtyped{m}{u}|u}` was resolved to plain `equivalence` in `EXTRA-VI-C111116`).
   - *Decision:* Recorded only visually verifiable underlying characters as `\overtyped{old}{new}`; did not fabricate overtypes for mechanical Shift-release ghosting, clogged `o` slugs, or double-strike rebound.

3. **Remaining ambiguities retained as `\unsure{a|b}` or `\illegible{checked: ...}`:**
   - **2 remaining `\unsure{a|b}` marks** (both rated `medium` confidence, ink-favoured reading first):
     - `134-6_scan072.tex` L25 (`EXTRA-VI-C111035`): `\xout{\unsure{We|Ne}}` — cancelled two-letter word half a line below `a pseudotopos.)`; the capital letter under the `x`-strikes could be `W` or `N`.
     - `134-6_scan080.tex` L27 (`EXTRA-VI-C111126`): `\overtyped{\unsure{o|u}}{w}hen` — rounded `o` or `u` clearly visible beneath typed `w` in `when`, but the top closure is obscured by the `w`.
   - **24 settled `\illegible{checked: ...}` entries** where heavy blackening, dense `x`-overstrikes, or thick pen corrections completely obliterate the underlying character(s) even on tight enlarged closeups:
     - `134-6_scan069.tex`: L29 (`EXTRA-VI-C111004`), L35 (`EXTRA-VI-C111005`), L37 (`EXTRA-VI-C111008`).
     - `134-6_scan070.tex`: L11 (`EXTRA-VI-C111012`), L32 (`EXTRA-VI-C111014`).
     - `134-6_scan071.tex`: L9 (`EXTRA-VI-C111019`), L34 (`EXTRA-VI-C111029`).
     - `134-6_scan072.tex`: L32 (`EXTRA-VI-C111039`).
     - `134-6_scan073.tex`: L14 (`EXTRA-VI-C111042`), L17 (`EXTRA-VI-C111044`), L19 (`EXTRA-VI-C111045`), L28 (`EXTRA-VI-C111048`), L30 (`EXTRA-VI-C111049`).
     - `134-6_scan074.tex`: L15 (`EXTRA-VI-C111056`), L29 (`EXTRA-VI-C111063`).
     - `134-6_scan075.tex`: L18 (`EXTRA-VI-C111068`), L33 (`EXTRA-VI-C111072`), L36 (`EXTRA-VI-C111074`).
     - `134-6_scan076.tex`: L12 (`EXTRA-VI-C111078`), L26 (`EXTRA-VI-C111087`).
     - `134-6_scan077.tex`: L36 (`EXTRA-VI-C111094`).
     - `134-6_scan079.tex`: L26 (`EXTRA-VI-C111114`, `EXTRA-VI-C111115`).
     - `134-6_scan080.tex`: L16 (`EXTRA-VI-C111123`).

4. **Authorial mathematical and textual slips preserved verbatim (26 rows in `READING_FLAGS.tsv`):**
   - Plain-ink authorial slips were left untouched in the diplomatic text and documented in `READING_FLAGS.tsv` (`slip_or_misreading = his slip`). Substantive mathematical slips include: `scan072` L35 `small direct limits` (final object is an empty inverse limit); `scan073` L17 `topos \mathcal{N}` (for `\mathcal{A}`); `scan074` L28 ```presheaves''` (for ```cosheaves''`) and L33 `Wh_{\mathcal{A}} (15)` (for `(10)`); `scan075` L41 `choice of \mathcal{N}` (for `\mathcal{M}`); `scan077` L41 missing opposite `^{\mathrm{o}}` in `(37)` for contravariant `i \mapsto i^*`; and `scan080` L24 un-inked blank space for `\mathcal{M}` after `category`.
   - Note on `scan076` L26–27: "satisfying $A = A^{\mathrm{o}}$, namely a direct sum of one-object categories $A_i$ defined each in terms of a commutative monoid $M_i$" is mathematically sound for literal equality $A = A^{\mathrm{o}}$ (since a non-trivial arrow $x \to y$ with $x \neq y$ would contradict $A = A^{\mathrm{o}}$ unless opposite arrows coincide, and even on a single object reversing composition requires commutativity), so it is intentionally not flagged.
