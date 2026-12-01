# How the run worked: FIXA101_78_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA101_78_116

Page: cote 78, scan 116. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:03:29 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=0
2026-12-01 11:06:28 UTC  CROP  P01 P01_c01.jpg scan_box=345,66,470,157 size=700x510
2026-12-01 11:06:31 UTC  CROP  P02 P02_c01.jpg scan_box=1177,50,1405,151 size=700x310
2026-12-01 11:06:33 UTC  CROP  P03 P03_c01.jpg scan_box=334,189,434,290 size=693x700
2026-12-01 11:06:36 UTC  CROP  P03 P03_c02.jpg scan_box=475,206,966,292 size=700x123
2026-12-01 11:06:37 UTC  CROP  P04 P04_c01.jpg scan_box=252,298,454,381 size=700x288
2026-12-01 11:06:38 UTC  CROP  P05 P05_c01.jpg scan_box=371,424,480,534 size=694x700
2026-12-01 11:06:39 UTC  CROP  P06 P06_c01.jpg scan_box=671,384,947,501 size=700x297
2026-12-01 11:06:41 UTC  CROP  P07 P07_c01.jpg scan_box=272,493,955,670 size=700x181 on=page.jpg
2026-12-01 11:07:05 UTC  CROP  P07 P07_c02.jpg scan_box=947,509,1670,690 size=700x175 on=page.jpg
2026-12-01 11:07:06 UTC  CROP  P08 P08_c01.jpg scan_box=374,698,884,799 size=700x139 on=G03
2026-12-01 11:07:07 UTC  CROP  P08 P08_c02.jpg scan_box=907,710,1306,790 size=700x140 on=G03
2026-12-01 11:07:11 UTC  CROP  P08 P08_c03.jpg scan_box=1302,713,1673,801 size=700x166 on=G03
2026-12-01 11:07:12 UTC  CROP  P09 P09_c01.jpg scan_box=289,777,903,999 size=700x253 on=page.jpg
2026-12-01 11:07:13 UTC  CROP  P09 P09_c02.jpg scan_box=867,790,1654,1011 size=700x197 on=page.jpg
2026-12-01 11:07:15 UTC  CROP  P09 P09_c03.jpg scan_box=305,982,987,1239 size=700x264 on=page.jpg
2026-12-01 11:07:16 UTC  CROP  P09 P09_c04.jpg scan_box=943,982,1662,1239 size=700x250 on=page.jpg
2026-12-01 11:07:18 UTC  CROP  P09 P09_c05.jpg scan_box=309,1231,1012,1396 size=700x164 on=page.jpg
2026-12-01 11:07:19 UTC  CROP  P09 P09_c06.jpg scan_box=987,1231,1634,1371 size=700x151 on=page.jpg
2026-12-01 11:07:20 UTC  CROP  P10 P10_c01.jpg scan_box=817,1383,945,1468 size=700x465
2026-12-01 11:07:21 UTC  CROP  P11 P11_c01.jpg scan_box=453,1475,604,1567 size=700x426
2026-12-01 11:07:22 UTC  CROP  P12 P12_c01.jpg scan_box=622,1531,1285,1676 size=700x153 on=page.jpg
2026-12-01 11:07:24 UTC  CROP  P12 P12_c02.jpg scan_box=1264,1535,1670,1640 size=700x181 on=page.jpg
2026-12-01 11:07:27 UTC  CROP  P13 P13_c01.jpg scan_box=658,1632,1140,1781 size=700x216 on=page.jpg
2026-12-01 11:07:27 UTC  CROP  P14 P14_c01.jpg scan_box=353,1848,763,1989 size=700x241 on=page.jpg
2026-12-01 11:07:29 UTC  CROP  P14 P14_c02.jpg scan_box=762,1840,1268,1985 size=700x201 on=page.jpg
2026-12-01 11:07:37 UTC  CROP  P15 P15_c01.jpg scan_box=261,2211,574,2352 size=700x315
2026-12-01 11:07:38 UTC  CROP  P15 P15_c02.jpg scan_box=795,2200,1191,2357 size=700x278
2026-12-01 11:07:39 UTC  CROP  P15 P15_c03.jpg scan_box=1198,2176,1624,2353 size=700x291
2026-12-01 11:08:35 UTC  CROP  P07 P07_c03.jpg scan_box=887,413,1594,602 size=700x187 on=page.jpg
2026-12-01 11:08:35 UTC  CROP  P08 P08_c04.jpg scan_box=1569,718,1685,795 size=700x465 on=G03
2026-12-01 11:08:35 UTC  CROP  P09 P09_c07.jpg scan_box=899,834,1268,1011 size=700x336 on=page.jpg
2026-12-01 11:08:35 UTC  CROP  P12 P12_c03.jpg scan_box=622,1648,1120,1756 size=700x152 on=page.jpg
2026-12-01 11:08:35 UTC  CROP  P13 P13_c02.jpg scan_box=365,1851,480,1946 size=700x578 on=G06
2026-12-01 11:08:35 UTC  CROP  P14 P14_c03.jpg scan_box=497,2068,931,2174 size=700x171 on=G07
2026-12-01 11:08:35 UTC  CROP  P14 P14_c04.jpg scan_box=916,2069,1337,2171 size=700x170 on=G07
2026-12-01 11:08:35 UTC  CROP  P14 P14_c05.jpg scan_box=1326,2047,1627,2182 size=700x314 on=G07
2026-12-01 11:08:35 UTC  CROP  P15 P15_c04.jpg scan_box=1159,2198,1341,2323 size=700x481 on=G07
2026-12-01 11:08:56 UTC  CROP  P14 P14_c06.jpg scan_box=262,2076,490,2256 size=700x553 on=G07
2026-12-01 11:08:56 UTC  CROP  P14 P14_c07.jpg scan_box=943,2148,1310,2260 size=700x214 on=G07
2026-12-01 11:08:56 UTC  CROP  P15 P15_c05.jpg scan_box=766,2177,1449,2354 size=700x181 on=page.jpg
2026-12-01 11:08:56 UTC  CROP  P09 P09_c08.jpg scan_box=838,1086,1489,1191 size=700x113 on=page.jpg
2026-12-01 11:08:56 UTC  CROP  P08 P08_c05.jpg scan_box=212,577,955,706 size=700x122 on=page.jpg
2026-12-01 11:08:56 UTC  CROP  P01 P01_c02.jpg scan_box=344,77,462,147 size=700x415 on=G01
2026-12-01 15:05:42 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=13
2026-12-01 15:06:57 UTC  READINGS  places=13 letters=23 seen_sha256=01f77d8a625cb527f13c7da4f8e62abe4746d0a0bb7bd678c72d10caec80c24a
2026-12-01 15:08:46 UTC  APPLY  places=13 changed=7 page_sha256=65bdd4c5ecdf21b13854e42a7a4c02dedb0c32e1491bbb2392bb3e0d63ef922e answers_sha256=dd49201f178bd090cc5d3a98ae5f955490cd5d7a2caa2333c2175c1c17bd0a0c unknown_commands=0
2026-12-01 15:08:46 UTC  DONE  all conditions hold
2026-12-01 15:43:56 UTC  DONE  all conditions hold
```
