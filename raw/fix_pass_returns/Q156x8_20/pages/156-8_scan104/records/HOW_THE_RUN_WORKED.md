# How the run worked: Q156x8_20_156-8_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_20_156-8_104

Page: cote 156-8, scan 104. Written by tools/done.py from out/progress.log, 2026-12-03 13:15:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:03:07 UTC  PLACES  places=26 pictures=7 his=0 placed_by_map=29
2026-12-03 13:05:46 UTC  CROP  P01 P01_c01.jpg scan_box=354,62,544,151 size=700x328
2026-12-03 13:05:46 UTC  CROP  P02 P02_c01.jpg scan_box=562,63,777,159 size=700x313
2026-12-03 13:05:46 UTC  CROP  P03 P03_c01.jpg scan_box=790,82,872,132 size=700x427
2026-12-03 13:05:47 UTC  CROP  P04 P04_c01.jpg scan_box=1006,14,1432,83 size=700x113
2026-12-03 13:05:47 UTC  CROP  P05 P05_c01.jpg scan_box=1299,161,1400,222 size=700x423
2026-12-03 13:05:48 UTC  CROP  P06 P06_c01.jpg scan_box=555,220,606,331 size=322x700
2026-12-03 13:05:48 UTC  CROP  P07 P07_c01.jpg scan_box=1173,234,1365,293 size=700x215
2026-12-03 13:05:48 UTC  CROP  P08 P08_c01.jpg scan_box=789,307,880,388 size=700x623
2026-12-03 13:05:49 UTC  CROP  P09 P09_c01.jpg scan_box=1189,303,1413,391 size=700x275
2026-12-03 13:05:49 UTC  CROP  P10 P10_c01.jpg scan_box=625,460,896,556 size=700x248
2026-12-03 13:05:50 UTC  CROP  P10 P10_c02.jpg scan_box=1200,457,1355,554 size=700x438
2026-12-03 13:05:50 UTC  CROP  P11 P11_c01.jpg scan_box=370,1003,492,1077 size=700x425
2026-12-03 13:05:50 UTC  CROP  P12 P12_c01.jpg scan_box=308,1225,725,1322 size=700x163
2026-12-03 13:05:51 UTC  CROP  P13 P13_c01.jpg scan_box=333,1338,429,1406 size=700x496
2026-12-03 13:05:51 UTC  CROP  P14 P14_c01.jpg scan_box=314,1416,438,1519 size=700x581
2026-12-03 13:05:52 UTC  CROP  P15 P15_c01.jpg scan_box=502,1402,863,1517 size=700x223
2026-12-03 13:05:52 UTC  CROP  P22 P22_c01.jpg scan_box=690,1767,1002,1864 size=700x218
2026-12-03 13:05:52 UTC  CROP  P23 P23_c01.jpg scan_box=1117,1724,1319,1820 size=700x333
2026-12-03 13:05:53 UTC  CROP  P25 P25_c01.jpg scan_box=395,1928,997,2029 size=700x117
2026-12-03 13:05:53 UTC  CROP  P26 P26_c01.jpg scan_box=674,2013,1106,2109 size=700x156
2026-12-03 13:05:54 UTC  CROP  P27 P27_c01.jpg scan_box=534,2106,968,2176 size=700x113
2026-12-03 13:05:54 UTC  CROP  P28 P28_c01.jpg scan_box=961,2071,1044,2152 size=700x683
2026-12-03 13:05:54 UTC  CROP  P29 P29_c01.jpg scan_box=794,2143,1100,2273 size=700x297
2026-12-03 13:05:55 UTC  CROP  P29 P29_c02.jpg scan_box=1126,2143,1622,2253 size=700x155
2026-12-03 13:05:55 UTC  CROP  P29 P29_c03.jpg scan_box=1258,2230,1663,2335 size=700x181
2026-12-03 13:05:55 UTC  CROP  P30 P30_c01.jpg scan_box=27,1713,442,2307 size=489x700 on=page.jpg
2026-12-03 13:05:56 UTC  CROP  P31 P31_c01.jpg scan_box=31,2223,606,2347 size=700x151 on=page.jpg
2026-12-03 13:05:56 UTC  CROP  P32 P32_c01.jpg scan_box=31,1904,303,2239 size=568x700 on=page.jpg
2026-12-03 13:06:35 UTC  CROP  P30 P30_c02.jpg scan_box=1168,626,1458,740 size=700x275 on=G02
2026-12-03 13:09:11 UTC  READINGS  places=26 letters=48 seen_sha256=160313a1512ac2ad416fb12f56ba657ec1a8de54bec891dc57320c29f88b6c62
2026-12-03 13:10:13 UTC  CROP  X01 X01_c01.jpg scan_box=641,633,774,725 size=700x484 on=G02
2026-12-03 13:10:13 UTC  CROP  X02 X02_c01.jpg scan_box=1438,1568,1526,1649 size=700x644 on=G04
2026-12-03 13:10:14 UTC  CROP  X03 X03_c01.jpg scan_box=338,1699,559,1787 size=700x279 on=G04
2026-12-03 13:11:54 UTC  CROP  X04 X04_c01.jpg scan_box=613,997,713,1064 size=700x469 on=G03
2026-12-03 13:11:55 UTC  CROP  X05 X05_c01.jpg scan_box=1343,1737,1460,1832 size=700x568 on=G05
2026-12-03 13:14:48 UTC  APPLY  places=26 changed=18 page_sha256=066b66b1c85729bbe8544a2ab503c3b4ce3514e17cac94414afa81ca96abe2d0 answers_sha256=c067cfd778c43064b69e7f255970086ae69c095e8409882da5849f53c163bc88 unknown_commands=0
2026-12-03 13:14:48 UTC  DONE  all conditions hold
2026-12-03 13:15:13 UTC  DONE  all conditions hold
```
