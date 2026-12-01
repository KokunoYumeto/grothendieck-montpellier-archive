# How the run worked: MT34A_34_119

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run MT34A_34_119

Page: cote 34, scan 119. Written by tools/done.py from out/progress.log, 2026-12-01 14:48:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 10 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 14:31:45 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=26
2026-12-01 14:32:16 UTC  CROP  P05 P05_c01.jpg scan_box=630,112,774,190 size=700x379
2026-12-01 14:32:17 UTC  CROP  P06 P06_c01.jpg scan_box=605,261,806,348 size=700x303
2026-12-01 14:32:18 UTC  CROP  P06 P06_c02.jpg scan_box=803,237,972,340 size=700x427
2026-12-01 14:32:19 UTC  CROP  P08 P08_c01.jpg scan_box=573,421,662,506 size=700x669
2026-12-01 14:32:19 UTC  CROP  P09 P09_c01.jpg scan_box=614,509,744,605 size=700x517
2026-12-01 14:32:20 UTC  CROP  P09 P09_c02.jpg scan_box=767,497,1040,608 size=700x285
2026-12-01 14:32:21 UTC  CROP  P10 P10_c01.jpg scan_box=973,619,1111,688 size=700x350
2026-12-01 14:32:22 UTC  CROP  P12 P12_c01.jpg scan_box=1402,595,1643,670 size=700x218
2026-12-01 14:32:22 UTC  CROP  P14 P14_c01.jpg scan_box=428,740,565,793 size=700x271
2026-12-01 14:32:23 UTC  CROP  P15 P15_c01.jpg scan_box=709,725,1072,793 size=700x131
2026-12-01 14:32:23 UTC  CROP  P16 P16_c01.jpg scan_box=286,799,597,852 size=700x119
2026-12-01 14:32:24 UTC  CROP  P17 P17_c01.jpg scan_box=587,816,778,901 size=700x312
2026-12-01 14:32:25 UTC  CROP  P18 P18_c01.jpg scan_box=1370,792,1563,859 size=700x243
2026-12-01 14:32:25 UTC  CROP  P19 P19_c01.jpg scan_box=256,863,485,917 size=700x165
2026-12-01 14:32:26 UTC  CROP  P19 P19_c02.jpg scan_box=517,848,729,912 size=700x211
2026-12-01 14:32:27 UTC  CROP  P20 P20_c01.jpg scan_box=565,884,830,979 size=700x251
2026-12-01 14:32:27 UTC  CROP  P20 P20_c02.jpg scan_box=898,870,1328,990 size=700x195
2026-12-01 14:32:46 UTC  CROP  P21 P21_c01.jpg scan_box=240,969,698,1052 size=700x127
2026-12-01 14:32:47 UTC  CROP  P21 P21_c02.jpg scan_box=682,949,1118,1034 size=700x136
2026-12-01 14:32:48 UTC  CROP  P21 P21_c03.jpg scan_box=1078,942,1600,1029 size=700x117
2026-12-01 14:32:49 UTC  CROP  P21 P21_c04.jpg scan_box=245,1016,703,1074 size=700x89
2026-12-01 14:32:50 UTC  CROP  P22 P22_c01.jpg scan_box=722,1023,1191,1098 size=700x112
2026-12-01 14:32:51 UTC  CROP  P22 P22_c02.jpg scan_box=1171,1014,1563,1080 size=700x118
2026-12-01 14:32:51 UTC  CROP  P23 P23_c01.jpg scan_box=517,1120,744,1201 size=700x250
2026-12-01 14:32:52 UTC  CROP  P24 P24_c01.jpg scan_box=268,1191,575,1307 size=700x264
2026-12-01 14:32:53 UTC  CROP  P24 P24_c02.jpg scan_box=547,1175,770,1282 size=700x336
2026-12-01 14:32:54 UTC  CROP  P25 P25_c01.jpg scan_box=265,1283,636,1358 size=700x142
2026-12-01 14:32:54 UTC  CROP  P25 P25_c02.jpg scan_box=636,1263,1094,1338 size=700x115
2026-12-01 14:32:55 UTC  CROP  P26 P26_c01.jpg scan_box=549,1318,758,1394 size=700x255
2026-12-01 14:32:56 UTC  CROP  P26 P26_c02.jpg scan_box=822,1290,1255,1384 size=700x152
2026-12-01 14:32:56 UTC  CROP  P27 P27_c01.jpg scan_box=715,1396,1043,1479 size=700x177
2026-12-01 14:32:57 UTC  CROP  P28 P28_c01.jpg scan_box=264,1494,438,1566 size=700x290
2026-12-01 14:32:58 UTC  CROP  P29 P29_c01.jpg scan_box=448,1473,534,1549 size=700x619
2026-12-01 14:32:58 UTC  CROP  P30 P30_c01.jpg scan_box=1370,1433,1658,1537 size=700x253
2026-12-01 14:33:17 UTC  CROP  P32 P32_c01.jpg scan_box=279,1692,563,1791 size=700x244
2026-12-01 14:33:17 UTC  CROP  P32 P32_c02.jpg scan_box=565,1683,859,1773 size=700x214
2026-12-01 14:33:18 UTC  CROP  P33 P33_c01.jpg scan_box=291,1876,536,1974 size=700x280
2026-12-01 14:33:19 UTC  CROP  P36 P36_c01.jpg scan_box=458,2030,739,2115 size=700x212
2026-12-01 14:33:19 UTC  CROP  P36 P36_c02.jpg scan_box=736,2022,977,2105 size=700x241
2026-12-01 14:33:20 UTC  CROP  P36 P36_c03.jpg scan_box=1003,2019,1241,2100 size=700x238
2026-12-01 14:33:21 UTC  CROP  P36 P36_c04.jpg scan_box=1240,2015,1494,2098 size=700x229
2026-12-01 14:34:03 UTC  READINGS  places=26 letters=52 seen_sha256=c60d57b345fe69476fe7c58a057e3ce3e9517dbee30d747f5be85f5ced4ae3a0
2026-12-01 14:34:38 UTC  CROP  P20 P20_c03.jpg scan_box=227,906,385,988 size=700x363
2026-12-01 14:34:39 UTC  CROP  P21 P21_c05.jpg scan_box=236,1019,665,1067 size=700x78
2026-12-01 14:34:40 UTC  CROP  P23 P23_c02.jpg scan_box=1005,1098,1239,1171 size=700x218
2026-12-01 14:34:40 UTC  CROP  P24 P24_c03.jpg scan_box=398,1197,538,1299 size=700x510
2026-12-01 14:34:41 UTC  CROP  P26 P26_c03.jpg scan_box=902,1290,1036,1370 size=700x418
2026-12-01 14:34:42 UTC  CROP  P27 P27_c02.jpg scan_box=818,1395,897,1474 size=700x700
2026-12-01 14:34:43 UTC  CROP  P28 P28_c02.jpg scan_box=271,1500,391,1556 size=700x327
2026-12-01 14:34:43 UTC  CROP  P30 P30_c02.jpg scan_box=1493,1465,1658,1528 size=700x267
2026-12-01 14:34:44 UTC  CROP  P32 P32_c03.jpg scan_box=377,1705,470,1771 size=700x497
2026-12-01 14:34:45 UTC  CROP  P36 P36_c05.jpg scan_box=466,2041,610,2106 size=700x316
2026-12-01 14:36:45 UTC  APPLY  places=26 changed=13 page_sha256=41d4f8527d7e171291d0488e886f6a85f64853694290d4f4b086a845220223bb answers_sha256=3ffb13a01c4f46b549df1957010688e69927a00d7caa91fe5850260671183077 unknown_commands=0
2026-12-01 14:36:46 UTC  DONE  all conditions hold
2026-12-01 14:47:53 UTC  READINGS  places=26 letters=52 seen_sha256=f497c39cccd6680e5d7e33745519642fdd614f6c7fbe52679782bc1ce861635e
2026-12-01 14:47:53 UTC  APPLY  places=26 changed=13 page_sha256=41d4f8527d7e171291d0488e886f6a85f64853694290d4f4b086a845220223bb answers_sha256=19a97021e970f4269994b611fef6000940eddf117dbc76c10e43860af7e9192f unknown_commands=0
2026-12-01 14:47:53 UTC  DONE  all conditions hold
2026-12-01 14:48:08 UTC  DONE  all conditions hold
```
