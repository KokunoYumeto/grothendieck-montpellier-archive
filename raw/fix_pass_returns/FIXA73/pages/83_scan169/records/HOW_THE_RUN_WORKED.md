# How the run worked: FIXA73_83_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA73_83_169

Page: cote 83, scan 169. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 49 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:12:58 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=0
2026-12-01 11:13:22 UTC  CROP  P01 P01_c01.jpg scan_box=544,187,730,264 size=700x290
2026-12-01 11:13:22 UTC  CROP  P01 P01_c02.jpg scan_box=911,187,1094,255 size=700x260
2026-12-01 11:13:22 UTC  CROP  P01 P01_c03.jpg scan_box=553,256,712,323 size=700x295
2026-12-01 11:13:22 UTC  CROP  P01 P01_c04.jpg scan_box=874,253,1039,298 size=700x191
2026-12-01 11:13:22 UTC  CROP  P03 P03_c01.jpg scan_box=792,402,951,489 size=700x383
2026-12-01 11:13:22 UTC  CROP  P03 P03_c02.jpg scan_box=994,405,1210,489 size=700x272
2026-12-01 11:13:22 UTC  CROP  P03 P03_c03.jpg scan_box=572,518,844,571 size=700x136
2026-12-01 11:13:22 UTC  CROP  P03 P03_c04.jpg scan_box=973,502,1078,561 size=700x393
2026-12-01 11:13:22 UTC  CROP  P04 P04_c01.jpg scan_box=582,613,874,825 size=700x508 on=page
2026-12-01 11:13:22 UTC  CROP  P04 P04_c02.jpg scan_box=866,613,1106,817 size=700x595 on=page
2026-12-01 11:13:40 UTC  CROP  P04 P04_c03.jpg scan_box=1086,613,1445,825 size=700x413 on=page
2026-12-01 11:13:40 UTC  CROP  P04 P04_c04.jpg scan_box=1086,633,1290,749 size=700x398 on=page
2026-12-01 11:13:40 UTC  CROP  P05 P05_c01.jpg scan_box=548,1317,740,1389 size=700x262
2026-12-01 11:13:40 UTC  CROP  P07 P07_c01.jpg scan_box=928,1455,1157,1515 size=700x183
2026-12-01 11:13:40 UTC  CROP  P07 P07_c02.jpg scan_box=1180,1447,1382,1514 size=700x232
2026-12-01 11:13:40 UTC  CROP  P07 P07_c03.jpg scan_box=1385,1422,1516,1492 size=700x374
2026-12-01 11:13:40 UTC  CROP  P07 P07_c04.jpg scan_box=1500,1418,1669,1495 size=700x319
2026-12-01 11:13:40 UTC  CROP  P07 P07_c05.jpg scan_box=460,1524,953,1616 size=700x131
2026-12-01 11:13:40 UTC  CROP  P08 P08_c01.jpg scan_box=325,1618,719,1693 size=700x133 on=G04
2026-12-01 11:13:40 UTC  CROP  P08 P08_c02.jpg scan_box=689,1614,1102,1681 size=700x114 on=G04
2026-12-01 11:14:05 UTC  CROP  P09 P09_c01.jpg scan_box=329,1776,476,1844 size=700x324
2026-12-01 11:14:05 UTC  CROP  P10 P10_c01.jpg scan_box=860,1734,1054,1794 size=700x216
2026-12-01 11:14:05 UTC  CROP  P11 P11_c01.jpg scan_box=1094,1712,1275,1779 size=700x259
2026-12-01 11:14:05 UTC  CROP  P12 P12_c01.jpg scan_box=682,1875,776,1949 size=700x551
2026-12-01 11:14:05 UTC  CROP  P12 P12_c02.jpg scan_box=834,1877,908,1941 size=700x605
2026-12-01 11:14:05 UTC  CROP  P12 P12_c03.jpg scan_box=1119,1850,1388,1915 size=700x169
2026-12-01 11:14:06 UTC  CROP  P13 P13_c01.jpg scan_box=1239,1935,1325,1999 size=700x521
2026-12-01 11:14:06 UTC  CROP  P14 P14_c01.jpg scan_box=1341,1918,1614,1998 size=700x205
2026-12-01 11:14:06 UTC  CROP  P15 P15_c01.jpg scan_box=422,2039,497,2091 size=700x485
2026-12-01 11:14:06 UTC  CROP  P17 P17_c01.jpg scan_box=303,2090,551,2170 size=700x226
2026-12-01 11:14:22 UTC  CROP  P17 P17_c02.jpg scan_box=572,2051,816,2142 size=700x261
2026-12-01 11:14:22 UTC  CROP  P17 P17_c03.jpg scan_box=817,2040,1073,2120 size=700x219
2026-12-01 11:14:22 UTC  CROP  P17 P17_c04.jpg scan_box=1243,2019,1462,2093 size=700x237
2026-12-01 11:14:22 UTC  CROP  P18 P18_c01.jpg scan_box=475,2164,683,2308 size=700x485 on=page
2026-12-01 11:14:22 UTC  CROP  P18 P18_c02.jpg scan_box=670,2160,823,2328 size=638x700 on=page
2026-12-01 11:14:23 UTC  CROP  P18 P18_c03.jpg scan_box=806,2172,1026,2300 size=700x407 on=page
2026-12-01 11:14:23 UTC  CROP  P18 P18_c04.jpg scan_box=1014,2156,1258,2288 size=700x379 on=page
2026-12-01 11:14:23 UTC  CROP  P18 P18_c05.jpg scan_box=1257,2148,1489,2276 size=700x386 on=page
2026-12-01 11:14:23 UTC  CROP  P18 P18_c06.jpg scan_box=1485,2152,1681,2280 size=700x457 on=page
2026-12-01 11:14:23 UTC  CROP  P19 P19_c01.jpg scan_box=51,673,212,845 size=655x700 on=page
2026-12-01 11:14:23 UTC  CROP  P20 P20_c01.jpg scan_box=119,928,252,1200 size=342x700 on=page
2026-12-01 11:14:41 UTC  CROP  P18 P18_c07.jpg scan_box=938,2156,1038,2264 size=648x700 on=page
2026-12-01 11:14:41 UTC  CROP  P18 P18_c08.jpg scan_box=1157,2188,1266,2268 size=700x514 on=page
2026-12-01 11:14:41 UTC  CROP  P18 P18_c09.jpg scan_box=786,2200,974,2328 size=700x477 on=page
2026-12-01 11:14:41 UTC  CROP  P18 P18_c10.jpg scan_box=511,2192,587,2284 size=578x700 on=page
2026-12-01 11:14:41 UTC  CROP  P18 P18_c11.jpg scan_box=1429,2140,1525,2264 size=542x700 on=page
2026-12-01 11:14:41 UTC  CROP  P21 P21_c01.jpg scan_box=1561,2033,1681,2308 size=305x700 on=page
2026-12-01 11:14:42 UTC  CROP  P06 P06_c01.jpg scan_box=949,1306,1300,1374 size=700x136
2026-12-01 11:14:42 UTC  CROP  P02 P02_c01.jpg scan_box=306,291,486,364 size=700x284
2026-12-01 11:15:18 UTC  READINGS  places=21 letters=35 seen_sha256=5b14f3aebb42fe969c049fb91f967a2619950e1ac641a5675c6100dbf343ee93
2026-12-01 11:15:49 UTC  CROP  P07 P07_c06.jpg scan_box=1389,1420,1427,1457 size=700x682
2026-12-01 11:15:49 UTC  CROP  P07 P07_c07.jpg scan_box=1069,1465,1160,1497 size=700x246
2026-12-01 11:15:49 UTC  CROP  P12 P12_c04.jpg scan_box=1161,1866,1253,1900 size=700x259
2026-12-01 11:15:49 UTC  CROP  P17 P17_c05.jpg scan_box=1464,2030,1621,2084 size=700x241
2026-12-01 11:15:49 UTC  CROP  P17 P17_c06.jpg scan_box=894,2069,961,2115 size=700x481
2026-12-01 11:15:49 UTC  CROP  P18 P18_c12.jpg scan_box=610,2188,719,2288 size=700x642 on=page
2026-12-01 11:15:49 UTC  CROP  P18 P18_c13.jpg scan_box=890,2188,970,2260 size=700x630 on=page
2026-12-01 11:16:52 UTC  APPLY  places=21 changed=10 page_sha256=91d94faaf6af4e106dbf68c246b41bd08c2547a95d9dbc907485eedbac0ad4b1 answers_sha256=83a1d7b6c1192bbba7877e8b95cc348399b4683be035b381758118e389b944cc unknown_commands=0
2026-12-01 11:17:15 UTC  DONE  all conditions hold
2026-12-01 11:35:57 UTC  DONE  all conditions hold
```
