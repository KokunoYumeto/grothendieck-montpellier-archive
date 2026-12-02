# How the run worked: Q1_43_1_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_43_1_042

Page: cote 1, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 3 |
| INK | 9 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 12 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 23 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:29 UTC  PLACES  places=38 pictures=6 his=5 placed_by_map=52
2026-12-02 08:36:15 UTC  CROP  P02 P02_c01.jpg scan_box=685,51,1188,131 size=700x111
2026-12-02 08:36:16 UTC  CROP  P03 P03_c01.jpg scan_box=1322,72,1434,137 size=700x406
2026-12-02 08:36:16 UTC  CROP  P04 P04_c01.jpg scan_box=417,129,596,212 size=700x325
2026-12-02 08:36:16 UTC  CROP  P05 P05_c01.jpg scan_box=642,140,743,199 size=700x409
2026-12-02 08:36:17 UTC  CROP  P06 P06_c01.jpg scan_box=551,217,936,294 size=700x140
2026-12-02 08:36:17 UTC  CROP  P07 P07_c01.jpg scan_box=243,267,386,326 size=700x289
2026-12-02 08:36:17 UTC  CROP  P14 P14_c01.jpg scan_box=784,397,955,448 size=700x209
2026-12-02 08:36:17 UTC  CROP  P19 P19_c01.jpg scan_box=1063,568,1168,626 size=700x387
2026-12-02 08:36:18 UTC  CROP  P20 P20_c01.jpg scan_box=1500,558,1574,623 size=700x615
2026-12-02 08:36:18 UTC  CROP  P22 P22_c01.jpg scan_box=324,689,485,751 size=700x270
2026-12-02 08:36:18 UTC  CROP  P24 P24_c01.jpg scan_box=1328,765,1437,812 size=700x302
2026-12-02 08:36:19 UTC  CROP  P25 P25_c01.jpg scan_box=492,816,734,877 size=700x176
2026-12-02 08:36:19 UTC  CROP  P26 P26_c01.jpg scan_box=920,825,1119,874 size=700x172
2026-12-02 08:36:19 UTC  CROP  P27 P27_c01.jpg scan_box=832,886,1021,941 size=700x204
2026-12-02 08:36:19 UTC  CROP  P29 P29_c01.jpg scan_box=640,932,1052,1002 size=700x119
2026-12-02 08:36:19 UTC  CROP  P29 P29_c02.jpg scan_box=380,1016,966,1090 size=700x88
2026-12-02 08:36:20 UTC  CROP  P31 P31_c01.jpg scan_box=879,1240,1026,1297 size=700x271
2026-12-02 08:36:20 UTC  CROP  P32 P32_c01.jpg scan_box=720,1294,854,1343 size=700x256
2026-12-02 08:36:20 UTC  CROP  P33 P33_c01.jpg scan_box=834,1308,902,1357 size=700x504
2026-12-02 08:36:20 UTC  CROP  P34 P34_c01.jpg scan_box=1086,1342,1255,1417 size=700x311 on=G04
2026-12-02 08:36:20 UTC  CROP  P35 P35_c01.jpg scan_box=666,1446,962,1500 size=700x128
2026-12-02 08:36:21 UTC  CROP  P36 P36_c01.jpg scan_box=1182,1445,1252,1505 size=700x600
2026-12-02 08:36:21 UTC  CROP  P37 P37_c01.jpg scan_box=1332,1446,1444,1505 size=700x369
2026-12-02 08:36:21 UTC  CROP  P39 P39_c01.jpg scan_box=758,1512,964,1566 size=700x183
2026-12-02 08:36:21 UTC  CROP  P40 P40_c01.jpg scan_box=1305,1501,1509,1573 size=700x247
2026-12-02 08:36:21 UTC  CROP  P41 P41_c01.jpg scan_box=1521,1474,1643,1579 size=700x602
2026-12-02 08:36:22 UTC  CROP  P42 P42_c01.jpg scan_box=410,1580,518,1647 size=700x434
2026-12-02 08:36:22 UTC  CROP  P43 P43_c01.jpg scan_box=568,1584,656,1637 size=700x422
2026-12-02 08:36:22 UTC  CROP  P45 P45_c01.jpg scan_box=730,1720,1048,1815 size=700x209
2026-12-02 08:36:22 UTC  CROP  P46 P46_c01.jpg scan_box=459,1829,757,1886 size=700x134
2026-12-02 08:36:23 UTC  CROP  P47 P47_c01.jpg scan_box=1395,1792,1589,1883 size=700x328
2026-12-02 08:36:23 UTC  CROP  P48 P48_c01.jpg scan_box=899,1896,957,1957 size=666x700
2026-12-02 08:36:23 UTC  CROP  P49 P49_c01.jpg scan_box=449,1983,654,2035 size=700x178
2026-12-02 08:36:23 UTC  CROP  P50 P50_c01.jpg scan_box=874,1951,1085,2026 size=700x249
2026-12-02 08:36:23 UTC  CROP  P52 P52_c01.jpg scan_box=620,2036,893,2099 size=700x162
2026-12-02 08:36:23 UTC  CROP  P16 P16_c01.jpg scan_box=610,470,968,539 size=700x135
2026-12-02 08:38:05 UTC  READINGS  places=38 letters=76 seen_sha256=ad2e158cd46f9af14da92fa2977c94d849c1275889f700260aab9e8804ced4b9
2026-12-02 08:40:11 UTC  CROP  P32 P32_c02.jpg scan_box=722,1287,907,1374 size=700x329
2026-12-02 08:40:11 UTC  CROP  X01 X01_c01.jpg scan_box=1330,1362,1670,1441 size=700x163 on=G04
2026-12-02 08:40:11 UTC  CROP  X02 X02_c01.jpg scan_box=918,2082,1082,2146 size=700x273 on=G06
2026-12-02 08:42:44 UTC  APPLY  places=38 changed=12 page_sha256=8a5eb0ac4bc4ff9e161207a45e9b1859a491c04b427b23fd7e3389ce74c0219c answers_sha256=0856f8fa07373212bd41856eb5cdeb38f82639e2a421834421cc263e52a7954e unknown_commands=0
2026-12-02 08:42:44 UTC  DONE  all conditions hold
2026-12-02 08:56:20 UTC  APPLY  places=38 changed=12 page_sha256=8a5eb0ac4bc4ff9e161207a45e9b1859a491c04b427b23fd7e3389ce74c0219c answers_sha256=e90b137d306fe09660f0445cf0e36fff2e1cacf89f3af6fd6e53475b0bcec429 unknown_commands=0
2026-12-02 08:56:20 UTC  DONE  all conditions hold
2026-12-02 08:58:34 UTC  APPLY  places=38 changed=12 page_sha256=8a5eb0ac4bc4ff9e161207a45e9b1859a491c04b427b23fd7e3389ce74c0219c answers_sha256=6b342d31d0e251a654a4e4614b08dab6cd01b09768d8e5a3d770efdb6f4b62f5 unknown_commands=0
2026-12-02 08:58:34 UTC  DONE  all conditions hold
2026-12-02 09:01:27 UTC  DONE  all conditions hold
```
