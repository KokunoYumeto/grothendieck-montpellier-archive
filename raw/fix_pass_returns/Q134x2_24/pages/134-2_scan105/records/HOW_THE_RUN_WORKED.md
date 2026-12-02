# How the run worked: Q134x2_24_134-2_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_24_134-2_105

Page: cote 134-2, scan 105. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 55 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 59 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

55 places listed.

| by choice | places |
|---|---|
| a letter | 42 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 15 |
| PAGE | 5 |
| PLAIN | 7 |
| SKELETON | 2 |
| STROKE | 26 |

| confidence | places |
|---|---|
| high | 44 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 44 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:21:30 UTC  PLACES  places=55 pictures=8 his=0 placed_by_map=55
2026-12-02 09:24:05 UTC  CROP  P01 P01_c01.jpg scan_box=443,222,496,276 size=687x700
2026-12-02 09:24:05 UTC  CROP  P02 P02_c01.jpg scan_box=500,204,699,290 size=700x303
2026-12-02 09:24:05 UTC  CROP  P03 P03_c01.jpg scan_box=765,222,871,291 size=700x456
2026-12-02 09:24:05 UTC  CROP  P04 P04_c01.jpg scan_box=945,273,1011,339 size=700x700
2026-12-02 09:24:05 UTC  CROP  P05 P05_c01.jpg scan_box=201,323,254,392 size=538x700
2026-12-02 09:24:06 UTC  CROP  P06 P06_c01.jpg scan_box=332,324,394,393 size=629x700
2026-12-02 09:24:06 UTC  CROP  P07 P07_c01.jpg scan_box=918,325,1115,400 size=700x266
2026-12-02 09:24:06 UTC  CROP  P08 P08_c01.jpg scan_box=1314,321,1515,402 size=700x282
2026-12-02 09:24:06 UTC  CROP  P09 P09_c01.jpg scan_box=949,380,1105,453 size=700x328
2026-12-02 09:24:06 UTC  CROP  P10 P10_c01.jpg scan_box=1182,386,1279,454 size=700x491
2026-12-02 09:24:06 UTC  CROP  P11 P11_c01.jpg scan_box=594,438,911,506 size=700x150
2026-12-02 09:24:07 UTC  CROP  P12 P12_c01.jpg scan_box=292,488,396,555 size=700x451
2026-12-02 09:24:07 UTC  CROP  P13 P13_c01.jpg scan_box=1256,486,1358,562 size=700x522
2026-12-02 09:24:07 UTC  CROP  P14 P14_c01.jpg scan_box=1395,488,1496,562 size=700x513
2026-12-02 09:24:07 UTC  CROP  P15 P15_c01.jpg scan_box=385,542,490,609 size=700x447
2026-12-02 09:24:07 UTC  CROP  P16 P16_c01.jpg scan_box=745,544,846,610 size=700x457
2026-12-02 09:24:07 UTC  CROP  P17 P17_c01.jpg scan_box=922,544,1001,613 size=700x611
2026-12-02 09:24:08 UTC  CROP  P18 P18_c01.jpg scan_box=1370,547,1433,605 size=700x644
2026-12-02 09:24:08 UTC  CROP  P19 P19_c01.jpg scan_box=1510,547,1582,615 size=700x661
2026-12-02 09:24:08 UTC  CROP  P20 P20_c01.jpg scan_box=768,599,871,655 size=700x381
2026-12-02 09:24:08 UTC  CROP  P21 P21_c01.jpg scan_box=1350,601,1424,665 size=700x605
2026-12-02 09:25:08 UTC  CROP  P22 P22_c01.jpg scan_box=1216,646,1606,721 size=700x135
2026-12-02 09:25:08 UTC  CROP  P23 P23_c01.jpg scan_box=383,698,567,769 size=700x270
2026-12-02 09:25:08 UTC  CROP  P24 P24_c01.jpg scan_box=715,705,811,756 size=700x372
2026-12-02 09:25:08 UTC  CROP  P25 P25_c01.jpg scan_box=580,744,813,822 size=700x234
2026-12-02 09:25:09 UTC  CROP  P25 P25_c02.jpg scan_box=882,746,1088,824 size=700x265
2026-12-02 09:25:09 UTC  CROP  P26 P26_c01.jpg scan_box=1484,808,1559,879 size=700x663
2026-12-02 09:25:09 UTC  CROP  P27 P27_c01.jpg scan_box=608,840,683,923 size=633x700
2026-12-02 09:25:09 UTC  CROP  P28 P28_c01.jpg scan_box=728,839,1101,928 size=700x167
2026-12-02 09:25:09 UTC  CROP  P29 P29_c01.jpg scan_box=1142,838,1437,927 size=700x211
2026-12-02 09:25:10 UTC  CROP  P30 P30_c01.jpg scan_box=177,880,641,965 size=700x128
2026-12-02 09:25:10 UTC  CROP  P31 P31_c01.jpg scan_box=898,1009,955,1115 size=376x700
2026-12-02 09:25:10 UTC  CROP  P32 P32_c01.jpg scan_box=578,1072,727,1136 size=700x301
2026-12-02 09:25:10 UTC  CROP  P33 P33_c01.jpg scan_box=606,1118,757,1201 size=700x385
2026-12-02 09:25:10 UTC  CROP  P33 P33_c02.jpg scan_box=755,1117,1153,1227 size=700x193
2026-12-02 09:25:10 UTC  CROP  P34 P34_c01.jpg scan_box=788,1201,849,1255 size=700x620
2026-12-02 09:25:10 UTC  CROP  P35 P35_c01.jpg scan_box=461,1249,519,1319 size=580x700
2026-12-02 09:25:11 UTC  CROP  P36 P36_c01.jpg scan_box=600,1249,664,1320 size=631x700
2026-12-02 09:25:11 UTC  CROP  P37 P37_c01.jpg scan_box=749,1251,864,1336 size=700x517
2026-12-02 09:25:11 UTC  CROP  P38 P38_c01.jpg scan_box=849,1296,943,1340 size=700x328
2026-12-02 09:25:11 UTC  CROP  P39 P39_c01.jpg scan_box=1025,1258,1241,1311 size=700x172
2026-12-02 09:26:59 UTC  CROP  P40 P40_c01.jpg scan_box=1024,1317,1239,1379 size=700x202
2026-12-02 09:26:59 UTC  CROP  P41 P41_c01.jpg scan_box=1371,1324,1444,1392 size=700x652
2026-12-02 09:27:00 UTC  CROP  P42 P42_c01.jpg scan_box=361,1372,463,1438 size=700x453
2026-12-02 09:27:00 UTC  CROP  P43 P43_c01.jpg scan_box=610,1433,697,1516 size=700x668
2026-12-02 09:27:00 UTC  CROP  P44 P44_c01.jpg scan_box=712,1433,1046,1486 size=700x111
2026-12-02 09:27:00 UTC  CROP  P45 P45_c01.jpg scan_box=458,1509,514,1585 size=516x700
2026-12-02 09:27:00 UTC  CROP  P46 P46_c01.jpg scan_box=1248,1508,1345,1587 size=700x570
2026-12-02 09:27:00 UTC  CROP  P47 P47_c01.jpg scan_box=322,1619,421,1690 size=700x502
2026-12-02 09:27:00 UTC  CROP  P48 P48_c01.jpg scan_box=472,1619,540,1686 size=700x690
2026-12-02 09:27:01 UTC  CROP  P49 P49_c01.jpg scan_box=439,1795,507,1868 size=652x700
2026-12-02 09:27:01 UTC  CROP  P50 P50_c01.jpg scan_box=448,1965,853,2079 size=700x197
2026-12-02 09:27:01 UTC  CROP  P51 P51_c01.jpg scan_box=286,2049,523,2116 size=700x198
2026-12-02 09:27:01 UTC  CROP  P52 P52_c01.jpg scan_box=689,2222,834,2283 size=700x294
2026-12-02 09:27:01 UTC  CROP  P53 P53_c01.jpg scan_box=1046,2223,1188,2286 size=700x311
2026-12-02 09:27:01 UTC  CROP  P54 P54_c01.jpg scan_box=702,2271,799,2335 size=700x462
2026-12-02 09:27:02 UTC  CROP  P55 P55_c01.jpg scan_box=180,2327,662,2373 size=700x67
2026-12-02 09:27:02 UTC  CROP  P55 P55_c02.jpg scan_box=641,2327,1168,2373 size=700x61
2026-12-02 09:27:02 UTC  CROP  P55 P55_c03.jpg scan_box=1150,2327,1627,2373 size=700x68
2026-12-02 09:29:55 UTC  READINGS  places=55 letters=110 seen_sha256=551d4c51265388f6e4ab87282862c6d47e2da91cb43105f3272cfecba8a43bd0
2026-12-02 09:31:03 UTC  CROP  P11 P11_c02.jpg scan_box=194,441,257,492 size=700x567
2026-12-02 09:35:17 UTC  CROP  X02 X02_c01.jpg scan_box=1514,653,1580,705 size=700x552 on=G03
2026-12-02 09:39:16 UTC  APPLY  places=55 changed=13 page_sha256=9f2d19d97acdb5b7cfe2a3d93efe557b62e9607c521248e1f35f1818964424a8 answers_sha256=1df03b951ceca2558f9bcda2d6dc12579ed4ded69a054a9abbd8a60836fdfefe unknown_commands=0
2026-12-02 09:39:16 UTC  DONE  all conditions hold
2026-12-02 09:40:50 UTC  DONE  all conditions hold
```
