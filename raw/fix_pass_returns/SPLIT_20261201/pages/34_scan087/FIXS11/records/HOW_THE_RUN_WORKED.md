# How the run worked: FIXS11_34_087

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_087

Page: cote 34, scan 87. Written by tools/done.py from out/progress.log, 2026-12-01 10:55:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 3 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 23 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 10:50:37 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=0
2026-12-01 10:51:26 UTC  CROP  P01 P01_c01.jpg scan_box=412,41,836,156 size=700x190 on=page.jpg
2026-12-01 10:51:27 UTC  CROP  P01 P01_c02.jpg scan_box=798,41,1218,160 size=700x198 on=page.jpg
2026-12-01 10:51:29 UTC  CROP  P02 P02_c01.jpg scan_box=431,166,535,240 size=700x498
2026-12-01 10:51:30 UTC  CROP  P03 P03_c01.jpg scan_box=1151,180,1241,243 size=700x490
2026-12-01 10:51:32 UTC  CROP  P04 P04_c01.jpg scan_box=590,258,709,316 size=700x341
2026-12-01 10:51:35 UTC  CROP  P05 P05_c01.jpg scan_box=868,253,983,316 size=700x383
2026-12-01 10:51:37 UTC  CROP  P06 P06_c01.jpg scan_box=660,343,970,458 size=700x260
2026-12-01 10:51:38 UTC  CROP  P06 P06_c02.jpg scan_box=1003,351,1354,449 size=700x195
2026-12-01 10:51:39 UTC  CROP  P07 P07_c01.jpg scan_box=1209,488,1309,565 size=700x539
2026-12-01 10:51:41 UTC  CROP  P08 P08_c01.jpg scan_box=1399,491,1668,572 size=700x211
2026-12-01 10:51:42 UTC  CROP  P09 P09_c01.jpg scan_box=238,584,578,656 size=700x148
2026-12-01 10:51:45 UTC  CROP  P10 P10_c01.jpg scan_box=1000,594,1122,641 size=700x270
2026-12-01 10:51:47 UTC  CROP  P11 P11_c01.jpg scan_box=1283,578,1544,682 size=700x279
2026-12-01 10:51:49 UTC  CROP  P12 P12_c01.jpg scan_box=1272,714,1355,776 size=700x523
2026-12-01 10:51:50 UTC  CROP  P13 P13_c01.jpg scan_box=607,783,806,857 size=700x260
2026-12-01 10:51:52 UTC  CROP  P13 P13_c02.jpg scan_box=805,775,1201,860 size=700x150
2026-12-01 10:51:53 UTC  CROP  P15 P15_c01.jpg scan_box=614,868,788,939 size=700x286
2026-12-01 10:51:55 UTC  CROP  P15 P15_c02.jpg scan_box=795,853,1038,968 size=700x331
2026-12-01 10:51:57 UTC  CROP  P16 P16_c01.jpg scan_box=207,958,348,1040 size=700x407
2026-12-01 10:51:58 UTC  CROP  P17 P17_c01.jpg scan_box=1272,946,1376,1052 size=687x700
2026-12-01 10:52:00 UTC  CROP  P18 P18_c01.jpg scan_box=1450,1281,1550,1388 size=654x700 on=page.jpg
2026-12-01 10:52:02 UTC  CROP  P19 P19_c01.jpg scan_box=1550,1281,1672,1388 size=700x614 on=page.jpg
2026-12-01 10:52:04 UTC  CROP  P20 P20_c01.jpg scan_box=741,1298,1149,1352 size=700x93
2026-12-01 10:52:06 UTC  CROP  P22 P22_c01.jpg scan_box=639,1341,1066,1443 size=700x167
2026-12-01 10:52:09 UTC  CROP  P24 P24_c01.jpg scan_box=293,1644,641,1756 size=700x225
2026-12-01 10:52:10 UTC  CROP  P25 P25_c01.jpg scan_box=1141,1671,1239,1726 size=700x393
2026-12-01 10:52:12 UTC  CROP  P26 P26_c01.jpg scan_box=1540,1660,1627,1723 size=700x507
2026-12-01 10:52:14 UTC  CROP  P27 P27_c01.jpg scan_box=680,1763,779,1819 size=700x396
2026-12-01 10:52:17 UTC  CROP  P28 P28_c01.jpg scan_box=927,1763,1012,1840 size=700x634
2026-12-01 10:52:20 UTC  CROP  P29 P29_c01.jpg scan_box=1000,1738,1363,1851 size=700x218
2026-12-01 10:52:23 UTC  CROP  P29 P29_c02.jpg scan_box=1383,1681,1643,1849 size=700x452
2026-12-01 10:52:24 UTC  CROP  P30 P30_c01.jpg scan_box=887,1852,1076,1937 size=700x315
2026-12-01 10:52:25 UTC  CROP  P31 P31_c01.jpg scan_box=263,1950,583,2076 size=700x276
2026-12-01 10:52:26 UTC  CROP  P31 P31_c02.jpg scan_box=593,1949,791,2091 size=700x502
2026-12-01 10:52:56 UTC  CROP  P12 P12_c02.jpg scan_box=1244,642,1442,731 size=700x315
2026-12-01 10:53:02 UTC  CROP  P18 P18_c02.jpg scan_box=1340,1182,1543,1270 size=700x303 on=page.jpg
2026-12-01 10:53:06 UTC  CROP  P19 P19_c02.jpg scan_box=1496,1178,1669,1270 size=700x372 on=page.jpg
2026-12-01 10:53:09 UTC  CROP  P20 P20_c02.jpg scan_box=733,1271,912,1312 size=700x160 on=G03
2026-12-01 10:53:12 UTC  CROP  P24 P24_c02.jpg scan_box=336,1647,381,1714 size=470x700
2026-12-01 10:53:15 UTC  CROP  P29 P29_c03.jpg scan_box=1130,1747,1266,1803 size=700x288
2026-12-01 10:54:00 UTC  READINGS  places=31 letters=53 seen_sha256=3caeedb013047bfb847ce71724d7ac9dcd872bfb58399506685f6aae0eab602e
2026-12-01 10:54:21 UTC  CROP  P17 P17_c02.jpg scan_box=1122,945,1661,1083 size=700x179 on=page.jpg
2026-12-01 10:54:21 UTC  CROP  P17 P17_c03.jpg scan_box=206,1006,767,1136 size=700x162 on=page.jpg
2026-12-01 10:54:21 UTC  CROP  P17 P17_c04.jpg scan_box=702,1014,1245,1132 size=700x152 on=page.jpg
2026-12-01 10:54:22 UTC  CROP  P17 P17_c05.jpg scan_box=1187,1014,1657,1140 size=700x188 on=page.jpg
2026-12-01 10:54:23 UTC  CROP  P17 P17_c06.jpg scan_box=213,1098,871,1178 size=700x85 on=page.jpg
2026-12-01 10:54:24 UTC  CROP  P23 P23_c01.jpg scan_box=418,1479,742,1552 size=700x158
2026-12-01 10:55:57 UTC  APPLY  places=31 changed=14 page_sha256=af661f69708afaa0aa506d93a62474d824885ab143ca5e1ced73edb379c565eb answers_sha256=88fdee3dcdeb3447f308425dedf9b179e07cd528951fa679d60092ab7c6db88d unknown_commands=0
2026-12-01 10:55:57 UTC  DONE  all conditions hold
```
