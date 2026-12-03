# How the run worked: Q156x9_09_156-9_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_09_156-9_043

Page: cote 156-9, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:06 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-03 15:20:34 UTC  CROP  P01 P01_c01.jpg scan_box=497,139,736,260 size=700x354
2026-12-03 15:20:34 UTC  CROP  P02 P02_c01.jpg scan_box=558,268,660,350 size=700x563
2026-12-03 15:20:34 UTC  CROP  P03 P03_c01.jpg scan_box=1118,340,1200,465 size=459x700
2026-12-03 15:20:35 UTC  CROP  P04 P04_c01.jpg scan_box=682,702,976,808 size=700x252
2026-12-03 15:20:35 UTC  CROP  P06 P06_c01.jpg scan_box=1014,735,1497,904 size=700x245
2026-12-03 15:20:35 UTC  CROP  P07 P07_c01.jpg scan_box=1240,982,1365,1069 size=700x487
2026-12-03 15:20:36 UTC  CROP  P08 P08_c01.jpg scan_box=938,1102,1369,1224 size=700x198
2026-12-03 15:20:36 UTC  CROP  P09 P09_c01.jpg scan_box=592,1330,847,1521 size=700x524
2026-12-03 15:20:36 UTC  CROP  P09 P09_c02.jpg scan_box=893,1354,1128,1468 size=700x340
2026-12-03 15:20:37 UTC  CROP  P10 P10_c01.jpg scan_box=667,1506,963,1612 size=700x251
2026-12-03 15:20:37 UTC  CROP  P13 P13_c01.jpg scan_box=1250,1914,1355,1987 size=700x487
2026-12-03 15:20:37 UTC  CROP  P14 P14_c01.jpg scan_box=299,2023,710,2130 size=700x182
2026-12-03 15:20:38 UTC  CROP  P14 P14_c02.jpg scan_box=1275,1989,1640,2086 size=700x186
2026-12-03 15:21:40 UTC  READINGS  places=12 letters=21 seen_sha256=61f27504333b0de642a06687703fb667078f8e16892ffd362add36fe33b82397
2026-12-03 15:22:31 UTC  CROP  X01 X01_c01.jpg scan_box=1098,1989,1634,2086 size=700x127 on=G05
2026-12-03 15:23:14 UTC  APPLY  places=12 changed=8 page_sha256=dd662f0bd93df50a03fe2874f0b98fe25f34b2003198ed71df9bbff5c5ffb4c2 answers_sha256=b9a63e1b5d68e0dec52ed49e802679ecaadcf8b9428ced09c1ae746fefc3dbae unknown_commands=0
2026-12-03 15:23:14 UTC  DONE  all conditions hold
```
