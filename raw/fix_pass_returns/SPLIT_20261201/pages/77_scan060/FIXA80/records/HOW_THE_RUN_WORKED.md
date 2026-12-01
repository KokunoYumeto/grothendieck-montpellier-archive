# How the run worked: FIXA80_77_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA80_77_060

Page: cote 77, scan 60. Written by tools/done.py from out/progress.log, 2026-12-01 15:35:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:16:05 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=28
2026-12-01 15:16:31 UTC  CROP  P01 P01_c01.jpg scan_box=847,49,941,129 size=700x596
2026-12-01 15:16:31 UTC  CROP  P01 P01_c02.jpg scan_box=1037,48,1281,141 size=700x267
2026-12-01 15:16:31 UTC  CROP  P01 P01_c03.jpg scan_box=1143,133,1354,239 size=700x352
2026-12-01 15:16:31 UTC  CROP  P01 P01_c04.jpg scan_box=240,221,560,307 size=700x188
2026-12-01 15:16:31 UTC  CROP  P01 P01_c05.jpg scan_box=574,226,997,302 size=700x126
2026-12-01 15:16:31 UTC  CROP  P01 P01_c06.jpg scan_box=1201,205,1595,287 size=700x146
2026-12-01 15:16:31 UTC  CROP  P01 P01_c07.jpg scan_box=239,313,756,423 size=700x149
2026-12-01 15:16:31 UTC  CROP  P01 P01_c08.jpg scan_box=877,311,1107,385 size=700x225
2026-12-01 15:16:31 UTC  CROP  P03 P03_c01.jpg scan_box=1146,380,1501,482 size=700x201
2026-12-01 15:16:31 UTC  CROP  P07 P07_c01.jpg scan_box=873,504,955,582 size=700x666
2026-12-01 15:16:31 UTC  CROP  P08 P08_c01.jpg scan_box=502,567,1000,691 size=700x174
2026-12-01 15:16:31 UTC  CROP  P09 P09_c01.jpg scan_box=1213,672,1396,760 size=700x337
2026-12-01 15:16:31 UTC  CROP  P09 P09_c02.jpg scan_box=553,694,874,778 size=700x183
2026-12-01 15:16:31 UTC  CROP  P10 P10_c01.jpg scan_box=600,801,681,892 size=623x700
2026-12-01 15:16:32 UTC  CROP  P11 P11_c01.jpg scan_box=862,774,1010,864 size=700x426
2026-12-01 15:16:32 UTC  CROP  P12 P12_c01.jpg scan_box=1392,760,1562,880 size=700x494
2026-12-01 15:16:32 UTC  CROP  P13 P13_c01.jpg scan_box=269,873,503,980 size=700x320
2026-12-01 15:16:32 UTC  CROP  P18 P18_c01.jpg scan_box=287,1105,552,1204 size=700x262
2026-12-01 15:16:32 UTC  CROP  P19 P19_c01.jpg scan_box=601,1081,899,1176 size=700x223
2026-12-01 15:16:32 UTC  CROP  P20 P20_c01.jpg scan_box=554,1176,693,1287 size=700x559
2026-12-01 15:16:32 UTC  CROP  P25 P25_c01.jpg scan_box=1249,1314,1645,1413 size=700x175
2026-12-01 15:16:32 UTC  CROP  P26 P26_c01.jpg scan_box=654,1509,757,1590 size=700x550
2026-12-01 15:16:32 UTC  CROP  P27 P27_c01.jpg scan_box=595,1583,825,1661 size=700x237
2026-12-01 15:16:32 UTC  CROP  P27 P27_c02.jpg scan_box=604,1661,942,1738 size=700x159
2026-12-01 15:16:33 UTC  CROP  P28 P28_c01.jpg scan_box=394,1691,607,1776 size=700x279
2026-12-01 15:16:33 UTC  CROP  P28 P28_c02.jpg scan_box=522,1752,976,1832 size=700x123
2026-12-01 15:16:33 UTC  CROP  P29 P29_c01.jpg scan_box=317,1837,556,1941 size=700x305
2026-12-01 15:16:33 UTC  CROP  P32 P32_c01.jpg scan_box=778,1933,869,2018 size=700x654
2026-12-01 15:16:34 UTC  CROP  P34 P34_c01.jpg scan_box=689,2043,1021,2123 size=700x169
2026-12-01 15:16:34 UTC  CROP  P36 P36_c01.jpg scan_box=482,2136,650,2211 size=700x312
2026-12-01 15:16:34 UTC  CROP  P36 P36_c02.jpg scan_box=701,2117,952,2201 size=700x234
2026-12-01 15:16:34 UTC  CROP  P37 P37_c01.jpg scan_box=757,2186,1061,2254 size=700x157
2026-12-01 15:16:34 UTC  CROP  P39 P39_c01.jpg scan_box=625,2258,927,2323 size=700x151
2026-12-01 15:16:34 UTC  CROP  P40 P40_c01.jpg scan_box=721,2302,960,2346 size=700x129
2026-12-01 15:16:35 UTC  CROP  P40 P40_c02.jpg scan_box=981,2269,1209,2346 size=700x236
2026-12-01 15:16:51 UTC  CROP  P25 P25_c02.jpg scan_box=1434,1323,1636,1394 size=700x246
2026-12-01 15:16:51 UTC  CROP  P27 P27_c03.jpg scan_box=671,1661,779,1735 size=700x480
2026-12-01 15:16:51 UTC  CROP  P36 P36_c03.jpg scan_box=879,2114,963,2170 size=700x467
2026-12-01 15:16:51 UTC  CROP  P38 P38_c01.jpg scan_box=338,2289,448,2343 size=700x344
2026-12-01 15:16:51 UTC  CROP  P40 P40_c03.jpg scan_box=1062,2274,1196,2359 size=700x444
2026-12-01 15:16:51 UTC  CROP  P01 P01_c09.jpg scan_box=623,129,1088,214 size=700x128
2026-12-01 15:16:51 UTC  CROP  P01 P01_c10.jpg scan_box=1005,199,1237,277 size=700x235
2026-12-01 15:16:52 UTC  CROP  P01 P01_c11.jpg scan_box=1080,312,1569,395 size=700x119
2026-12-01 15:17:47 UTC  READINGS  places=28 letters=49 seen_sha256=d6f37b719c487a8a54074cdd8636ae9c86adf41bd5b5c18dbd33d1340961818a
2026-12-01 15:18:09 UTC  CROP  P22 P22_c01.jpg scan_box=617,1261,861,1383 size=700x350
2026-12-01 15:18:09 UTC  CROP  P08 P08_c02.jpg scan_box=502,563,693,627 size=700x235
2026-12-01 15:18:09 UTC  CROP  P01 P01_c12.jpg scan_box=1320,190,1464,244 size=700x262
2026-12-01 15:18:09 UTC  CROP  P12 P12_c02.jpg scan_box=1396,770,1530,845 size=700x392
2026-12-01 15:18:09 UTC  CROP  P40 P40_c04.jpg scan_box=1152,2306,1207,2359 size=700x675
2026-12-01 15:19:13 UTC  APPLY  places=28 changed=12 page_sha256=4ad4cc9d3f3df47062584cdef7b62d0393579865b8656a0868b46ffb3f1b58a3 answers_sha256=c9b4931225a95d7386efb5c63812c7fdd6bda3c78e70d66b2b978d229f6a33cd unknown_commands=0
2026-12-01 15:19:14 UTC  DONE  all conditions hold
2026-12-01 15:32:57 UTC  DONE  all conditions hold
2026-12-01 15:35:30 UTC  DONE  all conditions hold
```
