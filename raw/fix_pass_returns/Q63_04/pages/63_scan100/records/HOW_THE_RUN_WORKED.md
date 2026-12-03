# How the run worked: Q63_04_63_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q63_04_63_100

Page: cote 63, scan 100. Written by tools/done.py from out/progress.log, 2026-12-03 09:02:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 39 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 14 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 22 |
| low | 8 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 27 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:35:28 UTC  PLACES  places=38 pictures=5 his=0 placed_by_map=65
2026-12-03 08:37:55 UTC  CROP  P01 P01_c01.jpg scan_box=370,18,873,102 size=700x117
2026-12-03 08:37:56 UTC  CROP  P03 P03_c01.jpg scan_box=600,50,716,111 size=700x368
2026-12-03 08:37:56 UTC  CROP  P04 P04_c01.jpg scan_box=842,72,1031,127 size=700x204
2026-12-03 08:37:56 UTC  CROP  P05 P05_c01.jpg scan_box=1191,32,1510,126 size=700x206
2026-12-03 08:37:56 UTC  CROP  P12 P12_c01.jpg scan_box=396,241,562,308 size=700x283
2026-12-03 08:37:56 UTC  CROP  P18 P18_c01.jpg scan_box=830,310,934,386 size=700x512
2026-12-03 08:37:56 UTC  CROP  P19 P19_c01.jpg scan_box=1244,325,1454,388 size=700x210
2026-12-03 08:37:56 UTC  CROP  P20 P20_c01.jpg scan_box=424,406,670,476 size=700x199
2026-12-03 08:37:57 UTC  CROP  P23 P23_c01.jpg scan_box=255,451,494,550 size=700x290
2026-12-03 08:37:57 UTC  CROP  P25 P25_c01.jpg scan_box=753,465,898,540 size=700x362
2026-12-03 08:37:57 UTC  CROP  P26 P26_c01.jpg scan_box=956,456,1538,527 size=700x85
2026-12-03 08:37:57 UTC  CROP  P27 P27_c01.jpg scan_box=1366,504,1438,552 size=700x467
2026-12-03 08:37:57 UTC  CROP  P30 P30_c01.jpg scan_box=532,583,654,633 size=700x287
2026-12-03 08:37:57 UTC  CROP  P31 P31_c01.jpg scan_box=841,562,1278,630 size=700x109
2026-12-03 08:37:58 UTC  CROP  P32 P32_c01.jpg scan_box=1175,545,1660,628 size=700x120
2026-12-03 08:37:58 UTC  CROP  P34 P34_c01.jpg scan_box=1370,595,1646,681 size=700x218
2026-12-03 08:37:58 UTC  CROP  P35 P35_c01.jpg scan_box=968,661,1101,727 size=700x347
2026-12-03 08:37:58 UTC  CROP  P36 P36_c01.jpg scan_box=1113,636,1326,730 size=700x309
2026-12-03 08:37:58 UTC  CROP  P37 P37_c01.jpg scan_box=603,740,799,809 size=700x246
2026-12-03 08:37:58 UTC  CROP  P39 P39_c01.jpg scan_box=743,855,950,928 size=700x247
2026-12-03 08:37:58 UTC  CROP  P41 P41_c01.jpg scan_box=1312,826,1646,911 size=700x178
2026-12-03 08:37:59 UTC  CROP  P42 P42_c01.jpg scan_box=1166,887,1300,950 size=700x329
2026-12-03 08:37:59 UTC  CROP  P43 P43_c01.jpg scan_box=1355,892,1513,947 size=700x244
2026-12-03 08:37:59 UTC  CROP  P44 P44_c01.jpg scan_box=753,918,1477,978 size=700x58
2026-12-03 08:37:59 UTC  CROP  P45 P45_c01.jpg scan_box=902,945,1183,1008 size=700x157
2026-12-03 08:37:59 UTC  CROP  P46 P46_c01.jpg scan_box=742,1183,1090,1276 size=700x187
2026-12-03 08:37:59 UTC  CROP  P50 P50_c01.jpg scan_box=1429,1346,1663,1429 size=700x248
2026-12-03 08:38:00 UTC  CROP  P54 P54_c01.jpg scan_box=796,1521,892,1583 size=700x452
2026-12-03 08:38:00 UTC  CROP  P56 P56_c01.jpg scan_box=289,1633,413,1706 size=700x412
2026-12-03 08:38:00 UTC  CROP  P57 P57_c01.jpg scan_box=794,1579,956,1661 size=700x354
2026-12-03 08:38:00 UTC  CROP  P59 P59_c01.jpg scan_box=285,1664,670,1764 size=700x182
2026-12-03 08:38:00 UTC  CROP  P61 P61_c01.jpg scan_box=1313,1618,1502,1699 size=700x300
2026-12-03 08:38:01 UTC  CROP  P62 P62_c01.jpg scan_box=396,1714,983,1828 size=700x136
2026-12-03 08:38:01 UTC  CROP  P63 P63_c01.jpg scan_box=630,1770,748,1865 size=700x564
2026-12-03 08:38:01 UTC  CROP  P64 P64_c01.jpg scan_box=1034,1709,1317,1788 size=700x195
2026-12-03 08:38:01 UTC  CROP  P65 P65_c01.jpg scan_box=1410,1704,1514,1778 size=700x498
2026-12-03 08:38:01 UTC  CROP  P66 P66_c01.jpg scan_box=30,771,354,939 size=700x363
2026-12-03 08:42:00 UTC  CROP  P12 P12_c02.jpg scan_box=371,247,565,316 size=700x249
2026-12-03 08:42:01 UTC  CROP  P35 P35_c02.jpg scan_box=852,664,966,736 size=700x442
2026-12-03 08:44:36 UTC  READINGS  places=38 letters=76 seen_sha256=078fc451e6a23eb35a21309d0da8dd15cb50491321644210b0db792a241df004
2026-12-03 08:55:20 UTC  CROP  P42 P42_c02.jpg scan_box=1237,905,1268,941 size=603x700
2026-12-03 08:55:21 UTC  CROP  X01 X01_c01.jpg scan_box=244,536,580,604 size=700x142 on=G02
2026-12-03 08:55:21 UTC  CROP  P52 P52_c01.jpg scan_box=736,1443,1062,1553 size=700x236 on=G05
2026-12-03 08:58:58 UTC  CROP  X02 X02_c01.jpg scan_box=834,1395,956,1512 size=700x671 on=G05
2026-12-03 09:02:06 UTC  APPLY  places=38 changed=13 page_sha256=8f5ae58992fa4891f3b63c1c6988308297c115ff6d4f9b822dcb6f8823c99ed2 answers_sha256=3e594d167c6da358c8fddb28a7113bc6cb0e16f927a682045b9b5c8c9b14c971 unknown_commands=0
2026-12-03 09:02:07 UTC  DONE  all conditions hold
2026-12-03 09:02:44 UTC  DONE  all conditions hold
```
