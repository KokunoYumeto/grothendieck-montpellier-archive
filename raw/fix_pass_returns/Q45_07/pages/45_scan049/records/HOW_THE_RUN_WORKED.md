# How the run worked: Q45_07_45_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_07_45_049

Page: cote 45, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 20:52:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 9 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:48:27 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=24
2026-12-03 20:48:45 UTC  CROP  P01 P01_c01.jpg scan_box=781,58,1210,415 size=700x583
2026-12-03 20:48:45 UTC  CROP  P01 P01_c02.jpg scan_box=1218,65,1564,339 size=700x554
2026-12-03 20:48:45 UTC  CROP  P01 P01_c03.jpg scan_box=296,323,845,455 size=700x168
2026-12-03 20:48:45 UTC  CROP  P03 P03_c01.jpg scan_box=1222,487,1382,582 size=700x416
2026-12-03 20:48:45 UTC  CROP  P04 P04_c01.jpg scan_box=1376,489,1479,573 size=700x571
2026-12-03 20:48:45 UTC  CROP  P05 P05_c01.jpg scan_box=743,681,914,758 size=700x315
2026-12-03 20:48:45 UTC  CROP  P07 P07_c01.jpg scan_box=235,755,641,836 size=700x140
2026-12-03 20:48:45 UTC  CROP  P08 P08_c01.jpg scan_box=319,803,752,882 size=700x128
2026-12-03 20:48:45 UTC  CROP  P08 P08_c02.jpg scan_box=738,774,1319,873 size=700x119
2026-12-03 20:48:46 UTC  CROP  P10 P10_c01.jpg scan_box=1193,850,1355,925 size=700x324
2026-12-03 20:48:46 UTC  CROP  P11 P11_c01.jpg scan_box=1339,851,1565,933 size=700x254
2026-12-03 20:48:46 UTC  CROP  P12 P12_c01.jpg scan_box=235,929,552,1005 size=700x168
2026-12-03 20:48:46 UTC  CROP  P13 P13_c01.jpg scan_box=1135,1177,1305,1250 size=700x301
2026-12-03 20:48:46 UTC  CROP  P14 P14_c01.jpg scan_box=929,1250,1145,1316 size=700x214
2026-12-03 20:48:46 UTC  CROP  P15 P15_c01.jpg scan_box=1150,1248,1330,1323 size=700x292
2026-12-03 20:48:46 UTC  CROP  P16 P16_c01.jpg scan_box=966,1296,1187,1371 size=700x238
2026-12-03 20:49:03 UTC  CROP  P21 P21_c01.jpg scan_box=1454,1576,1616,1664 size=700x380
2026-12-03 20:49:03 UTC  CROP  P22 P22_c01.jpg scan_box=1134,1668,1618,1753 size=700x123
2026-12-03 20:49:03 UTC  CROP  P23 P23_c01.jpg scan_box=614,1745,896,1821 size=700x189
2026-12-03 20:49:03 UTC  CROP  P24 P24_c01.jpg scan_box=477,1853,1085,2102 size=700x287 on=page.jpg
2026-12-03 20:49:03 UTC  CROP  P25 P25_c01.jpg scan_box=1303,103,1678,627 size=501x700
2026-12-03 20:49:03 UTC  CROP  P26 P26_c01.jpg scan_box=21,659,291,1087 size=442x700
2026-12-03 20:49:03 UTC  CROP  P27 P27_c01.jpg scan_box=41,1681,398,2085 size=619x700
2026-12-03 20:49:03 UTC  CROP  P28 P28_c01.jpg scan_box=1024,1849,1574,2098 size=700x317 on=page.jpg
2026-12-03 20:49:04 UTC  CROP  P29 P29_c01.jpg scan_box=1402,554,1643,955 size=421x700 on=page.jpg
2026-12-03 20:49:15 UTC  CROP  P22 P22_c02.jpg scan_box=391,1748,607,1836 size=700x285
2026-12-03 20:49:15 UTC  CROP  P30 P30_c01.jpg scan_box=1467,580,1685,951 size=411x700 on=page.jpg
2026-12-03 20:49:49 UTC  READINGS  places=23 letters=44 seen_sha256=916fba0d261aba728ccb867374bfa4dc107fd21603592d60c6ee4190b06ec888
2026-12-03 20:51:06 UTC  CROP  X01 X01_c01.jpg scan_box=486,453,799,594 size=700x315 on=G02
2026-12-03 20:52:17 UTC  APPLY-STOPPED  rows P24 and P30 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 20:52:35 UTC  APPLY  places=23 changed=17 page_sha256=6e90a647fb1d4ff49ae97f1109bb99265c58be44bfe93a5467219978e3bb16b1 answers_sha256=82cb7dad62923a8bfff448e5a1b7f70395165bf270a7f3c54b06fd605adbf32b unknown_commands=0
2026-12-03 20:52:35 UTC  DONE  all conditions hold
2026-12-03 20:52:57 UTC  DONE  all conditions hold
```
