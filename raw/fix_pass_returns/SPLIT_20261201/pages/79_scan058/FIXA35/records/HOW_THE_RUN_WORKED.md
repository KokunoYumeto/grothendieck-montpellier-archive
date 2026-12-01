# How the run worked: FIXA35_79_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_058

Page: cote 79, scan 58. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:15:46 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=21
2026-12-01 15:16:16 UTC  CROP  P01 P01_c01.jpg scan_box=467,13,557,64 size=700x397
2026-12-01 15:16:16 UTC  CROP  P02 P02_c01.jpg scan_box=667,72,1131,191 size=700x180
2026-12-01 15:16:16 UTC  CROP  P03 P03_c01.jpg scan_box=475,148,562,243 size=641x700
2026-12-01 15:16:16 UTC  CROP  P04 P04_c01.jpg scan_box=292,267,425,358 size=700x479
2026-12-01 15:16:16 UTC  CROP  P05 P05_c01.jpg scan_box=1048,358,1131,453 size=612x700
2026-12-01 15:16:16 UTC  CROP  P06 P06_c01.jpg scan_box=1233,360,1312,446 size=643x700
2026-12-01 15:16:16 UTC  CROP  P09 P09_c01.jpg scan_box=308,700,430,826 size=678x700
2026-12-01 15:16:16 UTC  CROP  P09 P09_c02.jpg scan_box=489,695,642,792 size=700x444
2026-12-01 15:16:16 UTC  CROP  P10 P10_c01.jpg scan_box=644,796,1098,911 size=700x177
2026-12-01 15:16:17 UTC  CROP  P10 P10_c02.jpg scan_box=892,963,1282,1074 size=700x199
2026-12-01 15:16:17 UTC  CROP  P10 P10_c03.jpg scan_box=925,1068,1282,1170 size=700x200
2026-12-01 15:16:17 UTC  CROP  P11 P11_c01.jpg scan_box=261,1233,371,1321 size=700x560
2026-12-01 15:16:17 UTC  CROP  P12 P12_c01.jpg scan_box=263,1360,398,1451 size=700x472
2026-12-01 15:16:17 UTC  CROP  P13 P13_c01.jpg scan_box=423,1273,684,1432 size=700x426
2026-12-01 15:16:17 UTC  CROP  P14 P14_c01.jpg scan_box=865,1232,1147,1378 size=700x362
2026-12-01 15:16:18 UTC  CROP  P16 P16_c01.jpg scan_box=568,1416,659,1502 size=700x662
2026-12-01 15:16:18 UTC  CROP  P17 P17_c01.jpg scan_box=704,1507,829,1593 size=700x482
2026-12-01 15:16:18 UTC  CROP  P18 P18_c01.jpg scan_box=1408,1434,1550,1539 size=700x518
2026-12-01 15:16:18 UTC  CROP  P20 P20_c01.jpg scan_box=865,1619,951,1693 size=700x602
2026-12-01 15:16:18 UTC  CROP  P22 P22_c01.jpg scan_box=666,1748,770,1826 size=700x525
2026-12-01 15:16:18 UTC  CROP  P23 P23_c01.jpg scan_box=274,1881,419,1992 size=700x536
2026-12-01 15:16:18 UTC  CROP  P25 P25_c01.jpg scan_box=1006,1920,1086,2015 size=589x700
2026-12-01 15:16:18 UTC  CROP  P28 P28_c01.jpg scan_box=1158,2033,1481,2111 size=700x169
2026-12-01 15:16:19 UTC  CROP  P29 P29_c01.jpg scan_box=589,2201,975,2335 size=700x243
2026-12-01 15:16:19 UTC  CROP  P29 P29_c02.jpg scan_box=1283,2127,1548,2196 size=700x182
2026-12-01 15:16:19 UTC  CROP  P29 P29_c03.jpg scan_box=1212,2192,1452,2279 size=700x254
2026-12-01 15:16:19 UTC  CROP  P29 P29_c04.jpg scan_box=1447,2184,1661,2281 size=700x317
2026-12-01 15:16:19 UTC  CROP  P29 P29_c05.jpg scan_box=1281,2268,1470,2329 size=700x226
2026-12-01 15:16:19 UTC  CROP  P30 P30_c01.jpg scan_box=87,0,905,470 size=700x402 on=page.jpg
2026-12-01 15:16:20 UTC  CROP  P30 P30_c02.jpg scan_box=15,187,331,586 size=554x700 on=page.jpg
2026-12-01 15:16:20 UTC  CROP  P31 P31_c01.jpg scan_box=0,1997,674,2360 size=700x377 on=page.jpg
2026-12-01 15:16:50 UTC  CROP  P30 P30_c03.jpg scan_box=10,8,396,584 size=469x700 on=G01
2026-12-01 15:16:50 UTC  CROP  P31 P31_c02.jpg scan_box=35,2131,655,2355 size=700x253 on=G04
2026-12-01 15:16:50 UTC  CROP  P31 P31_c03.jpg scan_box=630,1868,1098,2162 size=700x440 on=G04
2026-12-01 15:17:13 UTC  CROP  P30 P30_c04.jpg scan_box=138,53,396,276 size=700x605 on=G01
2026-12-01 15:17:14 UTC  CROP  P31 P31_c04.jpg scan_box=459,1967,1079,2243 size=700x312 on=G04
2026-12-01 15:17:14 UTC  CROP  P28 P28_c02.jpg scan_box=400,2222,531,2307 size=700x454
2026-12-01 15:17:14 UTC  CROP  P29 P29_c06.jpg scan_box=1360,2128,1593,2198 size=700x210
2026-12-01 15:17:41 UTC  READINGS  places=23 letters=36 seen_sha256=107501b02045e0c2a5ee4db03e9936ab1c53978d70616e133c80b3427b140401
2026-12-01 15:17:50 UTC  CROP  P10 P10_c04.jpg scan_box=1022,967,1125,1068 size=700x686
2026-12-01 15:17:51 UTC  CROP  P10 P10_c05.jpg scan_box=914,1075,990,1162 size=611x700
2026-12-01 15:17:51 UTC  CROP  P30 P30_c05.jpg scan_box=204,20,396,187 size=700x609 on=G01
2026-12-01 15:17:51 UTC  CROP  P30 P30_c06.jpg scan_box=93,242,346,499 size=689x700 on=G01
2026-12-01 15:19:03 UTC  APPLY  places=23 changed=5 page_sha256=a798c3eaf7c8a8ef34abb264a8cb28a77d19db833319a02b1fa019fd0b0660f1 answers_sha256=dd4f597f897041efb55783b9160966a72d5ee637db3f8039323fc36316c7009d unknown_commands=0
2026-12-01 15:19:04 UTC  DONE  all conditions hold
2026-12-01 15:37:00 UTC  DONE  all conditions hold
```
