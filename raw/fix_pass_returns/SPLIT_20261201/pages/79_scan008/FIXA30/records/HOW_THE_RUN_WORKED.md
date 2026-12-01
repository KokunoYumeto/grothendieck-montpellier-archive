# How the run worked: FIXA30_79_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_008

Page: cote 79, scan 8. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 15:14:39 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=19
2026-12-01 15:14:57 UTC  CROP  P01 P01_c01.jpg scan_box=776,73,1010,186 size=700x338
2026-12-01 15:14:57 UTC  CROP  P02 P02_c01.jpg scan_box=1341,59,1458,177 size=694x700
2026-12-01 15:14:57 UTC  CROP  P03 P03_c01.jpg scan_box=868,185,986,291 size=700x629
2026-12-01 15:14:57 UTC  CROP  P04 P04_c01.jpg scan_box=1222,194,1452,296 size=700x310
2026-12-01 15:14:57 UTC  CROP  P05 P05_c01.jpg scan_box=543,450,640,523 size=700x527
2026-12-01 15:14:57 UTC  CROP  P05 P05_c02.jpg scan_box=650,448,783,523 size=700x395
2026-12-01 15:14:57 UTC  CROP  P06 P06_c01.jpg scan_box=888,396,1097,510 size=700x382
2026-12-01 15:14:57 UTC  CROP  P09 P09_c01.jpg scan_box=451,689,629,762 size=700x287
2026-12-01 15:14:57 UTC  CROP  P10 P10_c01.jpg scan_box=837,652,942,753 size=700x673
2026-12-01 15:14:57 UTC  CROP  P11 P11_c01.jpg scan_box=1354,665,1551,736 size=700x252
2026-12-01 15:14:57 UTC  CROP  P12 P12_c01.jpg scan_box=1266,727,1364,825 size=700x700
2026-12-01 15:14:57 UTC  CROP  P13 P13_c01.jpg scan_box=571,944,715,1062 size=700x574
2026-12-01 15:14:57 UTC  CROP  P13 P13_c02.jpg scan_box=752,947,1078,1068 size=700x260
2026-12-01 15:14:57 UTC  CROP  P13 P13_c03.jpg scan_box=583,1103,745,1207 size=700x449
2026-12-01 15:14:57 UTC  CROP  P13 P13_c04.jpg scan_box=775,1085,1128,1196 size=700x220
2026-12-01 15:14:57 UTC  CROP  P14 P14_c01.jpg scan_box=1169,1195,1319,1306 size=700x518
2026-12-01 15:14:57 UTC  CROP  P15 P15_c01.jpg scan_box=1161,1287,1399,1400 size=700x332
2026-12-01 15:14:57 UTC  CROP  P15 P15_c02.jpg scan_box=1408,1280,1648,1380 size=700x292
2026-12-01 15:14:58 UTC  CROP  P16 P16_c01.jpg scan_box=461,1598,575,1715 size=682x700
2026-12-01 15:14:58 UTC  CROP  P16 P16_c02.jpg scan_box=586,1598,774,1676 size=700x290
2026-12-01 15:14:58 UTC  CROP  P16 P16_c03.jpg scan_box=793,1540,1149,1683 size=700x281
2026-12-01 15:14:58 UTC  CROP  P17 P17_c01.jpg scan_box=734,1734,1192,1816 size=700x125
2026-12-01 15:14:58 UTC  CROP  P17 P17_c02.jpg scan_box=1055,1710,1191,1794 size=700x432
2026-12-01 15:14:58 UTC  CROP  P18 P18_c01.jpg scan_box=1045,1785,1265,1859 size=700x235
2026-12-01 15:14:58 UTC  CROP  P18 P18_c02.jpg scan_box=1264,1712,1413,1790 size=700x366
2026-12-01 15:14:58 UTC  CROP  P19 P19_c01.jpg scan_box=549,2118,839,2229 size=700x268
2026-12-01 15:14:58 UTC  CROP  P19 P19_c02.jpg scan_box=823,2056,1134,2202 size=700x329
2026-12-01 15:14:58 UTC  CROP  P20 P20_c01.jpg scan_box=653,2211,860,2294 size=700x281
2026-12-01 15:14:58 UTC  CROP  P21 P21_c01.jpg scan_box=897,2190,1064,2277 size=700x365
2026-12-01 15:15:46 UTC  READINGS  places=19 letters=24 seen_sha256=8f634362b670de01e14477be8bd86028df86cbb11984a7ba51a7ac3889b34d13
2026-12-01 15:16:10 UTC  CROP  P05 P05_c03.jpg scan_box=537,454,787,526 size=700x202
2026-12-01 15:16:11 UTC  CROP  P17 P17_c03.jpg scan_box=1016,1731,1117,1798 size=700x464
2026-12-01 15:16:11 UTC  CROP  P17 P17_c04.jpg scan_box=800,1735,884,1817 size=700x683
2026-12-01 15:16:11 UTC  CROP  P19 P19_c03.jpg scan_box=679,2098,805,2208 size=700x611
2026-12-01 15:16:11 UTC  CROP  P19 P19_c04.jpg scan_box=549,2122,629,2231 size=514x700
2026-12-01 15:17:09 UTC  APPLY  places=19 changed=3 page_sha256=78a6e66e1eb346e98c6ad7da17d476dd993d30ef3778f2f038a348d5b8cbfe51 answers_sha256=744540b276c5623b88425c99094e7d7d9ab03a47fcd63bdbab1105853c9e808c unknown_commands=0
2026-12-01 15:17:11 UTC  DONE  all conditions hold
2026-12-01 15:39:46 UTC  DONE  all conditions hold
```
