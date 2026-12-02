# How the run worked: Q82_10_82_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_10_82_052

Page: cote 82, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:22:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 11 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 24 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 21 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:46:34 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=44
2026-12-02 08:47:59 UTC  CROP  P01 P01_c01.jpg scan_box=826,152,995,237 size=700x352
2026-12-02 08:47:59 UTC  CROP  P03 P03_c01.jpg scan_box=988,228,1129,350 size=700x606
2026-12-02 08:48:00 UTC  CROP  P04 P04_c01.jpg scan_box=392,401,744,501 size=700x199
2026-12-02 08:48:00 UTC  CROP  P05 P05_c01.jpg scan_box=463,498,575,583 size=700x531
2026-12-02 08:48:00 UTC  CROP  P07 P07_c01.jpg scan_box=477,576,900,650 size=700x122
2026-12-02 08:48:01 UTC  CROP  P08 P08_c01.jpg scan_box=1286,563,1422,628 size=700x335
2026-12-02 08:48:01 UTC  CROP  P09 P09_c01.jpg scan_box=463,628,596,702 size=700x389
2026-12-02 08:48:02 UTC  CROP  P10 P10_c01.jpg scan_box=1234,621,1341,678 size=700x373
2026-12-02 08:48:02 UTC  CROP  P11 P11_c01.jpg scan_box=1210,666,1410,736 size=700x245
2026-12-02 08:48:03 UTC  CROP  P12 P12_c01.jpg scan_box=637,759,908,847 size=700x227
2026-12-02 08:48:03 UTC  CROP  P14 P14_c01.jpg scan_box=1320,854,1610,936 size=700x198
2026-12-02 08:48:03 UTC  CROP  P17 P17_c01.jpg scan_box=984,1036,1311,1133 size=700x208
2026-12-02 08:48:04 UTC  CROP  P20 P20_c01.jpg scan_box=254,1436,397,1511 size=700x367
2026-12-02 08:48:04 UTC  CROP  P21 P21_c01.jpg scan_box=698,1367,1286,1467 size=700x119
2026-12-02 08:48:05 UTC  CROP  P23 P23_c01.jpg scan_box=1273,1429,1403,1495 size=700x355
2026-12-02 08:48:05 UTC  CROP  P24 P24_c01.jpg scan_box=1416,1429,1636,1495 size=700x210
2026-12-02 08:48:05 UTC  CROP  P26 P26_c01.jpg scan_box=558,1514,727,1595 size=700x336
2026-12-02 08:48:06 UTC  CROP  P28 P28_c01.jpg scan_box=1225,1478,1644,1544 size=700x110
2026-12-02 08:48:06 UTC  CROP  P29 P29_c01.jpg scan_box=1287,1527,1629,1582 size=700x113
2026-12-02 08:48:07 UTC  CROP  P30 P30_c01.jpg scan_box=891,1589,1367,1662 size=700x107
2026-12-02 08:48:07 UTC  CROP  P32 P32_c01.jpg scan_box=1053,1750,1269,1814 size=700x207
2026-12-02 08:48:08 UTC  CROP  P33 P33_c01.jpg scan_box=1329,1738,1440,1800 size=700x391
2026-12-02 08:48:08 UTC  CROP  P34 P34_c01.jpg scan_box=1003,2241,1277,2324 size=700x212
2026-12-02 08:48:09 UTC  CROP  P36 P36_c01.jpg scan_box=514,2012,820,2081 size=700x158
2026-12-02 08:48:09 UTC  CROP  P39 P39_c01.jpg scan_box=938,2078,1133,2147 size=700x248
2026-12-02 08:48:09 UTC  CROP  P40 P40_c01.jpg scan_box=322,2169,573,2242 size=700x204
2026-12-02 08:48:10 UTC  CROP  P41 P41_c01.jpg scan_box=1359,2130,1650,2236 size=700x255
2026-12-02 08:48:11 UTC  CROP  P42 P42_c01.jpg scan_box=630,2236,792,2309 size=700x315
2026-12-02 08:48:11 UTC  CROP  P44 P44_c01.jpg scan_box=1160,2269,1482,2351 size=700x178
2026-12-02 08:49:32 UTC  CROP  P21 P21_c02.jpg scan_box=626,1410,1186,1464 size=700x68 on=G04
2026-12-02 08:49:32 UTC  CROP  P34 P34_c02.jpg scan_box=1164,1818,1421,1901 size=700x226 on=G04
2026-12-02 08:49:32 UTC  CROP  P44 P44_c02.jpg scan_box=989,2287,1262,2354 size=700x172
2026-12-02 08:49:33 UTC  CROP  P41 P41_c02.jpg scan_box=1143,2115,1419,2209 size=700x238
2026-12-02 08:49:33 UTC  CROP  X01 X01_c01.jpg scan_box=786,588,880,631 size=700x320 on=G02
2026-12-02 08:50:01 UTC  CROP  P21 P21_c03.jpg scan_box=712,1434,1140,1489 size=700x90 on=G04
2026-12-02 08:51:01 UTC  READINGS  places=33 letters=65 seen_sha256=0a4c755577152ce1d5560756066dc2a76f8b04f6c983944e4b9a6cfc4c742791
2026-12-02 08:54:20 UTC  APPLY  places=33 changed=9 page_sha256=64389614b85085d3875d9f9e85c0f25080f76eb91ac001c7d4e87c051daf83b9 answers_sha256=34a0286a48b23e3e7f16589ab4987adfb9576d3e9e6ac487364e67c9cda52793 unknown_commands=0
2026-12-02 08:54:20 UTC  DONE  all conditions hold
2026-12-02 09:20:43 UTC  DONE  all conditions hold
2026-12-02 09:22:02 UTC  DONE  all conditions hold
```
