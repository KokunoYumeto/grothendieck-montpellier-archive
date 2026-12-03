# How the run worked: Q157x5_23_157-5_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_23_157-5_119

Page: cote 157-5, scan 119. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:12:56 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=15
2026-12-03 16:13:55 UTC  CROP  P04 P04_c01.jpg scan_box=1246,350,1364,423 size=700x433
2026-12-03 16:13:55 UTC  CROP  P06 P06_c01.jpg scan_box=578,571,874,700 size=700x305
2026-12-03 16:13:55 UTC  CROP  P08 P08_c01.jpg scan_box=750,1193,904,1319 size=700x573 on=G03
2026-12-03 16:13:55 UTC  CROP  P08 P08_c02.jpg scan_box=929,1159,1152,1370 size=700x662 on=G03
2026-12-03 16:13:56 UTC  CROP  P08 P08_c03.jpg scan_box=941,1364,1115,1481 size=700x471 on=G03
2026-12-03 16:13:56 UTC  CROP  P09 P09_c01.jpg scan_box=1318,1521,1631,1629 size=700x242
2026-12-03 16:13:56 UTC  CROP  P10 P10_c01.jpg scan_box=460,1741,707,1851 size=700x312 on=G04
2026-12-03 16:13:56 UTC  CROP  P14 P14_c01.jpg scan_box=736,2233,932,2347 size=700x407
2026-12-03 16:15:25 UTC  READINGS  places=6 letters=6 seen_sha256=3d14ff23c413988edfb4c6c2b6acb05db5273c113253fea4782dbcebfeb45353
2026-12-03 16:17:03 UTC  CROP  X01 X01_c01.jpg scan_box=678,478,776,531 size=700x379 on=G01
2026-12-03 16:18:25 UTC  APPLY  places=6 changed=5 page_sha256=d8d8e44c9121da17cc6e8c32daea9e5ba657b2f2b9c4dbbb2d10323965e1a21a answers_sha256=06e2a6cd6bdad7b42760a07e1d975f7fc7ecff2f29334a27669780c2118e6db0 unknown_commands=0
2026-12-03 16:18:25 UTC  DONE  all conditions hold
2026-12-03 16:20:17 UTC  DONE  all conditions hold
2026-12-03 16:21:22 UTC  DONE  all conditions hold
2026-12-03 16:25:38 UTC  DONE  all conditions hold
```
