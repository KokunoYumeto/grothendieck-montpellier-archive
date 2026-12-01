# How the run worked: FIXS11_34_081

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_081

Page: cote 34, scan 81. Written by tools/done.py from out/progress.log, 2026-12-01 10:38:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 4 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:35:02 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=0
2026-12-01 10:35:41 UTC  CROP  P01 P01_c01.jpg scan_box=1282,23,1504,138 size=700x363
2026-12-01 10:35:41 UTC  CROP  P02 P02_c01.jpg scan_box=1060,258,1361,342 size=700x195 on=page.jpg
2026-12-01 10:35:41 UTC  CROP  P03 P03_c01.jpg scan_box=950,324,1048,402 size=700x557 on=G02
2026-12-01 10:35:42 UTC  CROP  P04 P04_c01.jpg scan_box=476,466,964,559 size=700x133
2026-12-01 10:35:42 UTC  CROP  P04 P04_c02.jpg scan_box=951,464,1368,555 size=700x153
2026-12-01 10:35:42 UTC  CROP  P05 P05_c01.jpg scan_box=836,532,1046,619 size=700x290
2026-12-01 10:35:42 UTC  CROP  P06 P06_c01.jpg scan_box=1153,672,1325,737 size=700x265
2026-12-01 10:35:43 UTC  CROP  P07 P07_c01.jpg scan_box=1336,672,1543,737 size=700x220
2026-12-01 10:35:43 UTC  CROP  P08 P08_c01.jpg scan_box=584,740,791,813 size=700x247
2026-12-01 10:35:43 UTC  CROP  P10 P10_c01.jpg scan_box=742,943,851,1003 size=700x385
2026-12-01 10:35:44 UTC  CROP  P10 P10_c02.jpg scan_box=515,942,739,1010 size=700x212
2026-12-01 10:35:44 UTC  CROP  P10 P10_c03.jpg scan_box=830,934,1088,1014 size=700x217
2026-12-01 10:35:44 UTC  CROP  P11 P11_c01.jpg scan_box=1289,1000,1521,1087 size=700x262
2026-12-01 10:35:45 UTC  CROP  P13 P13_c01.jpg scan_box=262,1142,476,1220 size=700x255
2026-12-01 10:35:45 UTC  CROP  P13 P13_c02.jpg scan_box=532,1127,922,1209 size=700x147
2026-12-01 10:35:45 UTC  CROP  P13 P13_c03.jpg scan_box=912,1128,1187,1207 size=700x201
2026-12-01 10:35:46 UTC  CROP  P14 P14_c01.jpg scan_box=505,1209,905,1304 size=700x166
2026-12-01 10:35:46 UTC  CROP  P14 P14_c02.jpg scan_box=889,1201,1173,1293 size=700x227
2026-12-01 10:35:46 UTC  CROP  P15 P15_c01.jpg scan_box=1246,1267,1331,1336 size=700x568
2026-12-01 10:35:47 UTC  CROP  P17 P17_c01.jpg scan_box=1449,1267,1651,1371 size=700x360
2026-12-01 10:35:47 UTC  CROP  P18 P18_c01.jpg scan_box=561,1372,675,1469 size=700x596
2026-12-01 10:35:47 UTC  CROP  P20 P20_c01.jpg scan_box=1160,1369,1360,1460 size=700x318
2026-12-01 10:35:48 UTC  CROP  P21 P21_c01.jpg scan_box=564,1475,683,1557 size=700x482
2026-12-01 10:35:48 UTC  CROP  P22 P22_c01.jpg scan_box=1127,1468,1359,1536 size=700x205
2026-12-01 10:35:48 UTC  CROP  P24 P24_c01.jpg scan_box=825,1536,1002,1624 size=700x348
2026-12-01 10:35:49 UTC  CROP  P25 P25_c01.jpg scan_box=886,1568,1050,1631 size=700x269
2026-12-01 10:35:49 UTC  CROP  P27 P27_c01.jpg scan_box=1428,1534,1652,1617 size=700x259
2026-12-01 10:35:50 UTC  CROP  P28 P28_c01.jpg scan_box=1400,1636,1464,1722 size=521x700
2026-12-01 10:35:50 UTC  CROP  P29 P29_c01.jpg scan_box=440,1742,726,1814 size=700x176
2026-12-01 10:35:51 UTC  CROP  P29 P29_c02.jpg scan_box=730,1738,962,1808 size=700x211
2026-12-01 10:35:51 UTC  CROP  P31 P31_c01.jpg scan_box=1298,1806,1596,1891 size=700x200
2026-12-01 10:36:15 UTC  CROP  P02 P02_c02.jpg scan_box=1056,247,1342,316 size=700x169 on=page.jpg
2026-12-01 10:36:16 UTC  CROP  P12 P12_c01.jpg scan_box=1467,1000,1553,1060 size=700x488
2026-12-01 10:36:16 UTC  CROP  P28 P28_c02.jpg scan_box=1374,1621,1465,1694 size=700x562
2026-12-01 10:36:16 UTC  CROP  P29 P29_c03.jpg scan_box=448,1749,523,1808 size=700x551
2026-12-01 10:36:53 UTC  READINGS  places=31 letters=54 seen_sha256=5dd9a26501b66894a9264d7d8b4c00fec953018d98eac699c5cfed45485f91dd
2026-12-01 10:37:34 UTC  CROP  P19 P19_c01.jpg scan_box=674,1377,835,1458 size=700x352
2026-12-01 10:37:34 UTC  CROP  P26 P26_c01.jpg scan_box=1215,1562,1423,1628 size=700x222
2026-12-01 10:38:44 UTC  APPLY  places=31 changed=13 page_sha256=ea1d982ee07ce19366535864adf011087c80303f4a74628998389ac5fa2faf48 answers_sha256=98e84ac74a32c81fa9290009ad7ff604955389058f3088251349778265969f4c unknown_commands=0
2026-12-01 10:38:44 UTC  DONE  all conditions hold
```
