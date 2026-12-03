# How the run worked: Q156x6_06_156-6_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_06_156-6_063

Page: cote 156-6, scan 63. Written by tools/done.py from out/progress.log, 2026-12-03 12:37:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 12 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:17:12 UTC  PLACES  places=29 pictures=5 his=5 placed_by_map=28
2026-12-03 12:18:59 UTC  CROP  P02 P02_c01.jpg scan_box=256,164,540,381 size=700x535
2026-12-03 12:18:59 UTC  CROP  P03 P03_c01.jpg scan_box=618,253,791,351 size=700x397
2026-12-03 12:18:59 UTC  CROP  P04 P04_c01.jpg scan_box=578,432,893,592 size=700x356
2026-12-03 12:18:59 UTC  CROP  P05 P05_c01.jpg scan_box=904,552,1262,644 size=700x180
2026-12-03 12:19:00 UTC  CROP  P06 P06_c01.jpg scan_box=1193,697,1526,823 size=700x265
2026-12-03 12:19:00 UTC  CROP  P07 P07_c01.jpg scan_box=237,902,583,1029 size=700x257
2026-12-03 12:19:00 UTC  CROP  P08 P08_c01.jpg scan_box=1393,875,1487,973 size=671x700
2026-12-03 12:19:00 UTC  CROP  P09 P09_c01.jpg scan_box=1213,1137,1641,1261 size=700x203
2026-12-03 12:19:00 UTC  CROP  P10 P10_c01.jpg scan_box=418,1260,672,1364 size=700x287
2026-12-03 12:19:00 UTC  CROP  P11 P11_c01.jpg scan_box=308,1359,770,1481 size=700x185
2026-12-03 12:19:00 UTC  CROP  P12 P12_c01.jpg scan_box=1400,1309,1492,1403 size=685x700
2026-12-03 12:19:01 UTC  CROP  P13 P13_c01.jpg scan_box=528,1459,826,1518 size=700x139
2026-12-03 12:19:01 UTC  CROP  P14 P14_c01.jpg scan_box=821,1391,1092,1537 size=700x377
2026-12-03 12:19:01 UTC  CROP  P15 P15_c01.jpg scan_box=812,1467,1049,1571 size=700x307
2026-12-03 12:19:01 UTC  CROP  P16 P16_c01.jpg scan_box=700,1545,1402,1636 size=700x91
2026-12-03 12:19:01 UTC  CROP  P17 P17_c01.jpg scan_box=605,1657,726,1748 size=700x526
2026-12-03 12:19:01 UTC  CROP  P18 P18_c01.jpg scan_box=1450,1586,1558,1684 size=700x635
2026-12-03 12:19:01 UTC  CROP  P19 P19_c01.jpg scan_box=688,1716,809,1833 size=700x677
2026-12-03 12:19:02 UTC  CROP  P20 P20_c01.jpg scan_box=715,1798,1021,1904 size=700x242
2026-12-03 12:19:02 UTC  CROP  P21 P21_c01.jpg scan_box=1269,1772,1477,1857 size=700x286
2026-12-03 12:19:02 UTC  CROP  P22 P22_c01.jpg scan_box=988,2112,1295,2198 size=700x196 on=G05
2026-12-03 12:19:02 UTC  CROP  P23 P23_c01.jpg scan_box=1320,2135,1463,2189 size=700x264
2026-12-03 12:19:02 UTC  CROP  P24 P24_c01.jpg scan_box=698,2203,838,2269 size=700x330 on=G05
2026-12-03 12:19:02 UTC  CROP  P25 P25_c01.jpg scan_box=1199,2165,1289,2242 size=700x599
2026-12-03 12:19:02 UTC  CROP  P26 P26_c01.jpg scan_box=333,2266,598,2351 size=700x225
2026-12-03 12:19:03 UTC  CROP  P27 P27_c01.jpg scan_box=751,2227,1096,2327 size=700x203
2026-12-03 12:19:03 UTC  CROP  P28 P28_c01.jpg scan_box=1087,2250,1668,2341 size=700x110
2026-12-03 12:19:03 UTC  CROP  P29 P29_c01.jpg scan_box=11,1177,459,1764 size=534x700
2026-12-03 12:19:03 UTC  CROP  P29 P29_c02.jpg scan_box=7,1579,531,2159 size=632x700
2026-12-03 12:19:03 UTC  CROP  P29 P29_c03.jpg scan_box=23,1867,635,2306 size=700x502
2026-12-03 12:19:03 UTC  CROP  P30 P30_c01.jpg scan_box=1334,1931,1670,2222 size=700x606
2026-12-03 12:22:06 UTC  READINGS  places=29 letters=54 seen_sha256=5843415456b5588b67c7293f31686d57ae49496874827d02c273494221b8e166
2026-12-03 12:26:01 UTC  CROP  P20 P20_c02.jpg scan_box=1189,1666,1495,1800 size=700x307
2026-12-03 12:26:01 UTC  CROP  P29 P29_c04.jpg scan_box=127,1599,192,1668 size=659x700 on=page.jpg
2026-12-03 12:26:01 UTC  CROP  P29 P29_c05.jpg scan_box=287,1795,507,2031 size=653x700 on=page.jpg
2026-12-03 12:26:01 UTC  CROP  P04 P04_c02.jpg scan_box=1184,441,1662,528 size=700x127
2026-12-03 12:37:08 UTC  APPLY  places=29 changed=16 page_sha256=97f774a612a90e407d3a00f37cf0753c00e55c9f7079558cf3c253d92dc151ed answers_sha256=84b9b7a9e2530548ba306687eb38e8af5cde13e392890a12105e0f25aba5772a unknown_commands=0
2026-12-03 12:37:09 UTC  DONE  all conditions hold
2026-12-03 12:37:23 UTC  DONE  all conditions hold
```
