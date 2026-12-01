# How the run worked: FIXS16_34_135

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS16_34_135

Page: cote 34, scan 135. Written by tools/done.py from out/progress.log, 2026-12-01 15:26:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 14 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 24 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:57:29 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=0
2026-12-01 10:58:26 UTC  CROP  P01 P01_c01.jpg scan_box=255,87,479,136 size=700x153
2026-12-01 10:58:27 UTC  CROP  P03 P03_c01.jpg scan_box=1381,130,1521,184 size=700x270 on=G01
2026-12-01 10:58:28 UTC  CROP  P04 P04_c01.jpg scan_box=448,210,616,258 size=700x200
2026-12-01 10:58:29 UTC  CROP  P05 P05_c01.jpg scan_box=553,249,909,311 size=700x122
2026-12-01 10:58:29 UTC  CROP  P06 P06_c01.jpg scan_box=1031,292,1139,389 size=700x629
2026-12-01 10:58:30 UTC  CROP  P07 P07_c01.jpg scan_box=848,378,923,435 size=700x532
2026-12-01 10:58:30 UTC  CROP  P08 P08_c01.jpg scan_box=545,531,1057,610 size=700x108
2026-12-01 10:58:30 UTC  CROP  P09 P09_c01.jpg scan_box=730,640,913,702 size=700x237
2026-12-01 10:58:32 UTC  CROP  P10 P10_c01.jpg scan_box=872,721,1055,796 size=700x287
2026-12-01 10:58:34 UTC  CROP  P11 P11_c01.jpg scan_box=282,781,961,914 size=700x137
2026-12-01 10:58:35 UTC  CROP  P12 P12_c01.jpg scan_box=1364,931,1635,996 size=700x168
2026-12-01 10:58:36 UTC  CROP  P13 P13_c01.jpg scan_box=301,1046,543,1148 size=700x295
2026-12-01 10:58:38 UTC  CROP  P14 P14_c01.jpg scan_box=694,1037,763,1112 size=644x700
2026-12-01 10:58:39 UTC  CROP  P16 P16_c01.jpg scan_box=281,1104,568,1195 size=700x222
2026-12-01 10:58:41 UTC  CROP  P17 P17_c01.jpg scan_box=1531,1102,1625,1208 size=621x700
2026-12-01 10:58:42 UTC  CROP  P18 P18_c01.jpg scan_box=529,1246,825,1315 size=700x163
2026-12-01 10:58:43 UTC  CROP  P19 P19_c01.jpg scan_box=870,1223,1175,1308 size=700x195
2026-12-01 10:58:43 UTC  CROP  P20 P20_c01.jpg scan_box=1386,1174,1487,1252 size=700x541
2026-12-01 10:58:44 UTC  CROP  P21 P21_c01.jpg scan_box=165,1305,646,1572 size=700x389 on=G05
2026-12-01 10:58:45 UTC  CROP  P21 P21_c02.jpg scan_box=618,1306,995,1583 size=700x514 on=G05
2026-12-01 10:58:46 UTC  CROP  P21 P21_c03.jpg scan_box=288,1788,1072,1955 size=700x149 on=G06
2026-12-01 10:58:47 UTC  CROP  P22 P22_c01.jpg scan_box=1052,1296,1393,1552 size=700x526
2026-12-01 10:58:49 UTC  CROP  P22 P22_c02.jpg scan_box=1393,1295,1675,1556 size=700x648
2026-12-01 10:58:51 UTC  CROP  P22 P22_c03.jpg scan_box=1070,1562,1675,1744 size=700x211
2026-12-01 10:58:57 UTC  CROP  P23 P23_c01.jpg scan_box=687,1829,743,1897 size=576x700
2026-12-01 10:58:59 UTC  CROP  P24 P24_c01.jpg scan_box=962,1831,1041,1894 size=700x558
2026-12-01 10:59:01 UTC  CROP  P25 P25_c01.jpg scan_box=324,1949,390,2018 size=670x700
2026-12-01 10:59:03 UTC  CROP  P26 P26_c01.jpg scan_box=1017,1886,1104,1960 size=700x595
2026-12-01 10:59:04 UTC  CROP  P27 P27_c01.jpg scan_box=1432,1838,1573,1950 size=700x556
2026-12-01 10:59:06 UTC  CROP  P28 P28_c01.jpg scan_box=1571,1878,1652,1955 size=700x665
2026-12-01 10:59:08 UTC  CROP  P29 P29_c01.jpg scan_box=766,1968,832,2031 size=700x668
2026-12-01 10:59:14 UTC  CROP  P30 P30_c01.jpg scan_box=839,1952,953,2023 size=700x436
2026-12-01 10:59:17 UTC  CROP  P31 P31_c01.jpg scan_box=1434,1951,1518,2019 size=700x567
2026-12-01 10:59:21 UTC  CROP  P32 P32_c01.jpg scan_box=1585,1955,1660,2021 size=700x616
2026-12-01 10:59:26 UTC  CROP  P33 P33_c01.jpg scan_box=1199,2038,1270,2108 size=700x690
2026-12-01 11:00:29 UTC  CROP  P21 P21_c04.jpg scan_box=286,1692,879,1803 size=700x131 on=G06
2026-12-01 11:00:35 UTC  CROP  P22 P22_c04.jpg scan_box=1524,1243,1665,1369 size=700x626 on=G04
2026-12-01 11:00:41 UTC  CROP  P33 P33_c02.jpg scan_box=1133,2042,1237,2119 size=700x518
2026-12-01 11:01:48 UTC  READINGS  places=33 letters=47 seen_sha256=25398db29841a0ee8c33393b95fe623b0f59929ba4b2e6ae704215832c15f64e
2026-12-01 11:03:33 UTC  CROP  P22 P22_c05.jpg scan_box=292,1840,501,1927 size=700x291 on=G06
2026-12-01 11:03:41 UTC  CROP  P15 P15_c01.jpg scan_box=875,1065,1213,1133 size=700x141
2026-12-01 11:03:47 UTC  CROP  P16 P16_c02.jpg scan_box=410,1105,564,1190 size=700x386
2026-12-01 11:03:57 UTC  CROP  P01 P01_c02.jpg scan_box=355,90,477,135 size=700x258
2026-12-01 11:05:55 UTC  APPLY  places=33 changed=7 page_sha256=9f01ec3d3a60bb41171280493e7bfa1f54b9b2da23c142ab42b1fb0c380e75c3 answers_sha256=7ce9bbaf04e1ec6432ee81335e0279165a80b3d49cff97523230a30ce08a3cff unknown_commands=0
2026-12-01 11:06:26 UTC  DONE  all conditions hold
2026-12-01 15:23:49 UTC  DONE  all conditions hold
2026-12-01 15:26:09 UTC  DONE  all conditions hold
```
