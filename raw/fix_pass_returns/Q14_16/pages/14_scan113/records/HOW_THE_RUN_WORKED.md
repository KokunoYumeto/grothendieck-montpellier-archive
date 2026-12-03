# How the run worked: Q14_16_14_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_16_14_113

Page: cote 14, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 08:19:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:13:53 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=8
2026-12-03 08:15:12 UTC  CROP  P01 P01_c01.jpg scan_box=713,193,1017,290 size=700x223
2026-12-03 08:15:13 UTC  CROP  P02 P02_c01.jpg scan_box=492,428,675,514 size=700x329
2026-12-03 08:15:13 UTC  CROP  P02 P02_c02.jpg scan_box=838,349,1036,524 size=700x619
2026-12-03 08:15:13 UTC  CROP  P05 P05_c01.jpg scan_box=796,810,1102,908 size=700x224
2026-12-03 08:15:13 UTC  CROP  P05 P05_c02.jpg scan_box=849,1017,971,1118 size=700x580
2026-12-03 08:15:13 UTC  CROP  P06 P06_c01.jpg scan_box=540,1335,1065,1469 size=700x179
2026-12-03 08:15:13 UTC  CROP  P06 P06_c02.jpg scan_box=554,1451,982,1542 size=700x149
2026-12-03 08:15:14 UTC  CROP  P06 P06_c03.jpg scan_box=776,1594,1009,1725 size=700x394
2026-12-03 08:15:14 UTC  CROP  P06 P06_c04.jpg scan_box=1108,1345,1551,1580 size=700x371
2026-12-03 08:15:14 UTC  CROP  P07 P07_c01.jpg scan_box=450,1855,637,1949 size=700x352
2026-12-03 08:15:14 UTC  CROP  P08 P08_c01.jpg scan_box=460,1972,636,2049 size=700x306
2026-12-03 08:15:14 UTC  CROP  P08 P08_c02.jpg scan_box=970,1925,1242,2012 size=700x224
2026-12-03 08:15:15 UTC  CROP  P09 P09_c01.jpg scan_box=1310,1852,1666,1982 size=700x256 on=G04
2026-12-03 08:15:15 UTC  CROP  P10 P10_c01.jpg scan_box=1310,1972,1672,2127 size=700x300 on=G04
2026-12-03 08:16:55 UTC  READINGS  places=10 letters=18 seen_sha256=510f53afba1b39fab4df9fb0be5470f963a0dd5daab7bd9be6f7966792eebad9
2026-12-03 08:17:32 UTC  CROP  P02 P02_c03.jpg scan_box=1040,371,1168,437 size=700x361
2026-12-03 08:19:26 UTC  APPLY  places=10 changed=5 page_sha256=7d3815c3b591c08ba0b631ef4257d8cfdbe247384f22eb74d5c03a145472bc34 answers_sha256=5ca550cb36fd629a9c043b0028557c4434f3ae43febf5b4568f77116922603af unknown_commands=0
2026-12-03 08:19:26 UTC  DONE  all conditions hold
```
