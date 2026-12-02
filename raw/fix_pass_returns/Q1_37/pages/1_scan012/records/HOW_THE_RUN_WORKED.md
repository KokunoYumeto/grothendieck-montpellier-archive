# How the run worked: Q1_37_1_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_37_1_012

Page: cote 1, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 1 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 23 |
| low | 4 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 24 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:49:51 UTC  PLACES  places=34 pictures=7 his=4 placed_by_map=44
2026-12-02 08:51:18 UTC  CROP  P01 P01_c01.jpg scan_box=503,162,1118,238 size=700x87
2026-12-02 08:51:18 UTC  CROP  P02 P02_c01.jpg scan_box=574,244,695,323 size=700x457
2026-12-02 08:51:18 UTC  CROP  P03 P03_c01.jpg scan_box=843,248,955,319 size=700x444
2026-12-02 08:51:18 UTC  CROP  P04 P04_c01.jpg scan_box=587,334,741,396 size=700x282
2026-12-02 08:51:19 UTC  CROP  P05 P05_c01.jpg scan_box=841,323,1014,406 size=700x336
2026-12-02 08:51:19 UTC  CROP  P06 P06_c01.jpg scan_box=317,499,420,574 size=700x510
2026-12-02 08:51:19 UTC  CROP  P07 P07_c01.jpg scan_box=318,648,419,735 size=700x603
2026-12-02 08:51:19 UTC  CROP  P09 P09_c01.jpg scan_box=506,841,779,908 size=700x172
2026-12-02 08:51:19 UTC  CROP  P12 P12_c01.jpg scan_box=797,927,980,1005 size=700x298
2026-12-02 08:51:19 UTC  CROP  P13 P13_c01.jpg scan_box=1552,928,1716,998 size=700x299
2026-12-02 08:51:20 UTC  CROP  P14 P14_c01.jpg scan_box=1301,1007,1709,1088 size=700x139
2026-12-02 08:51:20 UTC  CROP  P17 P17_c01.jpg scan_box=543,1259,1052,1322 size=700x87
2026-12-02 08:51:20 UTC  CROP  P19 P19_c01.jpg scan_box=418,1390,702,1447 size=700x140
2026-12-02 08:51:20 UTC  CROP  P20 P20_c01.jpg scan_box=1264,1421,1462,1498 size=700x272
2026-12-02 08:51:20 UTC  CROP  P22 P22_c01.jpg scan_box=1370,1499,1711,1618 size=700x244
2026-12-02 08:51:20 UTC  CROP  P24 P24_c01.jpg scan_box=355,1708,462,1802 size=700x615
2026-12-02 08:51:21 UTC  CROP  P25 P25_c01.jpg scan_box=726,1688,1393,1796 size=700x113
2026-12-02 08:51:21 UTC  CROP  P26 P26_c01.jpg scan_box=738,1870,1357,1960 size=700x102
2026-12-02 08:51:21 UTC  CROP  P27 P27_c01.jpg scan_box=728,1843,1276,1949 size=700x135
2026-12-02 08:51:21 UTC  CROP  P28 P28_c01.jpg scan_box=673,1953,740,2015 size=700x648
2026-12-02 08:51:21 UTC  CROP  P29 P29_c01.jpg scan_box=776,1929,1396,2015 size=700x97
2026-12-02 08:51:21 UTC  CROP  P30 P30_c01.jpg scan_box=1446,2036,1623,2102 size=700x261
2026-12-02 08:51:22 UTC  CROP  P31 P31_c01.jpg scan_box=401,2108,704,2176 size=700x157
2026-12-02 08:51:22 UTC  CROP  P33 P33_c01.jpg scan_box=399,2183,513,2251 size=700x418
2026-12-02 08:51:22 UTC  CROP  P34 P34_c01.jpg scan_box=678,2181,773,2247 size=700x486
2026-12-02 08:51:22 UTC  CROP  P35 P35_c01.jpg scan_box=907,2199,1019,2258 size=700x369
2026-12-02 08:51:22 UTC  CROP  P37 P37_c01.jpg scan_box=902,2360,1056,2417 size=700x259
2026-12-02 08:51:22 UTC  CROP  P42 P42_c01.jpg scan_box=762,2496,923,2561 size=700x283
2026-12-02 08:51:23 UTC  CROP  P45 P45_c01.jpg scan_box=41,106,223,335 size=556x700
2026-12-02 08:52:25 UTC  CROP  P45 P45_c02.jpg scan_box=38,98,266,210 size=700x344 on=page.jpg
2026-12-02 08:52:25 UTC  CROP  X01 X01_c01.jpg scan_box=1089,2364,1258,2419 size=700x228 on=G06
2026-12-02 08:52:25 UTC  CROP  X02 X02_c01.jpg scan_box=949,2421,1090,2488 size=700x333 on=G06
2026-12-02 08:52:25 UTC  CROP  P36 P36_c01.jpg scan_box=413,2269,951,2346 size=700x100
2026-12-02 08:52:25 UTC  CROP  P43 P43_c01.jpg scan_box=1112,2500,1366,2569 size=700x190
2026-12-02 08:52:25 UTC  CROP  P44 P44_c01.jpg scan_box=1412,2500,1679,2571 size=700x186
2026-12-02 08:52:26 UTC  CROP  P01 P01_c02.jpg scan_box=745,216,1326,276 size=700x72
2026-12-02 08:52:26 UTC  CROP  P12 P12_c02.jpg scan_box=803,940,883,1000 size=700x525
2026-12-02 08:53:36 UTC  READINGS  places=34 letters=68 seen_sha256=0d98a3abbf113df82ff355d3abf22c09e40825e223d0899f40d0d784db060b46
2026-12-02 09:10:22 UTC  APPLY  places=34 changed=9 page_sha256=7be407a524d2daa474db01e2bc387287f421948ccbb6a5b29e5fa901745b8052 answers_sha256=f786c5ba3a5f24b55d96f0c91399a6fd72325c948dee374776f4a69dc0348ed3 unknown_commands=0
2026-12-02 09:10:22 UTC  DONE  all conditions hold
2026-12-02 09:13:43 UTC  DONE  all conditions hold
```
