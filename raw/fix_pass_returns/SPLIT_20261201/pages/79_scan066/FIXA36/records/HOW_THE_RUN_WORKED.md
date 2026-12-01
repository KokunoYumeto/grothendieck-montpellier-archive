# How the run worked: FIXA36_79_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA36_79_066

Page: cote 79, scan 66. Written by tools/done.py from out/progress.log, 2026-12-01 15:40:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 1 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 15:13:42 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=9
2026-12-01 15:14:10 UTC  CROP  P01 P01_c01.jpg scan_box=491,172,911,280 size=700x180
2026-12-01 15:14:10 UTC  CROP  P02 P02_c01.jpg scan_box=514,452,691,555 size=700x407
2026-12-01 15:14:10 UTC  CROP  P02 P02_c02.jpg scan_box=929,425,1430,539 size=700x159
2026-12-01 15:14:10 UTC  CROP  P02 P02_c03.jpg scan_box=1467,423,1597,525 size=700x549
2026-12-01 15:14:11 UTC  CROP  P03 P03_c01.jpg scan_box=535,573,796,641 size=700x182
2026-12-01 15:14:11 UTC  CROP  P04 P04_c01.jpg scan_box=654,639,1009,705 size=700x130
2026-12-01 15:14:11 UTC  CROP  P04 P04_c02.jpg scan_box=1103,594,1320,678 size=700x271
2026-12-01 15:14:11 UTC  CROP  P04 P04_c03.jpg scan_box=857,881,973,939 size=700x350
2026-12-01 15:14:11 UTC  CROP  P04 P04_c04.jpg scan_box=732,698,963,829 size=700x397
2026-12-01 15:14:11 UTC  CROP  P05 P05_c01.jpg scan_box=620,1016,820,1116 size=700x350
2026-12-01 15:14:11 UTC  CROP  P05 P05_c02.jpg scan_box=916,1098,1278,1193 size=700x184
2026-12-01 15:14:11 UTC  CROP  P06 P06_c01.jpg scan_box=586,1341,839,1454 size=700x313
2026-12-01 15:14:11 UTC  CROP  P06 P06_c02.jpg scan_box=815,1344,1204,1471 size=700x229
2026-12-01 15:14:11 UTC  CROP  P06 P06_c03.jpg scan_box=1257,1316,1620,1416 size=700x193
2026-12-01 15:14:11 UTC  CROP  P07 P07_c01.jpg scan_box=635,1543,1122,1645 size=700x147
2026-12-01 15:14:11 UTC  CROP  P07 P07_c02.jpg scan_box=666,1648,1155,1744 size=700x137
2026-12-01 15:14:11 UTC  CROP  P07 P07_c03.jpg scan_box=1385,1664,1621,1735 size=700x211
2026-12-01 15:14:11 UTC  CROP  P08 P08_c01.jpg scan_box=635,1792,1031,1927 size=700x239
2026-12-01 15:14:11 UTC  CROP  P08 P08_c02.jpg scan_box=1011,1783,1378,1892 size=700x208
2026-12-01 15:14:12 UTC  CROP  P08 P08_c03.jpg scan_box=1358,1771,1658,1877 size=700x247
2026-12-01 15:14:12 UTC  CROP  P08 P08_c04.jpg scan_box=1221,1893,1660,2003 size=700x175
2026-12-01 15:14:13 UTC  CROP  P08 P08_c05.jpg scan_box=538,2004,937,2096 size=700x161
2026-12-01 15:14:13 UTC  CROP  P08 P08_c06.jpg scan_box=1047,1998,1588,2077 size=700x102
2026-12-01 15:14:14 UTC  CROP  P09 P09_c01.jpg scan_box=676,2153,1222,2268 size=700x147
2026-12-01 15:14:15 UTC  CROP  P09 P09_c02.jpg scan_box=754,2255,1223,2341 size=700x128
2026-12-01 15:14:15 UTC  CROP  P10 P10_c01.jpg scan_box=38,1395,311,1589 size=700x497
2026-12-01 15:14:16 UTC  CROP  P10 P10_c02.jpg scan_box=10,1532,317,1723 size=700x436
2026-12-01 15:14:54 UTC  READINGS  places=10 letters=20 seen_sha256=47158e5fd23cf5a78f883e806c69f071023e9e1e6ad7ce74eada09275f3f213d
2026-12-01 15:15:33 UTC  CROP  P04 P04_c05.jpg scan_box=264,646,478,733 size=700x285
2026-12-01 15:15:33 UTC  CROP  P08 P08_c07.jpg scan_box=1181,2004,1438,2074 size=700x191
2026-12-01 15:15:33 UTC  CROP  P10 P10_c03.jpg scan_box=127,1363,334,1509 size=700x494
2026-12-01 15:15:33 UTC  CROP-REFUSED  P02 used=30 cap=30
2026-12-01 15:16:41 UTC  APPLY  places=10 changed=4 page_sha256=efe3be388a439a6fd405137295c045555172d0cc1ea8ace11648cefe477921fd answers_sha256=53de3b34ae050374ff14601f3685d85c905deccb088e3203fddc0c75e45cd004 unknown_commands=0
2026-12-01 15:16:42 UTC  DONE  all conditions hold
2026-12-01 15:40:21 UTC  DONE  all conditions hold
```
