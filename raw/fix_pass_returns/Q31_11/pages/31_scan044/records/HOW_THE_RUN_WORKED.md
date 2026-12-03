# How the run worked: Q31_11_31_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_11_31_044

Page: cote 31, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 08:39:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:32:53 UTC  PLACES  places=24 pictures=6 his=0 placed_by_map=31
2026-12-03 08:34:44 UTC  CROP  P01 P01_c01.jpg scan_box=105,30,179,108 size=664x700
2026-12-03 08:34:44 UTC  CROP  P03 P03_c01.jpg scan_box=1297,49,1487,115 size=700x243
2026-12-03 08:34:44 UTC  CROP  P07 P07_c01.jpg scan_box=1307,179,1442,255 size=700x394
2026-12-03 08:34:44 UTC  CROP  P08 P08_c01.jpg scan_box=1498,182,1596,256 size=700x529
2026-12-03 08:34:44 UTC  CROP  P09 P09_c01.jpg scan_box=345,251,596,326 size=700x209
2026-12-03 08:34:44 UTC  CROP  P10 P10_c01.jpg scan_box=1041,256,1378,340 size=700x174
2026-12-03 08:34:44 UTC  CROP  P14 P14_c01.jpg scan_box=395,479,512,547 size=700x407
2026-12-03 08:34:45 UTC  CROP  P15 P15_c01.jpg scan_box=583,479,953,558 size=700x149
2026-12-03 08:34:45 UTC  CROP  P17 P17_c01.jpg scan_box=233,643,347,719 size=700x467
2026-12-03 08:34:45 UTC  CROP  P20 P20_c01.jpg scan_box=280,738,491,835 size=700x322
2026-12-03 08:34:45 UTC  CROP  P21 P21_c01.jpg scan_box=736,737,930,820 size=700x299
2026-12-03 08:34:45 UTC  CROP  P26 P26_c01.jpg scan_box=756,1129,989,1223 size=700x282
2026-12-03 08:34:45 UTC  CROP  P26 P26_c02.jpg scan_box=305,1133,535,1196 size=700x192
2026-12-03 08:34:45 UTC  CROP  P27 P27_c01.jpg scan_box=932,1217,1082,1297 size=700x373
2026-12-03 08:34:46 UTC  CROP  P28 P28_c01.jpg scan_box=1503,1231,1667,1306 size=700x320
2026-12-03 08:34:46 UTC  CROP  P29 P29_c01.jpg scan_box=199,1131,311,1293 size=484x700 on=G04
2026-12-03 08:34:46 UTC  CROP  P30 P30_c01.jpg scan_box=355,1484,811,1592 size=700x166
2026-12-03 08:34:46 UTC  CROP  P30 P30_c02.jpg scan_box=981,1481,1287,1613 size=700x302
2026-12-03 08:34:46 UTC  CROP  P30 P30_c03.jpg scan_box=843,1663,1186,1787 size=700x253
2026-12-03 08:34:46 UTC  CROP  P31 P31_c01.jpg scan_box=1506,1672,1656,1768 size=700x448
2026-12-03 08:34:47 UTC  CROP  P32 P32_c01.jpg scan_box=685,1779,910,1914 size=700x420
2026-12-03 08:34:47 UTC  CROP  P32 P32_c02.jpg scan_box=1218,1997,1470,2103 size=700x294
2026-12-03 08:34:47 UTC  CROP  P32 P32_c03.jpg scan_box=386,1918,481,2011 size=700x685
2026-12-03 08:34:47 UTC  CROP  P33 P33_c01.jpg scan_box=516,1587,808,1762 size=700x420 on=G05
2026-12-03 08:34:47 UTC  CROP  P35 P35_c01.jpg scan_box=33,1496,292,1715 size=700x592
2026-12-03 08:34:47 UTC  CROP  P36 P36_c01.jpg scan_box=1132,1871,1368,1991 size=700x356 on=G05
2026-12-03 08:34:47 UTC  CROP  P37 P37_c01.jpg scan_box=1358,1819,1636,1976 size=700x395 on=G05
2026-12-03 08:36:10 UTC  READINGS  places=24 letters=48 seen_sha256=dfcaa473710a5e1018d50ec9e6d3adfdcd706602b428effeb7db7669da5f2926
2026-12-03 08:39:24 UTC  APPLY  places=24 changed=13 page_sha256=cc301232a14951b081e048f9aef2d2de1793194b83e18695d3891d79368da0d9 answers_sha256=0fc85c49f7c764af6db3d946e8529712aa0134bdf8c84b79c16247af25e7171e unknown_commands=0
2026-12-03 08:39:24 UTC  DONE  all conditions hold
```
