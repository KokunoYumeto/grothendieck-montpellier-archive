# How the run worked: FIXA13_43_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA13_43_158

Page: cote 43, scan 158. Written by tools/done.py from out/progress.log, 2026-12-01 11:25:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:02:30 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=15
2026-12-01 11:03:06 UTC  CROP  P01 P01_c01.jpg scan_box=436,75,625,173 size=700x363
2026-12-01 11:03:07 UTC  CROP  P01 P01_c02.jpg scan_box=677,73,867,170 size=700x357
2026-12-01 11:03:07 UTC  CROP  P01 P01_c03.jpg scan_box=864,74,994,177 size=700x555
2026-12-01 11:03:08 UTC  CROP  P01 P01_c04.jpg scan_box=769,76,1029,187 size=700x299 on=page.jpg
2026-12-01 11:03:08 UTC  CROP  P01 P01_c05.jpg scan_box=822,176,939,455 size=294x700
2026-12-01 11:03:08 UTC  CROP  P02 P02_c01.jpg scan_box=300,346,472,448 size=700x415
2026-12-01 11:03:09 UTC  CROP  P03 P03_c01.jpg scan_box=1189,148,1506,487 size=655x700 on=page.jpg
2026-12-01 11:03:09 UTC  CROP  P04 P04_c01.jpg scan_box=610,418,691,506 size=644x700
2026-12-01 11:03:10 UTC  CROP  P04 P04_c02.jpg scan_box=413,608,727,720 size=700x250
2026-12-01 11:03:10 UTC  CROP  P04 P04_c03.jpg scan_box=416,799,705,932 size=700x322
2026-12-01 11:03:10 UTC  CROP  P04 P04_c04.jpg scan_box=421,1060,523,1171 size=643x700
2026-12-01 11:03:24 UTC  CROP  P05 P05_c01.jpg scan_box=878,533,1105,727 size=700x598 on=G02
2026-12-01 11:03:24 UTC  CROP  P05 P05_c02.jpg scan_box=1095,503,1177,729 size=254x700 on=G02
2026-12-01 11:03:25 UTC  CROP  P06 P06_c01.jpg scan_box=61,802,340,957 size=700x389
2026-12-01 11:03:25 UTC  CROP  P06 P06_c02.jpg scan_box=73,970,444,1054 size=700x158
2026-12-01 11:03:26 UTC  CROP  P07 P07_c01.jpg scan_box=904,1029,1246,1103 size=700x151
2026-12-01 11:03:26 UTC  CROP  P07 P07_c02.jpg scan_box=936,774,1187,1017 size=700x678 on=G03
2026-12-01 11:03:26 UTC  CROP  P08 P08_c01.jpg scan_box=1405,1006,1580,1087 size=700x324 on=G04
2026-12-01 11:03:27 UTC  CROP  P09 P09_c01.jpg scan_box=1303,1086,1570,1311 size=700x590 on=G04
2026-12-01 11:03:27 UTC  CROP  P10 P10_c01.jpg scan_box=310,1248,496,1318 size=700x263
2026-12-01 11:03:28 UTC  CROP  P11 P11_c01.jpg scan_box=777,1158,1195,1254 size=700x161 on=G04
2026-12-01 11:03:28 UTC  CROP  P12 P12_c01.jpg scan_box=700,1308,1053,1489 size=700x359
2026-12-01 11:03:29 UTC  CROP  P13 P13_c01.jpg scan_box=1190,1331,1438,1430 size=700x279
2026-12-01 11:05:39 UTC  CROP  P14 P14_c01.jpg scan_box=533,1494,960,1599 size=700x172 on=G05
2026-12-01 11:05:40 UTC  CROP  P14 P14_c02.jpg scan_box=949,1497,1540,1589 size=700x109 on=G05
2026-12-01 11:05:40 UTC  CROP  P14 P14_c03.jpg scan_box=888,1699,1407,1771 size=700x97
2026-12-01 11:05:41 UTC  CROP  P14 P14_c04.jpg scan_box=1141,1881,1223,1942 size=700x521
2026-12-01 11:05:41 UTC  CROP  P15 P15_c01.jpg scan_box=1103,1571,1351,1660 size=700x251
2026-12-01 11:05:42 UTC  CROP  P16 P16_c01.jpg scan_box=371,1687,543,1743 size=700x228
2026-12-01 11:05:53 UTC  CROP  P17 P17_c01.jpg scan_box=182,1829,352,1898 size=700x284
2026-12-01 11:05:54 UTC  CROP  P17 P17_c02.jpg scan_box=456,1817,626,1892 size=700x309
2026-12-01 11:05:54 UTC  CROP  P17 P17_c03.jpg scan_box=638,1818,722,1878 size=700x500
2026-12-01 11:05:54 UTC  CROP  P17 P17_c04.jpg scan_box=725,1848,973,2040 size=700x542
2026-12-01 11:05:55 UTC  CROP  P17 P17_c05.jpg scan_box=1005,1945,1305,2025 size=700x187
2026-12-01 11:05:55 UTC  CROP  P17 P17_c06.jpg scan_box=1300,1958,1611,2121 size=700x367
2026-12-01 11:05:56 UTC  CROP  P18 P18_c01.jpg scan_box=434,2020,563,2070 size=700x271
2026-12-01 11:06:18 UTC  CROP  P14 P14_c05.jpg scan_box=991,1768,1424,1880 size=700x181 on=G06
2026-12-01 11:06:19 UTC  CROP  P17 P17_c07.jpg scan_box=541,2048,1117,2147 size=700x120 on=page.jpg
2026-12-01 11:06:19 UTC  CROP  P17 P17_c08.jpg scan_box=1097,2044,1658,2144 size=700x125 on=page.jpg
2026-12-01 11:06:19 UTC  CROP  P17 P17_c09.jpg scan_box=259,1894,507,2025 size=700x370 on=G07
2026-12-01 11:06:51 UTC  READINGS  places=18 letters=35 seen_sha256=49152ce2a484883cef8f9af6bbb658ca291526da061818baae9a785c802e02e9
2026-12-01 11:07:17 UTC  CROP  P09 P09_c02.jpg scan_box=1308,1069,1513,1154 size=700x290 on=G04
2026-12-01 11:07:18 UTC  CROP  P10 P10_c02.jpg scan_box=899,1189,1192,1257 size=700x162 on=G04
2026-12-01 11:07:18 UTC  CROP  P11 P11_c02.jpg scan_box=320,1257,500,1308 size=700x198 on=G04
2026-12-01 11:07:19 UTC  CROP  P14 P14_c06.jpg scan_box=947,1582,1054,1705 size=609x700 on=G06
2026-12-01 11:07:19 UTC  CROP  P15 P15_c02.jpg scan_box=1240,1586,1317,1641 size=700x500
2026-12-01 11:07:19 UTC  CROP  P17 P17_c10.jpg scan_box=738,1835,962,1882 size=700x147
2026-12-01 11:07:20 UTC  CROP  P18 P18_c02.jpg scan_box=216,1762,298,1830 size=700x580
2026-12-01 11:07:40 UTC  CROP  P17 P17_c11.jpg scan_box=821,2076,924,2117 size=700x279
2026-12-01 11:07:41 UTC  CROP  P17 P17_c12.jpg scan_box=799,1983,1120,2051 size=700x148
2026-12-01 11:07:41 UTC  CROP  P04 P04_c05.jpg scan_box=426,823,693,930 size=700x281 on=G02
2026-12-01 11:07:42 UTC  CROP  P14 P14_c07.jpg scan_box=1416,1492,1546,1570 size=700x420 on=G05
2026-12-01 11:08:29 UTC  APPLY  places=18 changed=9 page_sha256=5cd26aa787362e47957cb50ec7721e4f0a0cc73aa9e7caeca56ba05cf8bbd3af answers_sha256=6fe2900b48cbf1891bc34b02e2b52b03983167d2da5f43d57fe2de0542b8e919 unknown_commands=0
2026-12-01 11:08:40 UTC  APPLY  places=18 changed=9 page_sha256=a6feacea329c18e5fed476fb4159c7a975e55dfbba87a4175ada741d71beeb74 answers_sha256=9e43ff550d2e49492bb891516e6807cc39af617fb52c9b8f2816bdb86c6e2fa2 unknown_commands=0
2026-12-01 11:08:59 UTC  DONE  all conditions hold
2026-12-01 11:25:41 UTC  DONE  all conditions hold
```
