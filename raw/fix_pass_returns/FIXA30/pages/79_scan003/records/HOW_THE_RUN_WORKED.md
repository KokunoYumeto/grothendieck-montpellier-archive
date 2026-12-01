# How the run worked: FIXA30_79_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA30_79_003

Page: cote 79, scan 3. Written by tools/done.py from out/progress.log, 2026-12-01 15:39:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 50 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 5 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 8 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 23 |
| low | 7 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:57:18 UTC  PLACES  places=39 pictures=3 his=0 placed_by_map=38
2026-12-01 10:58:31 UTC  CROP  P01 P01_c01.jpg scan_box=1676,79,1745,140 size=700x619
2026-12-01 10:58:32 UTC  CROP  P02 P02_c01.jpg scan_box=225,140,286,202 size=689x700
2026-12-01 10:58:34 UTC  CROP  P03 P03_c01.jpg scan_box=802,129,1131,197 size=700x145
2026-12-01 10:58:35 UTC  CROP  P04 P04_c01.jpg scan_box=1682,142,1745,200 size=700x644
2026-12-01 10:58:36 UTC  CROP  P04 P04_c02.jpg scan_box=227,214,291,287 size=614x700
2026-12-01 10:58:38 UTC  CROP  P06 P06_c01.jpg scan_box=1384,191,1593,264 size=700x244
2026-12-01 10:58:39 UTC  CROP  P07 P07_c01.jpg scan_box=816,253,926,341 size=700x560
2026-12-01 10:58:41 UTC  CROP  P07 P07_c02.jpg scan_box=964,253,1312,348 size=700x191
2026-12-01 10:58:42 UTC  CROP  P08 P08_c01.jpg scan_box=227,340,308,419 size=700x683
2026-12-01 10:58:43 UTC  CROP  P09 P09_c01.jpg scan_box=235,422,294,486 size=645x700 on=G01
2026-12-01 10:58:44 UTC  CROP  P10 P10_c01.jpg scan_box=230,492,314,568 size=700x633 on=G01
2026-12-01 10:58:45 UTC  CROP  P12 P12_c01.jpg scan_box=1003,442,1152,533 size=700x428 on=G01
2026-12-01 10:58:46 UTC  CROP  P13 P13_c01.jpg scan_box=1259,429,1399,501 size=700x360 on=G01
2026-12-01 10:58:47 UTC  CROP  P14 P14_c01.jpg scan_box=227,636,320,729 size=700x700
2026-12-01 10:58:48 UTC  CROP  P16 P16_c01.jpg scan_box=1620,620,1753,698 size=700x411
2026-12-01 10:58:49 UTC  CROP  P17 P17_c01.jpg scan_box=223,716,301,803 size=628x700
2026-12-01 10:58:52 UTC  CROP  P18 P18_c01.jpg scan_box=216,802,297,886 size=675x700
2026-12-01 10:58:56 UTC  CROP  P19 P19_c01.jpg scan_box=532,760,791,881 size=700x327
2026-12-01 10:58:58 UTC  CROP  P20 P20_c01.jpg scan_box=833,685,1331,810 size=700x176
2026-12-01 10:59:00 UTC  CROP  P21 P21_c01.jpg scan_box=1327,657,1596,759 size=700x265
2026-12-01 10:59:02 UTC  CROP  P22 P22_c01.jpg scan_box=377,776,1065,881 size=700x107
2026-12-01 10:59:24 UTC  CROP  P16 P16_c02.jpg scan_box=1625,554,1762,628 size=700x378
2026-12-01 10:59:25 UTC  CROP  P22 P22_c02.jpg scan_box=745,746,1226,830 size=700x122
2026-12-01 10:59:25 UTC  CROP  P23 P23_c01.jpg scan_box=1620,673,1753,755 size=700x432
2026-12-01 10:59:25 UTC  CROP  P24 P24_c01.jpg scan_box=220,868,297,946 size=691x700
2026-12-01 10:59:25 UTC  CROP  P25 P25_c01.jpg scan_box=1323,764,1430,823 size=700x386
2026-12-01 10:59:25 UTC  CROP  P25 P25_c02.jpg scan_box=1170,757,1585,837 size=700x135
2026-12-01 10:59:25 UTC  CROP  P26 P26_c01.jpg scan_box=330,891,938,975 size=700x97
2026-12-01 10:59:25 UTC  CROP  P27 P27_c01.jpg scan_box=1588,842,1767,1005 size=700x637
2026-12-01 10:59:25 UTC  CROP  P28 P28_c01.jpg scan_box=269,1009,978,1134 size=700x123
2026-12-01 10:59:26 UTC  CROP  P28 P28_c02.jpg scan_box=864,947,1455,1052 size=700x124 on=G02
2026-12-01 10:59:26 UTC  CROP  P29 P29_c01.jpg scan_box=1604,928,1767,1040 size=700x481 on=G02
2026-12-01 10:59:26 UTC  CROP  P30 P30_c01.jpg scan_box=1037,968,1390,1073 size=700x208 on=G02
2026-12-01 10:59:26 UTC  CROP  P31 P31_c01.jpg scan_box=199,1174,288,1267 size=670x700
2026-12-01 10:59:26 UTC  CROP  P32 P32_c01.jpg scan_box=349,1144,707,1253 size=700x213
2026-12-01 10:59:26 UTC  CROP  P33 P33_c01.jpg scan_box=688,1233,847,1328 size=700x418
2026-12-01 10:59:27 UTC  CROP  P34 P34_c01.jpg scan_box=1082,1172,1437,1255 size=700x164
2026-12-01 10:59:27 UTC  CROP  P35 P35_c01.jpg scan_box=1613,1240,1734,1323 size=700x480
2026-12-01 10:59:27 UTC  CROP  P36 P36_c01.jpg scan_box=1119,1258,1572,1363 size=700x162
2026-12-01 10:59:28 UTC  CROP  P37 P37_c01.jpg scan_box=670,1348,1009,1462 size=700x235 on=G02
2026-12-01 10:59:28 UTC  CROP  P38 P38_c01.jpg scan_box=1620,1315,1734,1403 size=700x540 on=G02
2026-12-01 10:59:29 UTC  CROP  P39 P39_c01.jpg scan_box=3180,2288,3457,2424 size=700x344 on=page.jpg
2026-12-01 10:59:46 UTC  CROP  P11 P11_c01.jpg scan_box=847,465,990,565 size=700x490 on=G02
2026-12-01 10:59:46 UTC  CROP  P15 P15_c01.jpg scan_box=978,610,1236,698 size=700x239
2026-12-01 10:59:46 UTC  CROP  P19 P19_c02.jpg scan_box=567,767,769,843 size=700x263
2026-12-01 10:59:46 UTC  CROP  P27 P27_c02.jpg scan_box=1580,847,1741,939 size=700x400
2026-12-01 10:59:46 UTC  CROP  P30 P30_c02.jpg scan_box=820,1017,983,1096 size=700x339 on=G02
2026-12-01 10:59:46 UTC  CROP  P35 P35_c02.jpg scan_box=1613,1191,1730,1265 size=700x443
2026-12-01 10:59:46 UTC  CROP  P39 P39_c02.jpg scan_box=1564,2318,1719,2442 size=700x560 on=G03
2026-12-01 10:59:47 UTC  CROP  P39 P39_c03.jpg scan_box=3082,2282,3369,2437 size=700x378 on=G03
2026-12-01 11:00:59 UTC  READINGS  places=39 letters=71 seen_sha256=821d435eff85efa73ff86dea22d6dcb89aed2e5c962b821328f2ca3f421edb1a
2026-12-01 11:04:04 UTC  CROP  P31 P31_c02.jpg scan_box=311,1066,730,1174 size=700x180 on=G02
2026-12-01 11:04:05 UTC  CROP  P31 P31_c03.jpg scan_box=681,1057,1048,1148 size=700x174 on=G02
2026-12-01 11:04:05 UTC  CROP  P31 P31_c04.jpg scan_box=1629,994,1746,1082 size=700x526 on=G02
2026-12-01 11:04:06 UTC  CROP  P36 P36_c02.jpg scan_box=1613,1242,1732,1323 size=700x476 on=G02
2026-12-01 11:04:06 UTC  CROP  P20 P20_c02.jpg scan_box=833,710,1397,783 size=700x91
2026-12-01 11:04:06 UTC  CROP  P22 P22_c03.jpg scan_box=710,748,1215,825 size=700x107
2026-12-01 11:04:07 UTC  CROP  P07 P07_c03.jpg scan_box=817,248,897,302 size=700x472
2026-12-01 11:04:07 UTC  CROP  P33 P33_c02.jpg scan_box=700,1238,842,1314 size=700x375
2026-12-01 11:04:07 UTC  CROP  P34 P34_c02.jpg scan_box=1098,1183,1308,1283 size=700x333
2026-12-01 11:06:33 UTC  APPLY  places=39 changed=18 page_sha256=2ad004033f63d7f576b65b3d79844bab074b962b4dce6040b5848c4ef1cffd42 answers_sha256=1f499a40ebcb61adaeb529ce4b2a4599209ef475453a35c824a9f368ac461058 unknown_commands=0
2026-12-01 11:07:54 UTC  DONE  all conditions hold
2026-12-01 15:39:45 UTC  DONE  all conditions hold
```
