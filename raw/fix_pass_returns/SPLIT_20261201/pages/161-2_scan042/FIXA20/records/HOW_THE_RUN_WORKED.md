# How the run worked: FIXA20_161-2_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA20_161-2_042

Page: cote 161-2, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 15:56:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 52 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:51:44 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=17
2026-12-01 15:52:15 UTC  CROP  P01 P01_c01.jpg scan_box=502,41,772,152 size=700x288
2026-12-01 15:52:15 UTC  CROP  P02 P02_c01.jpg scan_box=1040,102,1212,160 size=700x236
2026-12-01 15:52:15 UTC  CROP  P03 P03_c01.jpg scan_box=1075,130,1170,182 size=700x383
2026-12-01 15:52:15 UTC  CROP  P04 P04_c01.jpg scan_box=1093,146,1319,192 size=700x142
2026-12-01 15:52:15 UTC  CROP  P04 P04_c02.jpg scan_box=764,169,987,211 size=700x132
2026-12-01 15:52:15 UTC  CROP  P05 P05_c01.jpg scan_box=807,189,1058,240 size=700x142
2026-12-01 15:52:15 UTC  CROP  P06 P06_c01.jpg scan_box=1170,173,1267,229 size=700x404
2026-12-01 15:52:15 UTC  CROP  P06 P06_c02.jpg scan_box=1256,174,1358,226 size=700x357
2026-12-01 15:52:15 UTC  CROP  P07 P07_c01.jpg scan_box=178,321,350,402 size=700x330
2026-12-01 15:52:15 UTC  CROP  P07 P07_c02.jpg scan_box=242,331,445,389 size=700x200
2026-12-01 15:52:15 UTC  CROP  P08 P08_c01.jpg scan_box=465,338,747,392 size=700x134
2026-12-01 15:52:15 UTC  CROP  P08 P08_c02.jpg scan_box=487,280,717,351 size=700x216
2026-12-01 15:52:15 UTC  CROP  P08 P08_c03.jpg scan_box=656,295,819,371 size=700x326
2026-12-01 15:52:15 UTC  CROP  P09 P09_c01.jpg scan_box=272,395,408,498 size=700x530
2026-12-01 15:52:15 UTC  CROP  P09 P09_c02.jpg scan_box=364,376,561,453 size=700x274
2026-12-01 15:52:15 UTC  CROP  P10 P10_c01.jpg scan_box=814,355,1115,448 size=700x216
2026-12-01 15:52:15 UTC  CROP  P13 P13_c01.jpg scan_box=836,584,1002,658 size=700x312
2026-12-01 15:52:15 UTC  CROP  P14 P14_c01.jpg scan_box=1076,582,1198,647 size=700x373
2026-12-01 15:52:15 UTC  CROP  P15 P15_c01.jpg scan_box=814,747,917,817 size=700x476
2026-12-01 15:52:15 UTC  CROP  P16 P16_c01.jpg scan_box=1165,808,1383,870 size=700x199
2026-12-01 15:52:15 UTC  CROP  P17 P17_c01.jpg scan_box=173,824,318,915 size=700x439
2026-12-01 15:52:15 UTC  CROP  P17 P17_c02.jpg scan_box=348,824,692,906 size=700x167
2026-12-01 15:52:15 UTC  CROP  P17 P17_c03.jpg scan_box=620,825,863,909 size=700x242
2026-12-01 15:52:15 UTC  CROP  P17 P17_c04.jpg scan_box=358,870,714,971 size=700x199
2026-12-01 15:52:15 UTC  CROP  P17 P17_c05.jpg scan_box=640,889,898,966 size=700x209
2026-12-01 15:52:15 UTC  CROP  P19 P19_c01.jpg scan_box=210,1301,514,1371 size=700x161
2026-12-01 15:52:15 UTC  CROP  P19 P19_c02.jpg scan_box=540,1291,860,1358 size=700x147
2026-12-01 15:52:15 UTC  CROP  P19 P19_c03.jpg scan_box=846,1278,1128,1354 size=700x189
2026-12-01 15:52:15 UTC  CROP  P19 P19_c04.jpg scan_box=1131,1253,1365,1352 size=700x296
2026-12-01 15:52:29 UTC  CROP  P20 P20_c01.jpg scan_box=159,1349,440,1436 size=700x217
2026-12-01 15:52:29 UTC  CROP  P20 P20_c02.jpg scan_box=412,1326,732,1417 size=700x199
2026-12-01 15:52:29 UTC  CROP  P20 P20_c03.jpg scan_box=639,1342,825,1399 size=700x215
2026-12-01 15:52:29 UTC  CROP  P20 P20_c04.jpg scan_box=801,1326,1140,1395 size=700x142
2026-12-01 15:52:29 UTC  CROP  P20 P20_c05.jpg scan_box=1132,1313,1360,1388 size=700x230
2026-12-01 15:52:29 UTC  CROP  P20 P20_c06.jpg scan_box=371,1379,746,1439 size=700x112
2026-12-01 15:52:29 UTC  CROP  P20 P20_c07.jpg scan_box=743,1369,1123,1448 size=700x146
2026-12-01 15:52:29 UTC  CROP  P20 P20_c08.jpg scan_box=301,1427,645,1490 size=700x128
2026-12-01 15:52:29 UTC  CROP  P20 P20_c09.jpg scan_box=620,1415,1028,1487 size=700x124
2026-12-01 15:52:29 UTC  CROP  P20 P20_c10.jpg scan_box=1023,1410,1369,1483 size=700x148
2026-12-01 15:52:29 UTC  CROP  P20 P20_c11.jpg scan_box=158,1475,530,1539 size=700x120
2026-12-01 15:52:29 UTC  CROP  P20 P20_c12.jpg scan_box=502,1469,851,1534 size=700x130
2026-12-01 15:52:29 UTC  CROP  P20 P20_c13.jpg scan_box=863,1465,1310,1534 size=700x108
2026-12-01 15:52:29 UTC  CROP  P20 P20_c14.jpg scan_box=390,1502,666,1556 size=700x137
2026-12-01 15:52:29 UTC  CROP  P20 P20_c15.jpg scan_box=819,1497,1081,1547 size=700x134
2026-12-01 15:52:29 UTC  CROP  P20 P20_c16.jpg scan_box=1146,1496,1362,1564 size=700x220
2026-12-01 15:52:29 UTC  CROP  P20 P20_c17.jpg scan_box=271,1550,950,1608 size=700x60
2026-12-01 15:52:29 UTC  CROP  P23 P23_c01.jpg scan_box=317,153,684,284 size=700x250 on=G01
2026-12-01 15:52:29 UTC  CROP  P23 P23_c02.jpg scan_box=272,899,767,1059 size=700x226 on=page.jpg
2026-12-01 15:52:29 UTC  CROP  P05 P05_c02.jpg scan_box=773,171,1009,235 size=700x190 on=G01
2026-12-01 15:52:29 UTC  CROP  P09 P09_c03.jpg scan_box=419,378,511,414 size=700x274 on=G02
2026-12-01 15:52:29 UTC  CROP  P16 P16_c02.jpg scan_box=1280,814,1381,866 size=700x360 on=G04
2026-12-01 15:52:29 UTC  CROP  P17 P17_c06.jpg scan_box=568,768,719,834 size=700x306 on=G04
2026-12-01 15:53:11 UTC  READINGS  places=18 letters=33 seen_sha256=dcdd002521a87162fab4ee0e4e2ba3be723df9a571821a427b6b28505c9dc6e8
2026-12-01 15:53:53 UTC  CROP  P06 P06_c03.jpg scan_box=1178,174,1358,226 size=700x202 on=G01
2026-12-01 15:53:53 UTC  CROP  P20 P20_c18.jpg scan_box=174,1497,446,1559 size=700x160 on=G05
2026-12-01 15:55:26 UTC  APPLY  places=18 changed=11 page_sha256=cd795e3e9529578a79a2a11d76d1eacc50de9ba3dfec5093a88c8451263f735b answers_sha256=fb357b67436c2408f54b838535bcf82934be3578bc93dd45f619c7ca866d94d7 unknown_commands=0
2026-12-01 15:55:26 UTC  DONE  all conditions hold
2026-12-01 15:56:42 UTC  DONE  all conditions hold
```
