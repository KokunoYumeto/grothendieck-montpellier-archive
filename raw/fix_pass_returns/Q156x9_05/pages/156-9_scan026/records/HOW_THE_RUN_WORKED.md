# How the run worked: Q156x9_05_156-9_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_05_156-9_026

Page: cote 156-9, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 15:39:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.90)).

## The log

```
2026-12-03 15:32:15 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=18
2026-12-03 15:33:26 UTC  CROP  P02 P02_c01.jpg scan_box=297,193,546,265 size=700x202
2026-12-03 15:33:26 UTC  CROP  P03 P03_c01.jpg scan_box=890,180,1215,266 size=700x185
2026-12-03 15:33:27 UTC  CROP  P04 P04_c01.jpg scan_box=849,267,963,344 size=700x473
2026-12-03 15:33:27 UTC  CROP  P05 P05_c01.jpg scan_box=1177,259,1320,346 size=700x426
2026-12-03 15:33:27 UTC  CROP  P08 P08_c01.jpg scan_box=318,741,471,817 size=700x348
2026-12-03 15:33:27 UTC  CROP  P10 P10_c01.jpg scan_box=312,1042,403,1105 size=700x485
2026-12-03 15:33:28 UTC  CROP  P11 P11_c01.jpg scan_box=299,1228,484,1307 size=700x299
2026-12-03 15:33:28 UTC  CROP  P14 P14_c01.jpg scan_box=989,1655,1602,1782 size=700x145
2026-12-03 15:33:28 UTC  CROP  P17 P17_c01.jpg scan_box=535,2049,992,2131 size=700x126
2026-12-03 15:33:28 UTC  CROP  P18 P18_c01.jpg scan_box=543,2204,921,2277 size=700x135
2026-12-03 15:33:29 UTC  CROP  P18 P18_c02.jpg scan_box=922,2195,1584,2299 size=700x110
2026-12-03 15:33:29 UTC  CROP  P18 P18_c03.jpg scan_box=581,2297,1220,2348 size=700x56
2026-12-03 15:33:29 UTC  CROP  P19 P19_c01.jpg scan_box=25,2220,462,2344 size=700x199 on=G05
2026-12-03 15:33:29 UTC  CROP  X01 X01_c01.jpg scan_box=1409,423,1499,498 size=700x583 on=G01
2026-12-03 15:33:30 UTC  CROP  X02 X02_c01.jpg scan_box=575,574,718,661 size=700x426 on=G02
2026-12-03 15:34:42 UTC  READINGS  places=12 letters=20 seen_sha256=24b5365d22bd940331740ae7ecf16147b9a49a7b19d70ec3aac35055407fd48b
2026-12-03 15:37:13 UTC  CROP  X03 X03_c01.jpg scan_box=616,1133,908,1236 size=700x247 on=G03
2026-12-03 15:38:40 UTC  APPLY  places=12 changed=12 page_sha256=79e41fb5176341467b2913e8b8d97ff89bacf291a8924c099e30fd3adc313581 answers_sha256=6136ef02dd74f28b3944d95a7cce27d6b9525d818d3ea7f95d4b992706b046ba unknown_commands=0
2026-12-03 15:38:40 UTC  DONE  all conditions hold
2026-12-03 15:39:13 UTC  DONE  all conditions hold
```
