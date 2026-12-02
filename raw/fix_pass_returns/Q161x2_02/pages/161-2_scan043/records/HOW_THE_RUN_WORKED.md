# How the run worked: Q161x2_02_161-2_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_02_161-2_043

Page: cote 161-2, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 10:29:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 4 |
| PLAIN | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 26 |
| low | 7 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 31 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:54 UTC  PLACES  places=38 pictures=7 his=0 placed_by_map=44
2026-12-02 08:21:02 UTC  CROP  P01 P01_c01.jpg scan_box=132,49,467,112 size=700x132
2026-12-02 08:21:03 UTC  CROP  P02 P02_c01.jpg scan_box=971,31,1203,127 size=700x290
2026-12-02 08:21:03 UTC  CROP  P03 P03_c01.jpg scan_box=409,119,510,173 size=700x374
2026-12-02 08:21:03 UTC  CROP  P05 P05_c01.jpg scan_box=462,176,517,216 size=700x509
2026-12-02 08:21:03 UTC  CROP  P08 P08_c01.jpg scan_box=269,291,317,345 size=622x700 on=G02
2026-12-02 08:21:03 UTC  CROP  P09 P09_c01.jpg scan_box=716,285,964,350 size=700x183
2026-12-02 08:21:03 UTC  CROP  P10 P10_c01.jpg scan_box=252,341,371,392 size=700x300
2026-12-02 08:21:03 UTC  CROP  P16 P16_c01.jpg scan_box=684,521,888,592 size=700x244
2026-12-02 08:21:04 UTC  CROP  P17 P17_c01.jpg scan_box=653,601,927,661 size=700x153
2026-12-02 08:21:04 UTC  CROP  P19 P19_c01.jpg scan_box=666,834,864,894 size=700x212
2026-12-02 08:21:04 UTC  CROP  P20 P20_c01.jpg scan_box=945,814,1255,978 size=700x370 on=G04
2026-12-02 08:21:04 UTC  CROP  P21 P21_c01.jpg scan_box=546,890,762,954 size=700x207
2026-12-02 08:21:04 UTC  CROP  P22 P22_c01.jpg scan_box=213,935,310,998 size=700x455
2026-12-02 08:21:04 UTC  CROP  P23 P23_c01.jpg scan_box=494,942,572,989 size=700x422
2026-12-02 08:21:04 UTC  CROP  P26 P26_c01.jpg scan_box=747,1116,884,1163 size=700x240
2026-12-02 08:21:05 UTC  CROP  P27 P27_c01.jpg scan_box=1068,1114,1246,1173 size=700x232
2026-12-02 08:21:05 UTC  CROP  P28 P28_c01.jpg scan_box=761,1165,842,1211 size=700x398
2026-12-02 08:21:05 UTC  CROP  P29 P29_c01.jpg scan_box=1131,1164,1281,1213 size=700x229
2026-12-02 08:21:05 UTC  CROP  P31 P31_c01.jpg scan_box=1204,1201,1355,1255 size=700x250
2026-12-02 08:21:05 UTC  CROP  P32 P32_c01.jpg scan_box=385,1244,610,1331 size=700x271
2026-12-02 08:21:05 UTC  CROP  P33 P33_c01.jpg scan_box=822,1276,982,1334 size=700x254
2026-12-02 08:21:05 UTC  CROP  P34 P34_c01.jpg scan_box=142,1371,248,1453 size=700x542
2026-12-02 08:21:06 UTC  CROP  P35 P35_c01.jpg scan_box=332,1395,438,1448 size=700x350
2026-12-02 08:21:06 UTC  CROP  P36 P36_c01.jpg scan_box=520,1361,627,1434 size=700x478
2026-12-02 08:21:06 UTC  CROP  P37 P37_c01.jpg scan_box=1044,1368,1271,1457 size=700x274
2026-12-02 08:21:06 UTC  CROP  P38 P38_c01.jpg scan_box=1242,1497,1342,1546 size=700x343
2026-12-02 08:21:06 UTC  CROP  P40 P40_c01.jpg scan_box=1097,1533,1321,1582 size=700x153
2026-12-02 08:21:06 UTC  CROP  P41 P41_c01.jpg scan_box=1169,1572,1313,1609 size=700x180
2026-12-02 08:21:06 UTC  CROP  P42 P42_c01.jpg scan_box=1080,1596,1189,1635 size=700x250
2026-12-02 08:21:07 UTC  CROP  P43 P43_c01.jpg scan_box=1273,1597,1359,1636 size=700x317
2026-12-02 08:21:07 UTC  CROP  P44 P44_c01.jpg scan_box=585,1603,806,1691 size=700x279
2026-12-02 08:21:07 UTC  CROP  P45 P45_c01.jpg scan_box=128,40,219,116 size=700x585 on=page.jpg
2026-12-02 08:21:07 UTC  CROP  P46 P46_c01.jpg scan_box=125,802,229,912 size=662x700 on=page.jpg
2026-12-02 08:21:07 UTC  CROP  P47 P47_c01.jpg scan_box=964,646,1293,815 size=700x360
2026-12-02 08:22:20 UTC  CROP  P04 P04_c01.jpg scan_box=650,127,747,172 size=700x325
2026-12-02 08:22:20 UTC  CROP  P13 P13_c01.jpg scan_box=442,489,507,543 size=700x582
2026-12-02 08:22:20 UTC  CROP  P14 P14_c01.jpg scan_box=510,480,653,547 size=700x328
2026-12-02 08:22:20 UTC  CROP  P15 P15_c01.jpg scan_box=674,490,750,541 size=700x470
2026-12-02 08:22:20 UTC  CROP  P42 P42_c02.jpg scan_box=894,1600,1128,1639 size=700x117
2026-12-02 08:22:21 UTC  CROP  P44 P44_c02.jpg scan_box=860,1639,1320,1743 size=700x158
2026-12-02 08:22:21 UTC  CROP  P16 P16_c02.jpg scan_box=697,518,796,573 size=700x389
2026-12-02 08:23:56 UTC  READINGS  places=38 letters=76 seen_sha256=4399e1ffa08962e85f17f01361148db630d6854ddd5f4ba7f484765721926237
2026-12-02 08:25:43 UTC  CROP  X01 X01_c01.jpg scan_box=89,95,484,172 size=700x136 on=G01
2026-12-02 08:25:43 UTC  CROP  X02 X02_c01.jpg scan_box=86,872,466,934 size=700x114 on=G04
2026-12-02 08:25:43 UTC  CROP  P23 P23_c02.jpg scan_box=703,925,879,981 size=700x223
2026-12-02 08:25:43 UTC  CROP  P32 P32_c02.jpg scan_box=543,1263,608,1332 size=659x700
2026-12-02 08:42:29 UTC  APPLY  places=38 changed=9 page_sha256=e83d72edea1b1ef75ed79134f218ec9ab8a497d9a640c12a86582bd4a3a782dc answers_sha256=f5a655c4a2b35ad43aac8db7a76af590f7575b6856a207806d0dc035e0172ce8 unknown_commands=0
2026-12-02 08:42:29 UTC  DONE  all conditions hold
2026-12-02 10:29:07 UTC  DONE  all conditions hold
```
