# How the run worked: Q156x8_04_156-8_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_04_156-8_022

Page: cote 156-8, scan 22. Written by tools/done.py from out/progress.log, 2026-12-03 11:57:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 5 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 15 |
| kept, without a close-up | 4 |

Changed without a close-up: P36 (none (G05 x1.00)).

## The log

```
2026-12-03 10:35:55 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=38
2026-12-03 10:37:22 UTC  CROP  P03 P03_c01.jpg scan_box=1079,195,1341,273 size=700x208
2026-12-03 10:37:22 UTC  CROP  P04 P04_c01.jpg scan_box=1365,190,1432,260 size=670x700
2026-12-03 10:37:22 UTC  CROP  P05 P05_c01.jpg scan_box=997,311,1153,375 size=700x287
2026-12-03 10:37:22 UTC  CROP  P07 P07_c01.jpg scan_box=494,389,685,454 size=700x238
2026-12-03 10:37:22 UTC  CROP  P08 P08_c01.jpg scan_box=516,508,675,571 size=700x277
2026-12-03 10:37:22 UTC  CROP  P09 P09_c01.jpg scan_box=517,576,802,652 size=700x187
2026-12-03 10:37:22 UTC  CROP  P09 P09_c02.jpg scan_box=1398,512,1620,595 size=700x262
2026-12-03 10:37:23 UTC  CROP  P10 P10_c01.jpg scan_box=440,665,826,749 size=700x152
2026-12-03 10:37:23 UTC  CROP  P10 P10_c02.jpg scan_box=1021,628,1543,712 size=700x113
2026-12-03 10:37:23 UTC  CROP  P11 P11_c01.jpg scan_box=483,748,1044,863 size=700x143
2026-12-03 10:37:23 UTC  CROP  P12 P12_c01.jpg scan_box=654,901,963,1004 size=700x233
2026-12-03 10:37:23 UTC  CROP  P13 P13_c01.jpg scan_box=278,1166,473,1284 size=700x424
2026-12-03 10:37:23 UTC  CROP  P14 P14_c01.jpg scan_box=849,1172,1013,1242 size=700x299
2026-12-03 10:37:24 UTC  CROP  P15 P15_c01.jpg scan_box=1342,1134,1496,1212 size=700x355
2026-12-03 10:37:24 UTC  CROP  P16 P16_c01.jpg scan_box=1496,1130,1639,1210 size=700x392
2026-12-03 10:37:24 UTC  CROP  P19 P19_c01.jpg scan_box=575,1375,662,1462 size=700x700
2026-12-03 10:37:24 UTC  CROP  P24 P24_c01.jpg scan_box=956,1606,1019,1685 size=558x700
2026-12-03 10:37:24 UTC  CROP  P25 P25_c01.jpg scan_box=1181,1581,1626,1674 size=700x146
2026-12-03 10:37:24 UTC  CROP  P28 P28_c01.jpg scan_box=647,1838,1108,1908 size=700x106
2026-12-03 10:37:24 UTC  CROP  P29 P29_c01.jpg scan_box=887,1895,1060,1973 size=700x316
2026-12-03 10:37:25 UTC  CROP  P30 P30_c01.jpg scan_box=926,2066,1150,2155 size=700x278
2026-12-03 10:37:25 UTC  CROP  P31 P31_c01.jpg scan_box=530,2180,815,2254 size=700x182
2026-12-03 10:37:25 UTC  CROP  P31 P31_c02.jpg scan_box=806,2172,951,2236 size=700x309
2026-12-03 10:37:25 UTC  CROP  P32 P32_c01.jpg scan_box=1101,2164,1271,2225 size=700x251
2026-12-03 10:37:25 UTC  CROP  P33 P33_c01.jpg scan_box=1428,2149,1610,2226 size=700x296
2026-12-03 10:37:25 UTC  CROP  P35 P35_c01.jpg scan_box=988,2236,1107,2289 size=700x312
2026-12-03 10:37:25 UTC  CROP  P37 P37_c01.jpg scan_box=562,2289,710,2348 size=700x279
2026-12-03 10:37:26 UTC  CROP  P38 P38_c01.jpg scan_box=739,2280,962,2343 size=700x198
2026-12-03 10:37:26 UTC  CROP  P38 P38_c02.jpg scan_box=955,2266,1265,2334 size=700x154
2026-12-03 11:41:54 UTC  CROP  P11 P11_c02.jpg scan_box=994,710,1656,840 size=700x137
2026-12-03 11:41:55 UTC  CROP  P12 P12_c02.jpg scan_box=789,1007,1313,1106 size=700x132
2026-12-03 11:41:55 UTC  CROP  P35 P35_c02.jpg scan_box=984,2223,1108,2334 size=700x627
2026-12-03 11:41:55 UTC  CROP  P09 P09_c03.jpg scan_box=651,573,919,652 size=700x206
2026-12-03 11:42:29 UTC  READINGS  places=30 letters=57 seen_sha256=ba882dad97d24b65bf2b9f4f1d2fbabbf85fce2ca0453467910d1259a0f90299
2026-12-03 11:43:40 UTC  CROP  P10 P10_c03.jpg scan_box=285,743,559,829 size=700x220
2026-12-03 11:43:40 UTC  CROP  X01 X01_c01.jpg scan_box=1139,371,1314,434 size=700x252 on=G01
2026-12-03 11:45:04 UTC  APPLY  places=30 changed=12 page_sha256=a3570f64f8a70a19193b776da3ef165fe69969d7ed7a562eba4c1738eb12736b answers_sha256=c1aa2828c31e9b40eea49d7de9ebfd2d8824f0468a4ca8dec449e389710e8a51 unknown_commands=0
2026-12-03 11:45:04 UTC  DONE  all conditions hold
2026-12-03 11:57:25 UTC  DONE  all conditions hold
```
