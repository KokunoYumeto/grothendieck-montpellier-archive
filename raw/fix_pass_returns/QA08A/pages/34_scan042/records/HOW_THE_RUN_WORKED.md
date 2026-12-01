# How the run worked: QA08A_34_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA08A_34_042

Page: cote 34, scan 42. Written by tools/done.py from out/progress.log, 2026-12-01 13:02:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 35 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

35 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 22 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 12:10:12 UTC  PLACES  places=35 pictures=7 his=0 placed_by_map=0
2026-12-01 12:11:12 UTC  CROP  P01 P01_c01.jpg scan_box=239,77,729,139 size=700x89
2026-12-01 12:11:12 UTC  CROP  P02 P02_c01.jpg scan_box=467,150,723,232 size=700x224
2026-12-01 12:11:13 UTC  CROP  P02 P02_c02.jpg scan_box=786,144,1069,220 size=700x188
2026-12-01 12:11:13 UTC  CROP  P02 P02_c03.jpg scan_box=1160,148,1413,225 size=700x213
2026-12-01 12:11:14 UTC  CROP  P04 P04_c01.jpg scan_box=603,305,857,375 size=700x193
2026-12-01 12:11:14 UTC  CROP  P04 P04_c02.jpg scan_box=858,286,1171,371 size=700x190
2026-12-01 12:11:15 UTC  CROP  P04 P04_c03.jpg scan_box=1166,264,1278,370 size=700x662
2026-12-01 12:11:16 UTC  CROP  P07 P07_c01.jpg scan_box=264,520,551,593 size=700x178
2026-12-01 12:11:16 UTC  CROP  P08 P08_c01.jpg scan_box=1166,0,1676,118 size=700x162 on=page.jpg
2026-12-01 12:11:17 UTC  CROP  P09 P09_c01.jpg scan_box=1518,656,1628,754 size=700x624 on=G02
2026-12-01 12:11:17 UTC  CROP  P10 P10_c01.jpg scan_box=359,896,474,964 size=700x414
2026-12-01 12:11:18 UTC  CROP  P11 P11_c01.jpg scan_box=599,894,989,967 size=700x131
2026-12-01 12:11:18 UTC  CROP  P14 P14_c01.jpg scan_box=1095,1043,1214,1120 size=700x453
2026-12-01 12:11:19 UTC  CROP  P16 P16_c01.jpg scan_box=681,1123,876,1193 size=700x251
2026-12-01 12:11:20 UTC  CROP  P19 P19_c01.jpg scan_box=541,1206,633,1282 size=700x578
2026-12-01 12:11:20 UTC  CROP  P20 P20_c01.jpg scan_box=1418,1196,1521,1268 size=700x489
2026-12-01 12:11:21 UTC  CROP  P22 P22_c01.jpg scan_box=1424,1353,1615,1426 size=700x268
2026-12-01 12:11:21 UTC  CROP  P26 P26_c01.jpg scan_box=1126,1519,1243,1614 size=700x568
2026-12-01 12:11:22 UTC  CROP  P27 P27_c01.jpg scan_box=257,1615,371,1697 size=700x504
2026-12-01 12:11:22 UTC  CROP  P29 P29_c01.jpg scan_box=624,1884,802,1972 size=700x346
2026-12-01 12:11:23 UTC  CROP  P32 P32_c01.jpg scan_box=260,2041,468,2110 size=700x232
2026-12-01 12:11:23 UTC  CROP  P33 P33_c01.jpg scan_box=501,2038,749,2109 size=700x200
2026-12-01 12:14:02 UTC  CROP  P08 P08_c02.jpg scan_box=1111,520,1628,590 size=700x95
2026-12-01 12:14:02 UTC  CROP  P24 P24_c01.jpg scan_box=271,1525,469,1597 size=700x255
2026-12-01 12:14:03 UTC  CROP  P25 P25_c01.jpg scan_box=607,1507,809,1578 size=700x246
2026-12-01 12:14:03 UTC  CROP  P29 P29_c02.jpg scan_box=263,1898,477,1979 size=700x265
2026-12-01 12:14:04 UTC  CROP  P30 P30_c01.jpg scan_box=832,1889,1149,1951 size=700x137
2026-12-01 12:14:04 UTC  CROP  P05 P05_c01.jpg scan_box=621,358,1147,434 size=700x101
2026-12-01 12:14:05 UTC  CROP  P34 P34_c01.jpg scan_box=1244,2017,1633,2105 size=700x158
2026-12-01 12:14:24 UTC  CROP  P03 P03_c01.jpg scan_box=475,233,1030,307 size=700x93
2026-12-01 12:14:24 UTC  CROP  P04 P04_c04.jpg scan_box=1062,258,1225,319 size=700x262
2026-12-01 12:14:25 UTC  CROP  P05 P05_c02.jpg scan_box=1134,347,1568,414 size=700x108
2026-12-01 12:15:05 UTC  READINGS  places=35 letters=62 seen_sha256=09a84a9561b7a2b141902e03f28e8ea01ebf89333b43e07e37455db3c6402cc8
2026-12-01 12:15:14 UTC  CROP  P02 P02_c04.jpg scan_box=588,151,781,232 size=700x294
2026-12-01 12:15:15 UTC  CROP  P33 P33_c02.jpg scan_box=592,2062,743,2108 size=700x213
2026-12-01 12:15:15 UTC  CROP  P24 P24_c02.jpg scan_box=1201,1429,1540,1518 size=700x184
2026-12-01 12:15:16 UTC  CROP  P31 P31_c01.jpg scan_box=262,1969,536,2049 size=700x204
2026-12-01 12:16:16 UTC  APPLY  places=35 changed=12 page_sha256=79dd36e1a473927ddf9f0f517e4886e8c46e61919c829b1dde69ab3d0c72c71f answers_sha256=ac3499e2f3fd9ed6b7a1e3cd774594bd97b2376bde10221088f9ec59116bb4cd unknown_commands=0
2026-12-01 12:16:42 UTC  APPLY  places=35 changed=11 page_sha256=078f2cd6bc6442c3d24781de19a68cb402401d1c253935d01e5871e1b421154e answers_sha256=154c7c3921e25247240b995003d1936c7df44007964dc0ae3b8b36889cf6fa89 unknown_commands=0
2026-12-01 12:16:44 UTC  DONE  all conditions hold
2026-12-01 13:02:58 UTC  DONE  all conditions hold
```
