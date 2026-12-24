# Open decisions and editorial conventions for task `090_VI_F` (`134-4/48..59`)

1. **English-written *Pursuing Stacks* typescript pages (FR/EN mirroring).**
   - *Case:* All 12 scans (`134-4/48..59`, typescript pp. 135--146) were written by Grothendieck in English, so the FR and EN base files both carry his verbatim English text (differing only at `scan057` L21, where the base FR file had misread a slanted English marginal note as French).
   - *Decision:* Keep Grothendieck's English verbatim in both `pages/fr/` and `pages/en/`, mirroring every ink fix identically across both copies. At `scan053` L20, the `\illegible{checked: ...}` editorial gloss is set in French in FR (`checked: 1 lettre biffée à l'encre`) and in English in EN (`checked: 1 letter crossed out in ink`). At `scan057` L21, the rotated closeup established the marginal note is English (`NB d) a consequence of f)`), so both FR and EN receive `\margin{\uline{NB} d) a consequence of f)}`.

2. **Overtyped cells vs. retraced ink.**
   - *Case:* Typewriter overstrikes and pen corrections over typed letters are frequent across `134-4/48..59`.
   - *Decision:* Use `\overtyped{old}{new}` whenever the underlying typed character(s) are plainly legible on enlarged closeups (never `\over{}`). Where a handwritten letter merely retraces a faint typed occurrence of the same letter without a clear distinct underlying letter (e.g., `scan055` L45 `$\handwritten{h}_W = h_M$`, replacing nonsensical `$\overtyped{h}{h}_W$`), transcribe the live letter without inventing a hidden character.

3. **Typewriter shift-release bounce on `The`.**
   - *Case:* At `scan048` L39, `scan050` L14 and L33, `scan051` L44/45, `scan053` L27, `scan057` L37, and `scan059` L48, a faint partial upper/lower impression of `H` appears around `h` in `The` due to mechanical shift release after capital `T`.
   - *Decision:* Treated as typewriter mechanical bounce (not a deliberate correction), except at `scan055` L43 where a full typed capital `H` is explicitly overwritten in pen with lowercase `h` (`T\overtyped{H}{h}e`), and `scan055` L28 where unedited `THe` remains as typed.

4. **Typed `F1(M)` with handwritten diagonal slash.**
   - *Case:* On `scan048` L17, `scan049` L33, `scan054` L23, and `scan055` L8 and L13, Grothendieck typed `F1(M)` and drew a diagonal pen slash through the `1` to represent `Fl(M)` / `$F\ell(M)$`.
   - *Decision:* Keep the existing base-page reading (`Fl(M)` / `$F\ell(M)$`); no macro-only churn introduced.

5. **Genuinely obscured blots and remaining doubts kept unchanged.**
   - *Case:* After enlarged closeups, the following places remain genuinely obscured by heavy ink blots, dense hatching, or overlapping lines and are kept as marked in the base text rather than guessed:
     - `scan049` L43: `modeli\xout{\illegible{1}}` (pen scribble over first of two x-ed letters, likely `ze` or `se`).
     - `scan050` L23: `ob\overtyped{\unsure{g}}{j}ects` (underlying letter heavily covered by thick pen `j`).
     - `scan051` L22: `\xout{\illegible{1}}` (6 x-ed letters overlapped by `(page 95)` above).
     - `scan051` L35: `tr\overtyped{\unsure{x}}{\unsure{h}}ough` (typed `h` with small pen cross/blot on arch; logged as `his slip` for `through`).
     - `scan051` L41: `\xout{\unsure{x}}` (heavily blotted single typed character/dash).
     - `scan054` L27 (`$h_M$\xout{\illegible{1}}`) and L31 (`O-connected\xout{\illegible{1}}`): heavily scribbled out in black pen.
     - `scan055` L35: `\deleted{\illegible{1}}` (densely hatched oval blot after `$h_W$`, likely a cancelled `(*)` reference moved to L37).
     - `scan059` L19: `homotopi\unsure{sms}\handwritten{|}only.` (middle letter covered by a solid ink block).
