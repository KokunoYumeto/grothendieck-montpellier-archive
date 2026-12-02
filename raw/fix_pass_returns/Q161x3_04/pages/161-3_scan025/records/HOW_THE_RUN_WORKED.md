# How the run worked: Q161x3_04_161-3_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_04_161-3_025

Page: cote 161-3, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 12 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 17 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 19 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:42 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=37
2026-12-02 08:58:28 UTC  CROP  P01 P01_c01.jpg scan_box=469,126,864,240 size=700x202
2026-12-02 08:58:28 UTC  CROP  P01 P01_c02.jpg scan_box=857,120,1393,223 size=700x135
2026-12-02 08:58:28 UTC  CROP  P02 P02_c01.jpg scan_box=274,303,582,382 size=700x180 on=M01
2026-12-02 08:58:29 UTC  CROP  P03 P03_c01.jpg scan_box=653,393,843,463 size=700x258
2026-12-02 08:58:29 UTC  CROP  P04 P04_c01.jpg scan_box=1130,362,1285,456 size=700x425
2026-12-02 08:58:29 UTC  CROP  P06 P06_c01.jpg scan_box=1123,441,1342,524 size=700x265
2026-12-02 08:58:29 UTC  CROP  P07 P07_c01.jpg scan_box=1548,477,1714,560 size=700x350
2026-12-02 08:58:29 UTC  CROP  P08 P08_c01.jpg scan_box=1552,540,1714,611 size=700x307
2026-12-02 08:58:29 UTC  CROP  P09 P09_c01.jpg scan_box=290,638,886,754 size=700x136
2026-12-02 08:58:30 UTC  CROP  P10 P10_c01.jpg scan_box=320,751,584,824 size=700x194
2026-12-02 08:58:30 UTC  CROP  P12 P12_c01.jpg scan_box=310,789,469,874 size=700x374
2026-12-02 08:58:30 UTC  CROP  P13 P13_c01.jpg scan_box=535,779,668,882 size=700x542
2026-12-02 08:58:30 UTC  CROP  P14 P14_c01.jpg scan_box=853,775,1111,863 size=700x239
2026-12-02 08:58:30 UTC  CROP  P17 P17_c01.jpg scan_box=252,906,484,997 size=700x275
2026-12-02 08:58:30 UTC  CROP  P20 P20_c01.jpg scan_box=1351,1072,1705,1164 size=700x182
2026-12-02 08:58:31 UTC  CROP  P22 P22_c01.jpg scan_box=238,1381,329,1481 size=637x700
2026-12-02 08:59:32 UTC  CROP  P23 P23_c01.jpg scan_box=303,1399,731,1499 size=700x164
2026-12-02 08:59:32 UTC  CROP  P24 P24_c01.jpg scan_box=909,1354,1643,1451 size=700x93
2026-12-02 08:59:32 UTC  CROP  P26 P26_c01.jpg scan_box=923,1484,1076,1586 size=700x467
2026-12-02 08:59:32 UTC  CROP  P27 P27_c01.jpg scan_box=1316,1448,1600,1566 size=700x291
2026-12-02 08:59:32 UTC  CROP  P29 P29_c01.jpg scan_box=406,1749,573,1821 size=700x302
2026-12-02 08:59:32 UTC  CROP  P30 P30_c01.jpg scan_box=975,1673,1272,1777 size=700x245
2026-12-02 08:59:33 UTC  CROP  P32 P32_c01.jpg scan_box=365,1803,649,1891 size=700x217
2026-12-02 08:59:33 UTC  CROP  P34 P34_c01.jpg scan_box=1160,1742,1397,1815 size=700x216
2026-12-02 08:59:33 UTC  CROP  P35 P35_c01.jpg scan_box=1224,1853,1714,2012 size=700x227
2026-12-02 08:59:33 UTC  CROP  P35 P35_c02.jpg scan_box=448,1977,1027,2066 size=700x108
2026-12-02 08:59:33 UTC  CROP  P36 P36_c01.jpg scan_box=679,2085,1043,2197 size=700x215
2026-12-02 08:59:33 UTC  CROP  P37 P37_c01.jpg scan_box=1086,2083,1694,2213 size=700x150
2026-12-02 08:59:34 UTC  CROP  P38 P38_c01.jpg scan_box=29,105,334,483 size=565x700
2026-12-02 08:59:34 UTC  CROP  P38 P38_c02.jpg scan_box=29,486,450,1051 size=522x700
2026-12-02 08:59:34 UTC  CROP  P39 P39_c01.jpg scan_box=790,1535,1423,1711 size=700x195 on=G03
2026-12-02 08:59:34 UTC  CROP  P02 P02_c02.jpg scan_box=297,243,562,333 size=700x238
2026-12-02 08:59:34 UTC  CROP  P22 P22_c02.jpg scan_box=303,1337,578,1428 size=700x232
2026-12-02 08:59:34 UTC  CROP  P12 P12_c02.jpg scan_box=317,804,475,885 size=700x359 on=G01
2026-12-02 08:59:34 UTC  CROP  P17 P17_c02.jpg scan_box=310,901,559,1025 size=700x349 on=G01
2026-12-02 09:02:01 UTC  READINGS  places=30 letters=60 seen_sha256=3d7ec8f47d15f746f7bc4968f92d1b22a29a5f790a033f8d2683cfbcebc8e061
2026-12-02 09:06:48 UTC  APPLY  places=30 changed=9 page_sha256=640aae856ca6ffdd089572663bd05fc5c200b3bbd58d02717a1b9fd7cbb666d7 answers_sha256=0cffc44d0472d6d0302f3adc7ecd84f12d80371c137b99bdc5df823731b5f257 unknown_commands=0
2026-12-02 09:06:48 UTC  DONE  all conditions hold
2026-12-02 09:18:13 UTC  DONE  all conditions hold
```
