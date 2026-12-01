# How the run worked: FIXA81_77_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_067

Page: cote 77, scan 67. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:07:59 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=0
2026-12-01 11:08:50 UTC  CROP  P01 P01_c01.jpg scan_box=221,61,354,139 size=700x411
2026-12-01 11:08:50 UTC  CROP  P02 P02_c01.jpg scan_box=1598,65,1669,146 size=614x700
2026-12-01 11:08:50 UTC  CROP  P03 P03_c01.jpg scan_box=576,180,798,318 size=700x435
2026-12-01 11:08:50 UTC  CROP  P03 P03_c02.jpg scan_box=783,178,1134,318 size=700x279
2026-12-01 11:08:50 UTC  CROP  P03 P03_c03.jpg scan_box=1146,175,1510,321 size=700x281
2026-12-01 11:08:51 UTC  CROP  P03 P03_c04.jpg scan_box=423,302,857,421 size=700x192
2026-12-01 11:08:51 UTC  CROP  P04 P04_c01.jpg scan_box=515,450,855,532 size=700x169
2026-12-01 11:08:51 UTC  CROP  P04 P04_c02.jpg scan_box=507,544,1209,614 size=700x70
2026-12-01 11:08:52 UTC  CROP  P05 P05_c01.jpg scan_box=491,989,943,1183 size=700x300
2026-12-01 11:08:52 UTC  CROP  P05 P05_c02.jpg scan_box=914,988,1111,1179 size=700x679
2026-12-01 11:08:52 UTC  CROP  P05 P05_c03.jpg scan_box=1094,1013,1386,1222 size=700x501
2026-12-01 11:08:52 UTC  CROP  P05 P05_c04.jpg scan_box=1361,1021,1665,1198 size=700x408
2026-12-01 11:10:17 UTC  CROP  P04 P04_c03.jpg scan_box=514,601,1259,713 size=700x105 on=page.jpg
2026-12-01 11:10:17 UTC  CROP  P04 P04_c04.jpg scan_box=558,684,1088,776 size=700x122 on=page.jpg
2026-12-01 11:10:17 UTC  CROP  P04 P04_c05.jpg scan_box=1068,633,1662,756 size=700x145 on=page.jpg
2026-12-01 11:10:17 UTC  CROP  P04 P04_c06.jpg scan_box=542,736,1060,852 size=700x157 on=page.jpg
2026-12-01 11:10:17 UTC  CROP  P04 P04_c07.jpg scan_box=565,800,1531,956 size=700x113 on=page.jpg
2026-12-01 11:10:17 UTC  CROP  P05 P05_c05.jpg scan_box=936,1134,1610,1326 size=700x199 on=page.jpg
2026-12-01 11:10:17 UTC  CROP  P06 P06_c01.jpg scan_box=634,1320,1167,1423 size=700x135
2026-12-01 11:10:17 UTC  CROP  P07 P07_c01.jpg scan_box=439,1473,561,1542 size=700x396
2026-12-01 11:10:17 UTC  CROP  P08 P08_c01.jpg scan_box=1218,1434,1512,1540 size=700x252
2026-12-01 11:10:17 UTC  CROP  P09 P09_c01.jpg scan_box=1433,1640,1635,1708 size=700x236
2026-12-01 11:10:17 UTC  CROP  P10 P10_c01.jpg scan_box=688,1760,1110,1851 size=700x151
2026-12-01 11:10:17 UTC  CROP  P10 P10_c02.jpg scan_box=1164,1724,1612,1827 size=700x161
2026-12-01 11:10:17 UTC  CROP  P11 P11_c01.jpg scan_box=217,1881,647,1975 size=700x153
2026-12-01 11:10:17 UTC  CROP  P12 P12_c01.jpg scan_box=852,1839,1094,1933 size=700x272
2026-12-01 11:10:17 UTC  CROP  P13 P13_c01.jpg scan_box=943,1870,1054,1933 size=700x397
2026-12-01 11:10:17 UTC  CROP  P14 P14_c01.jpg scan_box=1073,1828,1625,1931 size=700x131
2026-12-01 11:10:17 UTC  CROP  P14 P14_c02.jpg scan_box=195,2002,289,2077 size=700x559
2026-12-01 11:10:17 UTC  CROP  P15 P15_c01.jpg scan_box=1097,1949,1634,2044 size=700x124
2026-12-01 11:10:17 UTC  CROP  P16 P16_c01.jpg scan_box=316,2083,483,2175 size=700x386
2026-12-01 11:10:17 UTC  CROP  P17 P17_c01.jpg scan_box=272,2152,429,2251 size=700x441
2026-12-01 11:10:18 UTC  CROP  P18 P18_c01.jpg scan_box=721,2153,859,2242 size=700x451
2026-12-01 11:10:18 UTC  CROP  P19 P19_c01.jpg scan_box=1253,2170,1336,2244 size=700x624
2026-12-01 11:10:18 UTC  CROP  P20 P20_c01.jpg scan_box=482,2249,621,2339 size=700x453
2026-12-01 11:10:18 UTC  CROP  P21 P21_c01.jpg scan_box=744,2240,952,2348 size=700x363
2026-12-01 15:06:15 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-01 15:07:25 UTC  CROP  P04 P04_c08.jpg scan_box=1444,600,1582,724 size=700x629
2026-12-01 15:07:25 UTC  CROP  P04 P04_c09.jpg scan_box=555,683,808,756 size=700x202
2026-12-01 15:07:25 UTC  CROP  P04 P04_c10.jpg scan_box=1437,791,1557,861 size=700x408
2026-12-01 15:07:25 UTC  CROP  P04 P04_c11.jpg scan_box=1289,874,1395,946 size=700x475
2026-12-01 15:07:25 UTC  CROP  P03 P03_c05.jpg scan_box=709,307,855,407 size=700x479
2026-12-01 15:07:25 UTC  CROP  P06 P06_c02.jpg scan_box=601,1300,1159,1434 size=700x168
2026-12-01 15:07:57 UTC  READINGS  places=14 letters=23 seen_sha256=442c1e8c3a88b5c65ae46f41fd564e3aac56372c79e5e3e950a25d87115dfece
2026-12-01 15:08:12 UTC  CROP  P21 P21_c02.jpg scan_box=761,2260,855,2338 size=700x581
2026-12-01 15:08:12 UTC  CROP  P15 P15_c02.jpg scan_box=1097,1965,1208,2043 size=700x492
2026-12-01 15:08:12 UTC  CROP  P15 P15_c03.jpg scan_box=1458,1951,1567,2032 size=700x520
2026-12-01 15:08:12 UTC  CROP  P03 P03_c06.jpg scan_box=787,252,913,323 size=700x394
2026-12-01 15:08:12 UTC  CROP  P04 P04_c12.jpg scan_box=1521,671,1672,733 size=700x287
2026-12-01 15:08:12 UTC  CROP  P06 P06_c03.jpg scan_box=1018,1297,1150,1394 size=700x514
2026-12-01 15:09:09 UTC  APPLY  places=14 changed=6 page_sha256=8549295f6315365e48b72d45921239f112522aa98821742f382a82f85bdfd27f answers_sha256=3d64ac78256040f9e7ed9cc68fac78aa610d701044bc64ac9d0a8d6aa475ef3d unknown_commands=0
2026-12-01 15:09:37 UTC  DONE  all conditions hold
2026-12-01 15:44:42 UTC  DONE  all conditions hold
```
