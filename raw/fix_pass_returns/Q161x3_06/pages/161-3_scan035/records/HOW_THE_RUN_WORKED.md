# How the run worked: Q161x3_06_161-3_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_06_161-3_035

Page: cote 161-3, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 14 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 6 |
| SKELETON | 8 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 37 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 28 |
| changed, without a close-up | 2 |
| kept, on a close-up | 13 |
| kept, without a close-up | 4 |

Changed without a close-up: P27 (none (G04 x1.00)), P34 (none (G06 x1.00)).

## The log

```
2026-12-02 08:17:12 UTC  PLACES  places=42 pictures=9 his=0 placed_by_map=48
2026-12-02 08:18:50 UTC  CROP  P02 P02_c01.jpg scan_box=162,67,363,117 size=700x174
2026-12-02 08:18:50 UTC  CROP  P03 P03_c01.jpg scan_box=1262,46,1393,97 size=700x273
2026-12-02 08:18:50 UTC  CROP  P04 P04_c01.jpg scan_box=687,100,914,173 size=700x225
2026-12-02 08:18:51 UTC  CROP  P05 P05_c01.jpg scan_box=1030,85,1449,168 size=700x139
2026-12-02 08:18:51 UTC  CROP  P07 P07_c01.jpg scan_box=1186,159,1286,217 size=700x406
2026-12-02 08:18:51 UTC  CROP  P08 P08_c01.jpg scan_box=393,227,601,284 size=700x192
2026-12-02 08:18:51 UTC  CROP  P09 P09_c01.jpg scan_box=386,262,600,313 size=700x167
2026-12-02 08:18:51 UTC  CROP  P10 P10_c01.jpg scan_box=456,301,1097,377 size=700x83
2026-12-02 08:18:51 UTC  CROP  P11 P11_c01.jpg scan_box=417,401,719,490 size=700x206
2026-12-02 08:18:52 UTC  CROP  P15 P15_c01.jpg scan_box=786,580,1208,628 size=700x80 on=G02
2026-12-02 08:18:52 UTC  CROP  P16 P16_c01.jpg scan_box=559,620,801,677 size=700x165
2026-12-02 08:18:52 UTC  CROP  P18 P18_c01.jpg scan_box=847,618,1552,672 size=700x54
2026-12-02 08:18:52 UTC  CROP  P19 P19_c01.jpg scan_box=1193,672,1399,733 size=700x207
2026-12-02 08:18:52 UTC  CROP  P20 P20_c01.jpg scan_box=1271,745,1675,801 size=700x97
2026-12-02 08:18:52 UTC  CROP  P20 P20_c02.jpg scan_box=523,796,850,853 size=700x122
2026-12-02 08:18:52 UTC  CROP  P21 P21_c01.jpg scan_box=1480,802,1619,897 size=700x478
2026-12-02 08:18:53 UTC  CROP  P22 P22_c01.jpg scan_box=916,934,1153,1026 size=700x272
2026-12-02 08:18:53 UTC  CROP  P24 P24_c01.jpg scan_box=1203,1100,1423,1220 size=700x382
2026-12-02 08:18:53 UTC  CROP  P26 P26_c01.jpg scan_box=1558,1181,1620,1248 size=648x700
2026-12-02 08:19:24 UTC  CROP  P14 P14_c01.jpg scan_box=1362,444,1646,536 size=700x227
2026-12-02 08:19:24 UTC  CROP  P28 P28_c01.jpg scan_box=484,1264,733,1331 size=700x188
2026-12-02 08:19:24 UTC  CROP  P29 P29_c01.jpg scan_box=550,1359,653,1418 size=700x401
2026-12-02 08:19:24 UTC  CROP  P31 P31_c01.jpg scan_box=700,1437,832,1506 size=700x366
2026-12-02 08:19:24 UTC  CROP  P32 P32_c01.jpg scan_box=1112,1442,1242,1499 size=700x307
2026-12-02 08:19:24 UTC  CROP  P33 P33_c01.jpg scan_box=364,1535,453,1595 size=700x472
2026-12-02 08:19:25 UTC  CROP  P36 P36_c01.jpg scan_box=781,1626,926,1685 size=700x285
2026-12-02 08:19:25 UTC  CROP  P37 P37_c01.jpg scan_box=929,1628,1020,1683 size=700x423
2026-12-02 08:19:25 UTC  CROP  P38 P38_c01.jpg scan_box=1287,1617,1380,1683 size=700x497
2026-12-02 08:19:25 UTC  CROP  P42 P42_c01.jpg scan_box=887,1847,1347,1922 size=700x114
2026-12-02 08:19:25 UTC  CROP  P43 P43_c01.jpg scan_box=682,1916,1022,2013 size=700x200
2026-12-02 08:19:25 UTC  CROP  P43 P43_c02.jpg scan_box=1043,1911,1322,1999 size=700x221
2026-12-02 08:19:26 UTC  CROP  P45 P45_c01.jpg scan_box=635,1996,778,2056 size=700x294
2026-12-02 08:19:26 UTC  CROP  P47 P47_c01.jpg scan_box=958,2140,1146,2198 size=700x216
2026-12-02 08:19:26 UTC  CROP  P48 P48_c01.jpg scan_box=1366,2134,1491,2204 size=700x392
2026-12-02 08:19:26 UTC  CROP  P48 P48_c02.jpg scan_box=1469,2142,1551,2203 size=700x521
2026-12-02 08:19:26 UTC  CROP  P49 P49_c01.jpg scan_box=10,12,226,161 size=700x483 on=G01
2026-12-02 08:19:26 UTC  CROP  P50 P50_c01.jpg scan_box=12,157,452,364 size=700x329 on=G01
2026-12-02 08:19:27 UTC  CROP  P50 P50_c02.jpg scan_box=19,345,234,544 size=700x648 on=G01
2026-12-02 08:19:27 UTC  CROP  P51 P51_c01.jpg scan_box=11,1348,360,1703 size=688x700
2026-12-02 08:19:27 UTC  CROP  P52 P52_c01.jpg scan_box=10,1543,389,1864 size=700x593
2026-12-02 08:19:27 UTC  CROP  P52 P52_c02.jpg scan_box=10,1771,397,2065 size=700x532
2026-12-02 08:20:00 UTC  CROP  P10 P10_c02.jpg scan_box=203,305,613,379 size=700x126 on=G01
2026-12-02 08:20:00 UTC  CROP  P45 P45_c02.jpg scan_box=1422,2001,1501,2054 size=700x470 on=G07
2026-12-02 08:20:00 UTC  CROP  P48 P48_c03.jpg scan_box=1325,2141,1392,2202 size=700x637 on=G08
2026-12-02 08:20:00 UTC  CROP  P50 P50_c03.jpg scan_box=37,283,454,364 size=700x136 on=G01
2026-12-02 08:20:00 UTC  CROP  P51 P51_c02.jpg scan_box=179,1198,723,1266 size=700x88 on=G05
2026-12-02 08:21:19 UTC  READINGS  places=42 letters=83 seen_sha256=d00eef41cff58982107421cf59b22b3563eddc2102c05f53e9d21452976a4cd3
2026-12-02 08:24:17 UTC  CROP  X01 X01_c01.jpg scan_box=1103,100,1341,178 size=700x229 on=G01
2026-12-02 08:24:17 UTC  CROP  X02 X02_c01.jpg scan_box=1422,439,1646,535 size=700x300 on=G01
2026-12-02 08:24:17 UTC  CROP  X03 X03_c01.jpg scan_box=914,934,1148,1024 size=700x269 on=G03
2026-12-02 08:24:18 UTC  CROP  X04 X04_c01.jpg scan_box=564,1015,847,1100 size=700x210 on=G04
2026-12-02 08:24:42 UTC  CROP  X05 X05_c01.jpg scan_box=1182,168,1285,216 size=700x326 on=G01
2026-12-02 08:26:47 UTC  APPLY  places=42 changed=30 page_sha256=62e67dab3b512a2c9114e0a438736aafe284603ff6a178e28327814b84411c37 answers_sha256=73deff341d7d401ad618dc436b51a56eac19c44acb721bc84d4212e883b503a9 unknown_commands=0
2026-12-02 08:26:47 UTC  DONE  all conditions hold
2026-12-02 09:01:41 UTC  DONE  all conditions hold
```
