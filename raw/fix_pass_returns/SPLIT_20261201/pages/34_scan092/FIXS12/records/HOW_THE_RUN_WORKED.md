# How the run worked: FIXS12_34_092

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_092

Page: cote 34, scan 92. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| PLAIN | 2 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 7 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:34:13 UTC  PLACES  places=29 pictures=5 his=0 placed_by_map=26
2026-12-01 10:34:50 UTC  CROP  P02 P02_c01.jpg scan_box=595,185,771,281 size=700x382
2026-12-01 10:34:51 UTC  CROP  P02 P02_c02.jpg scan_box=1093,175,1335,272 size=700x281
2026-12-01 10:34:52 UTC  CROP  P02 P02_c03.jpg scan_box=1403,186,1580,290 size=700x411
2026-12-01 10:34:53 UTC  CROP  P04 P04_c01.jpg scan_box=936,358,1174,472 size=700x335
2026-12-01 10:34:54 UTC  CROP  P04 P04_c02.jpg scan_box=1105,340,1149,388 size=642x700
2026-12-01 10:34:55 UTC  CROP  P05 P05_c01.jpg scan_box=467,474,762,573 size=700x235
2026-12-01 10:34:56 UTC  CROP  P06 P06_c01.jpg scan_box=280,595,368,678 size=700x660
2026-12-01 10:34:57 UTC  CROP  P07 P07_c01.jpg scan_box=676,782,901,869 size=700x271
2026-12-01 10:34:57 UTC  CROP  P07 P07_c02.jpg scan_box=1064,738,1581,848 size=700x149
2026-12-01 10:34:58 UTC  CROP  P09 P09_c01.jpg scan_box=655,944,901,1054 size=700x313
2026-12-01 10:34:59 UTC  CROP  P09 P09_c02.jpg scan_box=1097,906,1486,1039 size=700x239
2026-12-01 10:34:59 UTC  CROP  P09 P09_c03.jpg scan_box=1492,921,1674,1015 size=700x362
2026-12-01 10:34:59 UTC  CROP  P10 P10_c01.jpg scan_box=467,1094,629,1179 size=700x367
2026-12-01 10:35:00 UTC  CROP  P11 P11_c01.jpg scan_box=864,1037,1256,1123 size=700x154
2026-12-01 10:35:00 UTC  CROP  P12 P12_c01.jpg scan_box=692,1145,1156,1269 size=700x187
2026-12-01 10:35:00 UTC  CROP  P13 P13_c01.jpg scan_box=1269,1125,1445,1189 size=700x255
2026-12-01 10:35:01 UTC  CROP  P14 P14_c01.jpg scan_box=359,1229,993,1336 size=700x118
2026-12-01 10:35:01 UTC  CROP  P14 P14_c02.jpg scan_box=283,1317,1108,1412 size=700x81
2026-12-01 10:35:02 UTC  CROP  P14 P14_c03.jpg scan_box=377,1296,556,1372 size=700x297
2026-12-01 10:35:02 UTC  CROP  P15 P15_c01.jpg scan_box=1079,1258,1581,1403 size=700x202
2026-12-01 10:35:02 UTC  CROP  P16 P16_c01.jpg scan_box=559,1565,838,1643 size=700x196
2026-12-01 10:35:03 UTC  CROP  P17 P17_c01.jpg scan_box=554,1633,708,1704 size=700x323
2026-12-01 10:35:03 UTC  CROP  P18 P18_c01.jpg scan_box=1304,1603,1612,1672 size=700x157
2026-12-01 10:35:03 UTC  CROP  P19 P19_c01.jpg scan_box=1065,1715,1178,1782 size=700x415
2026-12-01 10:35:04 UTC  CROP  P20 P20_c01.jpg scan_box=310,1823,549,1883 size=700x176
2026-12-01 10:35:04 UTC  CROP  P21 P21_c01.jpg scan_box=294,1892,582,1976 size=700x204
2026-12-01 10:35:04 UTC  CROP  P22 P22_c01.jpg scan_box=1268,1945,1335,2014 size=680x700
2026-12-01 10:35:05 UTC  CROP  P23 P23_c01.jpg scan_box=1469,1972,1553,2013 size=700x342
2026-12-01 10:35:05 UTC  CROP  P24 P24_c01.jpg scan_box=296,2041,418,2107 size=700x379
2026-12-01 10:35:05 UTC  CROP  P25 P25_c01.jpg scan_box=1078,2006,1132,2077 size=532x700
2026-12-01 10:35:06 UTC  CROP  P26 P26_c01.jpg scan_box=1193,2022,1539,2088 size=700x134
2026-12-01 10:35:06 UTC  CROP  P27 P27_c01.jpg scan_box=256,26,1643,103 size=700x39 on=G01
2026-12-01 10:35:06 UTC  CROP  P28 P28_c01.jpg scan_box=19,1198,281,1349 size=700x403 on=G03
2026-12-01 10:35:07 UTC  CROP  P29 P29_c01.jpg scan_box=26,1351,237,1426 size=700x249 on=G03
2026-12-01 10:35:34 UTC  CROP  P02 P02_c04.jpg scan_box=853,191,1056,272 size=700x279
2026-12-01 10:35:35 UTC  CROP  P02 P02_c05.jpg scan_box=1415,205,1486,244 size=700x385
2026-12-01 10:35:35 UTC  CROP  P11 P11_c02.jpg scan_box=865,1068,1256,1152 size=700x150
2026-12-01 10:35:35 UTC  CROP  P13 P13_c02.jpg scan_box=1262,1176,1443,1243 size=700x259
2026-12-01 10:35:36 UTC  CROP  P27 P27_c02.jpg scan_box=258,19,932,112 size=700x97 on=G01
2026-12-01 10:35:36 UTC  CROP  P27 P27_c03.jpg scan_box=913,21,1621,113 size=700x91 on=G01
2026-12-01 10:35:37 UTC  CROP  P29 P29_c02.jpg scan_box=27,1351,238,1433 size=700x272 on=G03
2026-12-01 10:36:15 UTC  READINGS  places=29 letters=50 seen_sha256=e779d4687c410d56a4ef30b52b619614a10a6eb5af0823501f94d81da9af3519
2026-12-01 10:36:44 UTC  CROP  P14 P14_c04.jpg scan_box=864,1214,1629,1307 size=700x85
2026-12-01 10:36:44 UTC  CROP  P14 P14_c05.jpg scan_box=509,1303,1085,1405 size=700x124
2026-12-01 10:36:45 UTC  CROP  P12 P12_c02.jpg scan_box=796,1190,990,1270 size=700x289 on=G03
2026-12-01 10:36:45 UTC  CROP  P18 P18_c02.jpg scan_box=1512,1601,1593,1675 size=700x640
2026-12-01 10:36:45 UTC  CROP  P20 P20_c02.jpg scan_box=305,1818,542,1883 size=700x192
2026-12-01 10:38:54 UTC  APPLY  places=29 changed=12 page_sha256=8a3d8b74737c5a6dc749b831e4baf2e9fcd9082ccb7a4d25f8ddbfe171fdcf65 answers_sha256=ef5276ec703d89c895f774115d9b42612aa7881afa0ab3591d1ae63daa2b6174 unknown_commands=0
2026-12-01 10:38:54 UTC  DONE  all conditions hold
2026-12-01 15:21:59 UTC  DONE  all conditions hold
```
