# How the run worked: FIXA15_43_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_181

Page: cote 43, scan 181. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 23 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:45:59 UTC  PLACES  places=36 pictures=6 his=0 placed_by_map=34
2026-12-01 10:46:23 UTC  CROP  P01 P01_c01.jpg scan_box=660,90,763,149 size=700x401
2026-12-01 10:46:23 UTC  CROP  P02 P02_c01.jpg scan_box=577,188,817,306 size=700x344
2026-12-01 10:46:23 UTC  CROP  P02 P02_c02.jpg scan_box=824,179,1107,282 size=700x255
2026-12-01 10:46:23 UTC  CROP  P03 P03_c01.jpg scan_box=505,373,583,443 size=700x628
2026-12-01 10:46:23 UTC  CROP  P04 P04_c01.jpg scan_box=1170,372,1355,445 size=700x276
2026-12-01 10:46:31 UTC  CROP  P06 P06_c01.jpg scan_box=868,455,937,526 size=680x700
2026-12-01 10:46:31 UTC  CROP  P07 P07_c01.jpg scan_box=1052,463,1145,518 size=700x414
2026-12-01 10:46:31 UTC  CROP  P09 P09_c01.jpg scan_box=562,644,647,705 size=700x502
2026-12-01 10:46:32 UTC  CROP  P10 P10_c01.jpg scan_box=1284,598,1387,645 size=700x319
2026-12-01 10:46:32 UTC  CROP  P14 P14_c01.jpg scan_box=1287,964,1595,1031 size=700x152
2026-12-01 10:46:32 UTC  CROP  P15 P15_c01.jpg scan_box=675,1145,882,1221 size=700x257
2026-12-01 10:46:43 UTC  CROP  P17 P17_c01.jpg scan_box=631,1248,729,1320 size=700x514
2026-12-01 10:46:43 UTC  CROP  P19 P19_c01.jpg scan_box=631,1366,789,1428 size=700x275
2026-12-01 10:46:43 UTC  CROP  P21 P21_c01.jpg scan_box=509,1465,603,1530 size=700x484
2026-12-01 10:46:43 UTC  CROP  P22 P22_c01.jpg scan_box=928,1485,1014,1530 size=700x366
2026-12-01 10:46:43 UTC  CROP  P24 P24_c01.jpg scan_box=1497,1475,1592,1558 size=700x612
2026-12-01 10:46:43 UTC  CROP  P26 P26_c01.jpg scan_box=714,1662,782,1722 size=700x618
2026-12-01 10:46:50 UTC  CROP  P31 P31_c01.jpg scan_box=1232,1848,1328,1916 size=700x496
2026-12-01 10:46:50 UTC  CROP  P32 P32_c01.jpg scan_box=1337,1844,1518,1911 size=700x259
2026-12-01 10:46:50 UTC  CROP  P34 P34_c01.jpg scan_box=323,1996,514,2125 size=700x473
2026-12-01 10:46:51 UTC  CROP  P35 P35_c01.jpg scan_box=65,880,126,999 size=359x700 on=G03
2026-12-01 10:46:51 UTC  CROP  P36 P36_c01.jpg scan_box=148,858,235,1048 size=321x700 on=G03
2026-12-01 10:47:02 UTC  CROP  P16 P16_c01.jpg scan_box=1281,1154,1552,1227 size=700x189
2026-12-01 10:47:02 UTC  CROP  P25 P25_c01.jpg scan_box=1360,1574,1616,1670 size=700x262
2026-12-01 10:47:02 UTC  CROP  P28 P28_c01.jpg scan_box=1149,1731,1338,1841 size=700x407
2026-12-01 10:47:02 UTC  CROP  P30 P30_c01.jpg scan_box=652,1825,752,1902 size=700x539
2026-12-01 10:47:02 UTC  CROP  P08 P08_c01.jpg scan_box=482,548,660,617 size=700x271
2026-12-01 10:47:02 UTC  CROP  P13 P13_c01.jpg scan_box=1316,885,1420,968 size=700x559
2026-12-01 10:47:47 UTC  READINGS  places=36 letters=63 seen_sha256=e3fc508d843e76c6e8803c3e0c6cd38622cf883f9f43c0a3956a45a2d9d81a13
2026-12-01 10:48:17 UTC  CROP  P14 P14_c02.jpg scan_box=1112,966,1606,1050 size=700x119
2026-12-01 10:48:17 UTC  CROP  P02 P02_c03.jpg scan_box=427,180,566,283 size=700x519
2026-12-01 10:48:17 UTC  CROP  P10 P10_c02.jpg scan_box=902,599,1608,698 size=700x98
2026-12-01 10:48:17 UTC  CROP  P07 P07_c02.jpg scan_box=1058,460,1147,525 size=700x511
2026-12-01 10:48:17 UTC  CROP  P29 P29_c01.jpg scan_box=463,1843,567,1889 size=700x310
2026-12-01 10:48:18 UTC  CROP  P33 P33_c01.jpg scan_box=520,1920,595,1968 size=700x448
2026-12-01 10:49:37 UTC  APPLY  places=36 changed=12 page_sha256=c4e322964fdbe26ac4fe4e2654c542a265bfcaa351e0a8639ece5ec7655fe8f0 answers_sha256=0bd95244f0ea7ffb8520b6044eeeb10a19abf44c0f5c84f516c04d0de7ada257 unknown_commands=0
2026-12-01 10:49:48 UTC  CROP  P34 P34_c02.jpg scan_box=1114,1927,1515,2009 size=700x143
2026-12-01 10:49:48 UTC  CROP  P34 P34_c03.jpg scan_box=322,1996,515,2128 size=700x479
2026-12-01 10:49:59 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
