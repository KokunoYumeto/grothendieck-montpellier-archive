# How the run worked: Q76_01_76_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_01_76_003

Page: cote 76, scan 3. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 28 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:20:38 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=33
2026-12-03 08:22:19 UTC  CROP  P01 P01_c01.jpg scan_box=437,20,714,117 size=700x245
2026-12-03 08:22:19 UTC  CROP  P02 P02_c01.jpg scan_box=790,60,909,125 size=700x382
2026-12-03 08:22:19 UTC  CROP  P03 P03_c01.jpg scan_box=158,125,530,221 size=700x181
2026-12-03 08:22:19 UTC  CROP  P06 P06_c01.jpg scan_box=608,289,856,347 size=700x164
2026-12-03 08:22:19 UTC  CROP  P09 P09_c01.jpg scan_box=167,489,318,574 size=700x394
2026-12-03 08:22:19 UTC  CROP  P09 P09_c02.jpg scan_box=1007,512,1255,611 size=700x279
2026-12-03 08:22:19 UTC  CROP  P12 P12_c01.jpg scan_box=1136,767,1348,835 size=700x225
2026-12-03 08:22:20 UTC  CROP  P13 P13_c01.jpg scan_box=143,835,433,903 size=700x164
2026-12-03 08:22:20 UTC  CROP  P15 P15_c01.jpg scan_box=818,1111,1131,1194 size=700x186
2026-12-03 08:22:20 UTC  CROP  P16 P16_c01.jpg scan_box=158,1204,407,1280 size=700x214
2026-12-03 08:22:20 UTC  CROP  P18 P18_c01.jpg scan_box=757,1311,980,1389 size=700x245
2026-12-03 08:22:20 UTC  CROP  P19 P19_c01.jpg scan_box=684,1418,771,1491 size=700x587
2026-12-03 08:22:20 UTC  CROP  P20 P20_c01.jpg scan_box=1249,1431,1483,1496 size=700x194
2026-12-03 08:22:20 UTC  CROP  P21 P21_c01.jpg scan_box=1004,1512,1209,1570 size=700x198
2026-12-03 08:22:21 UTC  CROP  P22 P22_c01.jpg scan_box=309,1584,747,1664 size=700x128
2026-12-03 08:22:21 UTC  CROP  P22 P22_c02.jpg scan_box=753,1591,1202,1664 size=700x114
2026-12-03 08:22:21 UTC  CROP  P23 P23_c01.jpg scan_box=830,1645,939,1711 size=700x424
2026-12-03 08:22:21 UTC  CROP  P24 P24_c01.jpg scan_box=939,1654,1075,1717 size=700x324
2026-12-03 08:22:21 UTC  CROP  P25 P25_c01.jpg scan_box=1246,1667,1400,1743 size=700x345
2026-12-03 08:22:21 UTC  CROP  P26 P26_c01.jpg scan_box=161,1752,249,1817 size=700x517
2026-12-03 08:22:22 UTC  CROP  P28 P28_c01.jpg scan_box=160,1840,298,1914 size=700x375
2026-12-03 08:22:22 UTC  CROP  P29 P29_c01.jpg scan_box=430,1922,724,1980 size=700x138 on=G06
2026-12-03 08:22:22 UTC  CROP  P33 P33_c01.jpg scan_box=1210,2150,1492,2229 size=700x196
2026-12-03 08:22:22 UTC  CROP  P34 P34_c01.jpg scan_box=0,0,129,803 size=112x700
2026-12-03 08:22:22 UTC  CROP  P35 P35_c01.jpg scan_box=1263,792,1514,1138 size=508x700
2026-12-03 08:22:22 UTC  CROP  P37 P37_c01.jpg scan_box=910,1886,1492,2041 size=700x186
2026-12-03 08:22:22 UTC  CROP  P38 P38_c01.jpg scan_box=0,0,129,416 size=217x700
2026-12-03 08:22:23 UTC  CROP  P39 P39_c01.jpg scan_box=0,2066,111,2225 size=489x700
2026-12-03 08:23:44 UTC  READINGS  places=28 letters=55 seen_sha256=47dbda778c9313357fa7b972f9e7aad3304b8deb74f7947fcba5fee320333229
2026-12-03 08:24:43 UTC  CROP  P03 P03_c02.jpg scan_box=916,175,1043,246 size=700x391
2026-12-03 08:24:43 UTC  CROP  P09 P09_c03.jpg scan_box=669,585,815,656 size=700x340
2026-12-03 08:24:43 UTC  CROP  P15 P15_c02.jpg scan_box=155,1094,250,1151 size=700x420
2026-12-03 08:24:43 UTC  CROP  P37 P37_c02.jpg scan_box=1052,1974,1433,2082 size=700x198 on=G06
2026-12-03 08:26:00 UTC  CROP  X01 X01_c01.jpg scan_box=1040,1850,1346,1933 size=700x190 on=G06
2026-12-03 08:28:15 UTC  APPLY  places=28 changed=16 page_sha256=59e7eeb3240b3e1c051484df49c96ea5a6040eb6fac26714b79213c1214e078f answers_sha256=164c0a25711c899ddf7322b611379b2a6f85c7fee04a9030742d9181b940548a unknown_commands=0
2026-12-03 08:28:15 UTC  DONE  all conditions hold
```
