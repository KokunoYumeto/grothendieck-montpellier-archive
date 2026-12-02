# How the run worked: Q101_02_101_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_02_101_015

Page: cote 101, scan 15. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:15 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=39
2026-12-02 12:02:42 UTC  CROP  P02 P02_c01.jpg scan_box=609,90,791,198 size=700x415
2026-12-02 12:02:42 UTC  CROP  P05 P05_c01.jpg scan_box=1467,110,1559,178 size=700x517
2026-12-02 12:02:42 UTC  CROP  P06 P06_c01.jpg scan_box=1579,52,1747,184 size=700x550
2026-12-02 12:02:43 UTC  CROP  P07 P07_c01.jpg scan_box=339,181,434,239 size=700x427
2026-12-02 12:02:43 UTC  CROP  P08 P08_c01.jpg scan_box=1118,179,1333,258 size=700x257
2026-12-02 12:02:43 UTC  CROP  P09 P09_c01.jpg scan_box=508,238,709,332 size=700x327
2026-12-02 12:02:43 UTC  CROP  P09 P09_c02.jpg scan_box=1097,262,1491,385 size=700x219
2026-12-02 12:02:43 UTC  CROP  P11 P11_c01.jpg scan_box=1313,456,1427,530 size=700x454
2026-12-02 12:02:44 UTC  CROP  P12 P12_c01.jpg scan_box=1426,456,1596,532 size=700x313
2026-12-02 12:02:44 UTC  CROP  P13 P13_c01.jpg scan_box=1595,452,1749,555 size=700x468
2026-12-02 12:02:44 UTC  CROP  P14 P14_c01.jpg scan_box=365,529,885,622 size=700x125
2026-12-02 12:02:44 UTC  CROP  P16 P16_c01.jpg scan_box=1260,551,1335,605 size=700x504
2026-12-02 12:02:45 UTC  CROP  P17 P17_c01.jpg scan_box=1401,551,1557,630 size=700x354
2026-12-02 12:02:45 UTC  CROP  P19 P19_c01.jpg scan_box=537,705,749,779 size=700x244
2026-12-02 12:02:45 UTC  CROP  P21 P21_c01.jpg scan_box=1330,694,1530,794 size=700x350
2026-12-02 12:02:45 UTC  CROP  P22 P22_c01.jpg scan_box=1539,710,1687,790 size=700x378
2026-12-02 12:02:45 UTC  CROP  P24 P24_c01.jpg scan_box=1176,868,1466,950 size=700x198
2026-12-02 12:02:46 UTC  CROP  P27 P27_c01.jpg scan_box=437,1059,725,1177 size=700x287
2026-12-02 12:02:46 UTC  CROP  P27 P27_c02.jpg scan_box=641,1157,838,1321 size=700x583
2026-12-02 12:02:46 UTC  CROP  P27 P27_c03.jpg scan_box=845,1063,1281,1241 size=700x286
2026-12-02 12:02:46 UTC  CROP  P28 P28_c01.jpg scan_box=677,1300,811,1352 size=700x272 on=G04
2026-12-02 12:02:46 UTC  CROP  P29 P29_c01.jpg scan_box=546,1381,882,1544 size=700x340 on=G04
2026-12-02 12:02:46 UTC  CROP  P29 P29_c02.jpg scan_box=895,1373,1270,1590 size=700x405 on=G04
2026-12-02 12:02:47 UTC  CROP  P29 P29_c03.jpg scan_box=954,1622,1185,1714 size=700x279 on=G05
2026-12-02 12:02:47 UTC  CROP  P30 P30_c01.jpg scan_box=645,1703,937,1811 size=700x259 on=G05
2026-12-02 12:02:47 UTC  CROP  P31 P31_c01.jpg scan_box=573,1811,1058,1908 size=700x140
2026-12-02 12:02:47 UTC  CROP  P32 P32_c01.jpg scan_box=371,1904,551,1981 size=700x299
2026-12-02 12:02:47 UTC  CROP  P35 P35_c01.jpg scan_box=382,1986,769,2080 size=700x170
2026-12-02 12:02:47 UTC  CROP  P36 P36_c01.jpg scan_box=838,1978,1338,2054 size=700x106
2026-12-02 12:02:48 UTC  CROP  P39 P39_c01.jpg scan_box=734,2138,1247,2203 size=700x89
2026-12-02 12:02:48 UTC  CROP  P40 P40_c01.jpg scan_box=1379,23,1527,77 size=700x255 on=G01
2026-12-02 12:02:48 UTC  CROP  P41 P41_c01.jpg scan_box=67,1261,368,1417 size=700x363 on=G03
2026-12-02 12:05:51 UTC  READINGS  places=28 letters=54 seen_sha256=8ec04981a8c88cc4f695e0275615651caac67d49acf61f86ec92ff654e8bf5ff
2026-12-02 12:08:33 UTC  CROP  P29 P29_c04.jpg scan_box=1184,1455,1419,1523 size=700x203 on=G04
2026-12-02 12:08:33 UTC  CROP  P41 P41_c02.jpg scan_box=86,1261,368,1321 size=700x149 on=G03
2026-12-02 12:09:24 UTC  CROP  P33 P33_c01.jpg scan_box=763,1910,857,1985 size=700x559 on=G05
2026-12-02 12:09:24 UTC  CROP  X01 X01_c01.jpg scan_box=1518,1981,1612,2053 size=700x536 on=G05
2026-12-02 12:09:25 UTC  CROP  X02 X02_c01.jpg scan_box=995,535,1134,620 size=700x428 on=G02
2026-12-02 12:16:37 UTC  APPLY  places=28 changed=17 page_sha256=82a67f5af27d33a8daf6ea1db8076c89bfdde0309c4281d1913b2069f4fe6a71 answers_sha256=b58f99b7a32dad1b2f4bed522579d3b032297341b0be98b9fddf300e86caa5e3 unknown_commands=0
2026-12-02 12:16:37 UTC  DONE  all conditions hold
2026-12-02 12:19:20 UTC  DONE  all conditions hold
```
