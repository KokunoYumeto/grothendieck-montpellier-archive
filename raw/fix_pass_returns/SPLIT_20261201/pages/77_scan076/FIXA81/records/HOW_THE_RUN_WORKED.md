# How the run worked: FIXA81_77_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_076

Page: cote 77, scan 76. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 11 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:28:00 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=23
2026-12-01 15:28:18 UTC  CROP  P01 P01_c01.jpg scan_box=221,17,684,126 size=700x165
2026-12-01 15:28:18 UTC  CROP  P02 P02_c01.jpg scan_box=757,16,1102,121 size=700x213
2026-12-01 15:28:18 UTC  CROP  P02 P02_c02.jpg scan_box=1070,18,1536,129 size=700x167
2026-12-01 15:28:18 UTC  CROP  P04 P04_c01.jpg scan_box=467,155,803,270 size=700x240
2026-12-01 15:28:18 UTC  CROP  P04 P04_c02.jpg scan_box=814,159,956,262 size=700x508
2026-12-01 15:28:18 UTC  CROP  P06 P06_c01.jpg scan_box=1166,291,1291,368 size=700x431
2026-12-01 15:28:18 UTC  CROP  P07 P07_c01.jpg scan_box=202,419,412,517 size=700x327
2026-12-01 15:28:26 UTC  CROP  P09 P09_c01.jpg scan_box=557,499,782,649 size=700x467
2026-12-01 15:28:27 UTC  CROP  P09 P09_c02.jpg scan_box=824,499,916,585 size=700x654
2026-12-01 15:28:27 UTC  CROP  P09 P09_c03.jpg scan_box=1453,492,1601,604 size=700x530
2026-12-01 15:28:27 UTC  CROP  P10 P10_c01.jpg scan_box=763,677,871,755 size=700x506
2026-12-01 15:28:27 UTC  CROP  P11 P11_c01.jpg scan_box=1023,666,1328,762 size=700x220
2026-12-01 15:28:27 UTC  CROP  P12 P12_c01.jpg scan_box=769,794,1125,901 size=700x210
2026-12-01 15:28:27 UTC  CROP  P13 P13_c01.jpg scan_box=205,920,299,1025 size=627x700
2026-12-01 15:28:27 UTC  CROP  P14 P14_c01.jpg scan_box=687,946,1038,1074 size=700x255
2026-12-01 15:28:27 UTC  CROP  P14 P14_c02.jpg scan_box=1065,933,1588,1047 size=700x153
2026-12-01 15:28:36 UTC  CROP  P16 P16_c01.jpg scan_box=1212,1156,1543,1252 size=700x203
2026-12-01 15:28:36 UTC  CROP  P17 P17_c01.jpg scan_box=186,1303,364,1371 size=700x267
2026-12-01 15:28:36 UTC  CROP  P18 P18_c01.jpg scan_box=420,1243,672,1395 size=700x422
2026-12-01 15:28:36 UTC  CROP  P19 P19_c01.jpg scan_box=994,1239,1202,1314 size=700x252
2026-12-01 15:28:36 UTC  CROP  P20 P20_c01.jpg scan_box=520,1385,905,1486 size=700x184
2026-12-01 15:28:36 UTC  CROP  P20 P20_c02.jpg scan_box=805,1475,1086,1590 size=700x286
2026-12-01 15:28:37 UTC  CROP  P21 P21_c01.jpg scan_box=586,1695,862,1812 size=700x297
2026-12-01 15:28:37 UTC  CROP  P21 P21_c02.jpg scan_box=870,1672,1253,1796 size=700x227
2026-12-01 15:28:37 UTC  CROP  P22 P22_c01.jpg scan_box=669,1784,953,1881 size=700x239
2026-12-01 15:28:45 UTC  CROP  P23 P23_c01.jpg scan_box=786,1980,897,2045 size=700x410
2026-12-01 15:28:45 UTC  CROP  P24 P24_c01.jpg scan_box=955,1987,1045,2039 size=700x404
2026-12-01 15:28:45 UTC  CROP  P25 P25_c01.jpg scan_box=1450,1956,1533,2011 size=700x464
2026-12-01 15:28:45 UTC  CROP  P26 P26_c01.jpg scan_box=185,2015,699,2104 size=700x121
2026-12-01 15:28:45 UTC  CROP  P26 P26_c02.jpg scan_box=762,1997,1582,2077 size=700x68
2026-12-01 15:28:45 UTC  CROP  P27 P27_c01.jpg scan_box=546,2098,751,2218 size=700x410
2026-12-01 15:28:45 UTC  CROP  P27 P27_c02.jpg scan_box=806,2100,984,2192 size=700x362
2026-12-01 15:28:45 UTC  CROP  P20 P20_c03.jpg scan_box=894,1351,1189,1453 size=700x242
2026-12-01 15:29:10 UTC  CROP  P26 P26_c03.jpg scan_box=771,2013,892,2095 size=700x474
2026-12-01 15:29:10 UTC  CROP  P02 P02_c03.jpg scan_box=879,23,1094,123 size=700x326
2026-12-01 15:29:10 UTC  CROP  P04 P04_c03.jpg scan_box=590,155,803,263 size=700x355
2026-12-01 15:29:10 UTC  CROP  P14 P14_c03.jpg scan_box=823,955,929,1061 size=700x700
2026-12-01 15:29:10 UTC  CROP  P21 P21_c03.jpg scan_box=883,1676,1016,1766 size=700x474
2026-12-01 15:29:10 UTC  CROP  P20 P20_c04.jpg scan_box=830,1387,1086,1591 size=700x558
2026-12-01 15:29:42 UTC  READINGS  places=23 letters=41 seen_sha256=a24ee27ca96de4467f34adb5edefad0f20a7d57898bf6f720aecb606b773ee11
2026-12-01 15:30:22 UTC  CROP  P09 P09_c04.jpg scan_box=612,569,721,643 size=700x475
2026-12-01 15:30:22 UTC  CROP  P13 P13_c02.jpg scan_box=213,933,339,1042 size=700x606
2026-12-01 15:30:23 UTC  CROP  P04 P04_c04.jpg scan_box=466,159,601,280 size=700x627
2026-12-01 15:30:23 UTC  CROP  P01 P01_c02.jpg scan_box=230,50,694,134 size=700x127
2026-12-01 15:31:34 UTC  APPLY  places=23 changed=10 page_sha256=16746c6016f87e8ea69dbb164e3c0eeb0969fbdf7efd07d2fd46d24d00908f42 answers_sha256=6695b3d8ee5ba34e9b5290a5b82192c05f8eface2461ea7266531b44842bfeda unknown_commands=0
2026-12-01 15:32:04 UTC  DONE  all conditions hold
2026-12-01 15:44:44 UTC  DONE  all conditions hold
```
