# How the run worked: Q57_20_57_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_20_57_102

Page: cote 57, scan 102. Written by tools/done.py from out/progress.log, 2026-12-03 14:42:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 13 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 5 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 25 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:12 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=34
2026-12-03 14:25:52 UTC  CROP  P01 P01_c01.jpg scan_box=1311,102,1613,171 size=700x160
2026-12-03 14:25:52 UTC  CROP  P02 P02_c01.jpg scan_box=262,179,495,248 size=700x207
2026-12-03 14:25:52 UTC  CROP  P03 P03_c01.jpg scan_box=273,261,541,327 size=700x172
2026-12-03 14:25:52 UTC  CROP  P04 P04_c01.jpg scan_box=899,243,1279,351 size=700x199
2026-12-03 14:25:52 UTC  CROP  P05 P05_c01.jpg scan_box=1044,350,1456,442 size=700x156
2026-12-03 14:25:52 UTC  CROP  P06 P06_c01.jpg scan_box=393,592,470,650 size=700x527
2026-12-03 14:25:53 UTC  CROP  P09 P09_c01.jpg scan_box=570,685,936,756 size=700x136
2026-12-03 14:25:53 UTC  CROP  P09 P09_c02.jpg scan_box=607,758,960,894 size=700x270
2026-12-03 14:25:53 UTC  CROP  P10 P10_c01.jpg scan_box=282,954,369,1007 size=700x426
2026-12-03 14:25:53 UTC  CROP  P11 P11_c01.jpg scan_box=605,919,790,980 size=700x231
2026-12-03 14:25:53 UTC  CROP  P12 P12_c01.jpg scan_box=1357,913,1407,957 size=700x616
2026-12-03 14:25:53 UTC  CROP  P14 P14_c01.jpg scan_box=299,1261,380,1316 size=700x475
2026-12-03 14:25:53 UTC  CROP  P15 P15_c01.jpg scan_box=432,1254,651,1313 size=700x189
2026-12-03 14:25:54 UTC  CROP  P16 P16_c01.jpg scan_box=687,1347,747,1414 size=627x700
2026-12-03 14:25:54 UTC  CROP  P18 P18_c01.jpg scan_box=297,1448,357,1509 size=689x700
2026-12-03 14:25:54 UTC  CROP  P19 P19_c01.jpg scan_box=857,1431,951,1482 size=700x380
2026-12-03 14:25:54 UTC  CROP  P20 P20_c01.jpg scan_box=1141,1396,1252,1468 size=700x454
2026-12-03 14:25:54 UTC  CROP  P21 P21_c01.jpg scan_box=1164,1489,1500,1551 size=700x129
2026-12-03 14:25:54 UTC  CROP  P22 P22_c01.jpg scan_box=570,1599,669,1667 size=700x481
2026-12-03 14:25:54 UTC  CROP  P23 P23_c01.jpg scan_box=787,1606,856,1650 size=700x446
2026-12-03 14:25:55 UTC  CROP  P25 P25_c01.jpg scan_box=1278,1586,1398,1637 size=700x298
2026-12-03 14:25:55 UTC  CROP  P26 P26_c01.jpg scan_box=332,1685,865,1781 size=700x126
2026-12-03 14:25:55 UTC  CROP  P27 P27_c01.jpg scan_box=1287,1656,1584,1730 size=700x174
2026-12-03 14:25:55 UTC  CROP  P33 P33_c01.jpg scan_box=902,1908,1165,2014 size=700x282
2026-12-03 14:25:55 UTC  CROP  P34 P34_c01.jpg scan_box=464,2003,922,2084 size=700x124
2026-12-03 14:25:55 UTC  CROP  P34 P34_c02.jpg scan_box=920,2004,1317,2070 size=700x116
2026-12-03 14:25:56 UTC  CROP  P35 P35_c01.jpg scan_box=25,255,254,577 size=498x700 on=G01
2026-12-03 14:25:56 UTC  CROP  P36 P36_c01.jpg scan_box=19,900,466,1276 size=700x589 on=M01
2026-12-03 14:25:56 UTC  CROP  P37 P37_c01.jpg scan_box=282,2057,756,2137 size=700x118 on=G05
2026-12-03 14:25:56 UTC  CROP  P37 P37_c02.jpg scan_box=991,2060,1653,2132 size=700x76 on=G05
2026-12-03 14:26:22 UTC  CROP  P13 P13_c01.jpg scan_box=573,1012,989,1089 size=700x130
2026-12-03 14:26:22 UTC  CROP  P13 P13_c02.jpg scan_box=618,1086,1032,1233 size=700x249
2026-12-03 14:26:23 UTC  CROP  P36 P36_c02.jpg scan_box=180,681,487,917 size=700x538 on=G02
2026-12-03 14:26:23 UTC  CROP  P37 P37_c03.jpg scan_box=688,2052,1108,2134 size=700x137 on=G05
2026-12-03 14:26:23 UTC  CROP  X01 X01_c01.jpg scan_box=1132,1317,1436,1392 size=700x173 on=G03
2026-12-03 14:27:29 UTC  READINGS  places=28 letters=54 seen_sha256=8245b15c6d740a941a7819c767a36ec617e49a036984d0dc3e753e904a90a10c
2026-12-03 14:30:21 UTC  APPLY  places=28 changed=22 page_sha256=9f588d523b8b4fdfe4d751d56ff43dc62aeda5831b46fcdcc67aec9f789c52a8 answers_sha256=6c349873f9bba502b692bccb7ca8284156c3ffaf36b1ac79a5be95d4860443f9 unknown_commands=0
2026-12-03 14:30:21 UTC  DONE  all conditions hold
2026-12-03 14:42:54 UTC  DONE  all conditions hold
```
