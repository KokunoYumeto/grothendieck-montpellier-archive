# How the run worked: Q50_01_50_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q50_01_50_007

Page: cote 50, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:21:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:53:54 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=8
2026-12-02 11:54:43 UTC  CROP  P02 P02_c01.jpg scan_box=641,70,728,163 size=655x700
2026-12-02 11:54:43 UTC  CROP  P03 P03_c01.jpg scan_box=886,182,980,281 size=665x700
2026-12-02 11:54:44 UTC  CROP  P03 P03_c02.jpg scan_box=978,183,1167,286 size=700x381
2026-12-02 11:54:44 UTC  CROP  P05 P05_c01.jpg scan_box=795,300,1069,363 size=700x161 on=G01
2026-12-02 11:54:44 UTC  CROP  P07 P07_c01.jpg scan_box=1165,560,1396,665 size=700x318
2026-12-02 11:55:46 UTC  CROP  P07 P07_c02.jpg scan_box=564,538,730,661 size=700x519 on=G02
2026-12-02 11:55:46 UTC  CROP  X01 X01_c01.jpg scan_box=1230,412,1301,515 size=483x700 on=G02
2026-12-02 11:56:08 UTC  READINGS  places=4 letters=8 seen_sha256=3e864368284bd898d097a5f3ce89a8bad1e4d6258986920de6ad2a23a5a0c749
2026-12-02 11:58:26 UTC  APPLY  places=4 changed=4 page_sha256=3befd8920b0cf357d58cb793de15b15681027d548661d606a75334efd9292da5 answers_sha256=cd8c0fc770f733316cfbcf2ac727a2e82b048e527ed97578d7ba2168ee3ad298 unknown_commands=0
2026-12-02 11:58:26 UTC  DONE  all conditions hold
2026-12-02 12:21:35 UTC  DONE  all conditions hold
```
