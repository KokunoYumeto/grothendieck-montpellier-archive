# How the run worked: Q84_09_84_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_09_84_134

Page: cote 84, scan 134. Written by tools/done.py from out/progress.log, 2026-12-03 08:43:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:34:51 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=22
2026-12-03 08:36:17 UTC  CROP  P01 P01_c01.jpg scan_box=1219,163,1727,259 size=700x132
2026-12-03 08:36:17 UTC  CROP  P01 P01_c02.jpg scan_box=676,162,810,263 size=700x528
2026-12-03 08:36:17 UTC  CROP  P02 P02_c01.jpg scan_box=795,379,1124,469 size=700x191
2026-12-03 08:36:17 UTC  CROP  P02 P02_c02.jpg scan_box=1113,379,1444,474 size=700x201
2026-12-03 08:36:18 UTC  CROP  P03 P03_c01.jpg scan_box=1809,148,2296,294 size=700x210
2026-12-03 08:36:18 UTC  CROP  P04 P04_c01.jpg scan_box=1708,383,2260,481 size=700x124
2026-12-03 08:36:18 UTC  CROP  P05 P05_c01.jpg scan_box=211,529,749,622 size=700x121
2026-12-03 08:36:18 UTC  CROP  P06 P06_c01.jpg scan_box=313,634,580,754 size=700x315 on=G02
2026-12-03 08:36:18 UTC  CROP  P07 P07_c01.jpg scan_box=873,517,1256,625 size=700x197 on=G02
2026-12-03 08:36:18 UTC  CROP  P07 P07_c02.jpg scan_box=1850,538,2225,639 size=700x189 on=G02
2026-12-03 08:36:18 UTC  CROP  P08 P08_c01.jpg scan_box=1863,806,2317,881 size=700x116
2026-12-03 08:36:19 UTC  CROP  P09 P09_c01.jpg scan_box=1190,869,1299,930 size=700x392
2026-12-03 08:36:19 UTC  CROP  P10 P10_c01.jpg scan_box=1543,879,1671,957 size=700x427
2026-12-03 08:36:19 UTC  CROP  P11 P11_c01.jpg scan_box=1897,878,2238,961 size=700x170
2026-12-03 08:36:19 UTC  CROP  P11 P11_c02.jpg scan_box=740,936,1068,1018 size=700x175
2026-12-03 08:36:19 UTC  CROP  P12 P12_c01.jpg scan_box=1230,939,1448,1006 size=700x215
2026-12-03 08:36:19 UTC  CROP  P14 P14_c01.jpg scan_box=973,1031,1389,1241 size=700x353
2026-12-03 08:36:19 UTC  CROP  P14 P14_c02.jpg scan_box=1232,1211,1531,1304 size=700x218
2026-12-03 08:36:20 UTC  CROP  P15 P15_c01.jpg scan_box=1240,1297,1645,1365 size=700x118
2026-12-03 08:36:20 UTC  CROP  P16 P16_c01.jpg scan_box=1252,1361,1574,1417 size=700x122
2026-12-03 08:36:20 UTC  CROP  P17 P17_c01.jpg scan_box=1546,1340,1672,1394 size=700x300
2026-12-03 08:36:20 UTC  CROP  P18 P18_c01.jpg scan_box=1446,1385,1823,1459 size=700x137
2026-12-03 08:36:20 UTC  CROP  P19 P19_c01.jpg scan_box=1054,1495,1177,1560 size=700x370
2026-12-03 08:36:20 UTC  CROP  P20 P20_c01.jpg scan_box=1304,1479,1643,1554 size=700x155
2026-12-03 08:36:20 UTC  CROP  P21 P21_c01.jpg scan_box=1019,1555,1236,1673 size=700x381
2026-12-03 08:36:21 UTC  CROP  P22 P22_c01.jpg scan_box=1837,1548,2175,1667 size=700x246
2026-12-03 08:36:21 UTC  CROP  P23 P23_c01.jpg scan_box=1887,630,2324,815 size=700x296 on=G02
2026-12-03 08:36:21 UTC  CROP  P24 P24_c01.jpg scan_box=54,1415,578,1650 size=700x314 on=G04
2026-12-03 08:36:21 UTC  CROP  P25 P25_c01.jpg scan_box=2171,1564,2347,1673 size=700x434 on=G04
2026-12-03 08:37:43 UTC  READINGS  places=24 letters=46 seen_sha256=75d1f08702a5fa279c8f4aefad3fdf12b586445c1fe9b2adcd5d1ff9333deb30
2026-12-03 08:39:31 UTC  CROP  P05 P05_c02.jpg scan_box=441,530,585,618 size=700x428
2026-12-03 08:39:31 UTC  CROP  P12 P12_c02.jpg scan_box=1349,934,1617,1011 size=700x201
2026-12-03 08:39:31 UTC  CROP  P14 P14_c03.jpg scan_box=1296,1131,1385,1220 size=700x700
2026-12-03 08:39:31 UTC  CROP  X01 X01_c01.jpg scan_box=1717,1131,2250,1220 size=700x117 on=G03
2026-12-03 08:39:31 UTC  CROP  P08 P08_c02.jpg scan_box=927,689,1060,758 size=700x363
2026-12-03 08:39:31 UTC  CROP  P21 P21_c02.jpg scan_box=1318,1576,1483,1619 size=700x182
2026-12-03 08:41:58 UTC  APPLY-STOPPED  rows P08 and P23 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:42:38 UTC  APPLY-STOPPED  rows P08 and P23 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 08:42:38 UTC  APPLY  places=24 changed=15 page_sha256=897c82d6ae399390c68c5dc3ae7b309b470f475cb8dbea9d0bd28ce7457ebf01 answers_sha256=b40fcfc56860ad8327642625fa8a58c3ec564ce726679eb1fa2bbc88a4952e3b unknown_commands=1
2026-12-03 08:42:39 UTC  DONE  all conditions hold
2026-12-03 08:43:40 UTC  APPLY  places=24 changed=15 page_sha256=3bbff3250e6be1a6f20bef0ccf46b996bb8112173b81e26e5fb41ff64bc8a92a answers_sha256=7d113706c582ca02782764fdc0d7e1a327a372f3d1a213696835f7aa140a23cc unknown_commands=0
2026-12-03 08:43:40 UTC  DONE  all conditions hold
```
