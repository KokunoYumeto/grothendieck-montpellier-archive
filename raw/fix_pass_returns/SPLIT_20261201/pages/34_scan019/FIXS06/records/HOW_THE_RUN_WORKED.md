# How the run worked: FIXS06_34_019

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_019

Page: cote 34, scan 19. Written by tools/done.py from out/progress.log, 2026-12-01 10:28:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:24:33 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=0
2026-12-01 10:25:05 UTC  CROP  P01 P01_c01.jpg scan_box=1217,45,1438,152 size=700x339 on=page.jpg
2026-12-01 10:25:05 UTC  CROP  P02 P02_c01.jpg scan_box=330,140,517,236 size=700x359 on=page.jpg
2026-12-01 10:25:05 UTC  CROP  P03 P03_c01.jpg scan_box=745,140,1004,243 size=700x278 on=page.jpg
2026-12-01 10:25:06 UTC  CROP  P04 P04_c01.jpg scan_box=860,265,1216,340 size=700x147 on=G01
2026-12-01 10:25:06 UTC  CROP  P05 P05_c01.jpg scan_box=925,380,1501,459 size=700x96
2026-12-01 10:25:06 UTC  CROP  P07 P07_c01.jpg scan_box=1362,458,1572,547 size=700x297 on=G02
2026-12-01 10:25:07 UTC  CROP  P08 P08_c01.jpg scan_box=889,615,1042,700 size=700x389
2026-12-01 10:25:07 UTC  CROP  P09 P09_c01.jpg scan_box=1247,833,1582,899 size=700x138
2026-12-01 10:25:07 UTC  CROP  P10 P10_c01.jpg scan_box=1340,865,1635,979 size=700x271
2026-12-01 10:25:08 UTC  CROP  P12 P12_c01.jpg scan_box=263,1031,381,1102 size=700x421
2026-12-01 10:25:08 UTC  CROP  P13 P13_c01.jpg scan_box=267,1130,527,1267 size=700x369
2026-12-01 10:25:08 UTC  CROP  P14 P14_c01.jpg scan_box=679,1103,1091,1235 size=700x224
2026-12-01 10:25:09 UTC  CROP  P16 P16_c01.jpg scan_box=591,1310,806,1400 size=700x293
2026-12-01 10:25:09 UTC  CROP  P16 P16_c02.jpg scan_box=899,1293,1268,1415 size=700x231
2026-12-01 10:25:10 UTC  CROP  P17 P17_c01.jpg scan_box=1146,1429,1360,1494 size=700x213
2026-12-01 10:25:10 UTC  CROP  P18 P18_c01.jpg scan_box=765,1493,907,1567 size=700x365
2026-12-01 10:25:10 UTC  CROP  P19 P19_c01.jpg scan_box=1323,1483,1413,1559 size=700x591
2026-12-01 10:25:11 UTC  CROP  P21 P21_c01.jpg scan_box=977,1578,1295,1647 size=700x152
2026-12-01 10:25:11 UTC  CROP  P22 P22_c01.jpg scan_box=1112,1670,1551,1746 size=700x121
2026-12-01 10:25:11 UTC  CROP  P24 P24_c01.jpg scan_box=949,1756,1264,1854 size=700x218
2026-12-01 10:25:12 UTC  CROP  P25 P25_c01.jpg scan_box=665,1919,851,1995 size=700x286 on=G07
2026-12-01 10:25:12 UTC  CROP  P26 P26_c01.jpg scan_box=768,1986,960,2051 size=700x237
2026-12-01 10:25:12 UTC  CROP  P27 P27_c01.jpg scan_box=698,2042,1258,2123 size=700x101
2026-12-01 10:25:13 UTC  CROP  P27 P27_c02.jpg scan_box=1323,2035,1655,2120 size=700x179
2026-12-01 10:25:41 UTC  CROP  P02 P02_c02.jpg scan_box=456,140,597,224 size=700x417 on=page.jpg
2026-12-01 10:25:42 UTC  CROP  P09 P09_c02.jpg scan_box=1274,786,1559,908 size=700x300 on=page.jpg
2026-12-01 10:25:42 UTC  CROP  P21 P21_c02.jpg scan_box=1046,1626,1295,1678 size=700x146
2026-12-01 10:25:42 UTC  CROP  P23 P23_c01.jpg scan_box=288,1805,505,1854 size=700x158
2026-12-01 10:25:42 UTC  CROP  P26 P26_c02.jpg scan_box=768,1943,966,2019 size=700x269
2026-12-01 10:26:18 UTC  READINGS  places=27 letters=44 seen_sha256=f040bbbee2dc7b418e7dd2e2469775e1a59ed03abeeb2fcff7522e6ab72f5720
2026-12-01 10:26:56 UTC  CROP  P03 P03_c02.jpg scan_box=1266,163,1555,243 size=700x194 on=page.jpg
2026-12-01 10:26:57 UTC  CROP  P09 P09_c03.jpg scan_box=197,877,388,1015 size=700x506 on=page.jpg
2026-12-01 10:26:57 UTC  CROP  P02 P02_c03.jpg scan_box=528,148,631,217 size=700x469 on=page.jpg
2026-12-01 10:27:16 UTC  CROP  P09 P09_c04.jpg scan_box=432,929,627,998 size=700x248 on=G04
2026-12-01 10:28:27 UTC  APPLY  places=27 changed=8 page_sha256=23e06b20a26a972b83610a3eb0e8ad9fa58ca87681ebd5524aa0b0a817129c58 answers_sha256=61e2b5c8c4b6c44652d4993b926988ed951127ed14fb467fffabd8a16505c89f unknown_commands=0
2026-12-01 10:28:27 UTC  DONE  all conditions hold
```
