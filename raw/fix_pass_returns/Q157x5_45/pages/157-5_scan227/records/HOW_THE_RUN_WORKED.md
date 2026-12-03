# How the run worked: Q157x5_45_157-5_227

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_45_157-5_227

Page: cote 157-5, scan 227. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:26 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=29
2026-12-03 15:33:21 UTC  CROP  P02 P02_c01.jpg scan_box=362,225,458,310 size=700x620
2026-12-03 15:33:21 UTC  CROP  P03 P03_c01.jpg scan_box=221,315,383,402 size=700x376
2026-12-03 15:33:22 UTC  CROP  P04 P04_c01.jpg scan_box=1113,277,1235,357 size=700x459
2026-12-03 15:33:22 UTC  CROP  P06 P06_c01.jpg scan_box=403,562,492,643 size=700x637
2026-12-03 15:33:22 UTC  CROP  P07 P07_c01.jpg scan_box=937,532,1052,603 size=700x432
2026-12-03 15:33:22 UTC  CROP  P15 P15_c01.jpg scan_box=235,1365,363,1449 size=700x459
2026-12-03 15:33:22 UTC  CROP  P17 P17_c01.jpg scan_box=1003,1252,1566,1373 size=700x150
2026-12-03 15:33:23 UTC  CROP  P22 P22_c01.jpg scan_box=1164,1590,1252,1678 size=700x700
2026-12-03 15:33:23 UTC  CROP  P23 P23_c01.jpg scan_box=1252,1586,1356,1671 size=700x572
2026-12-03 15:33:23 UTC  CROP  P25 P25_c01.jpg scan_box=434,1938,617,1995 size=700x218
2026-12-03 15:33:23 UTC  CROP  P30 P30_c01.jpg scan_box=12,44,401,533 size=557x700 on=G01
2026-12-03 15:33:23 UTC  CROP  P11 P11_c01.jpg scan_box=649,875,748,960 size=700x601 on=G02
2026-12-03 15:34:18 UTC  CROP  P30 P30_c02.jpg scan_box=19,109,252,352 size=671x700 on=G01
2026-12-03 15:34:41 UTC  READINGS  places=11 letters=11 seen_sha256=2d085e62bad2eac0beda7b4298e2786e3cdc01b7d36df57ec945ec0fc81dd604
2026-12-03 15:36:37 UTC  CROP  X01 X01_c01.jpg scan_box=938,1374,1645,1488 size=700x113 on=G03
2026-12-03 15:37:39 UTC  APPLY  places=11 changed=11 page_sha256=72b0b22ee43c82f3de3362d28ad3403bed2c7adf18691f40f692a7e9d2e125bc answers_sha256=bab82c24008a6ed5b982bd1173ce3c719cc1ba7288e7df770a1830c3c8fcc0c6 unknown_commands=0
2026-12-03 15:37:39 UTC  DONE  all conditions hold
2026-12-03 15:58:09 UTC  APPLY  places=11 changed=11 page_sha256=72b0b22ee43c82f3de3362d28ad3403bed2c7adf18691f40f692a7e9d2e125bc answers_sha256=fa7cbee83d0ba4440121a0137422a79d3900562e9288d0b5371b4a56149fc025 unknown_commands=0
2026-12-03 15:58:09 UTC  DONE  all conditions hold
2026-12-03 16:05:10 UTC  DONE  all conditions hold
```
