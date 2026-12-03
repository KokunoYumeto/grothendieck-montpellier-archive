# How the run worked: Q57_41_57_309

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_41_57_309

Page: cote 57, scan 309. Written by tools/done.py from out/progress.log, 2026-12-03 12:17:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 24 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:02:26 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=31
2026-12-03 12:04:16 UTC  CROP  P02 P02_c01.jpg scan_box=580,110,795,225 size=700x374
2026-12-03 12:04:16 UTC  CROP  P03 P03_c01.jpg scan_box=179,203,252,279 size=672x700
2026-12-03 12:04:16 UTC  CROP  P05 P05_c01.jpg scan_box=614,311,900,380 size=700x169
2026-12-03 12:04:16 UTC  CROP  P06 P06_c01.jpg scan_box=1076,326,1323,391 size=700x184
2026-12-03 12:04:16 UTC  CROP  P08 P08_c01.jpg scan_box=706,473,934,533 size=700x184
2026-12-03 12:04:16 UTC  CROP  P10 P10_c01.jpg scan_box=868,549,1352,659 size=700x159 on=G02
2026-12-03 12:04:16 UTC  CROP  P11 P11_c01.jpg scan_box=288,661,528,736 size=700x219
2026-12-03 12:04:17 UTC  CROP  P14 P14_c01.jpg scan_box=430,723,583,804 size=700x371
2026-12-03 12:04:17 UTC  CROP  P15 P15_c01.jpg scan_box=667,736,857,816 size=700x295
2026-12-03 12:04:17 UTC  CROP  P16 P16_c01.jpg scan_box=993,825,1104,908 size=700x523
2026-12-03 12:04:17 UTC  CROP  P17 P17_c01.jpg scan_box=1238,832,1363,923 size=700x510
2026-12-03 12:04:17 UTC  CROP  P18 P18_c01.jpg scan_box=634,1075,886,1187 size=700x311
2026-12-03 12:04:17 UTC  CROP  P18 P18_c02.jpg scan_box=880,1082,1201,1205 size=700x268
2026-12-03 12:04:17 UTC  CROP  P21 P21_c01.jpg scan_box=779,1234,1162,1364 size=700x238
2026-12-03 12:04:18 UTC  CROP  P22 P22_c01.jpg scan_box=61,1403,150,1487 size=700x661
2026-12-03 12:04:18 UTC  CROP  P24 P24_c01.jpg scan_box=40,1479,148,1632 size=494x700
2026-12-03 12:04:18 UTC  CROP  P25 P25_c01.jpg scan_box=167,1527,310,1613 size=700x421
2026-12-03 12:04:18 UTC  CROP  P26 P26_c01.jpg scan_box=779,1529,1118,1613 size=700x173
2026-12-03 12:04:18 UTC  CROP  P27 P27_c01.jpg scan_box=36,1639,134,1723 size=700x600
2026-12-03 12:04:18 UTC  CROP  P28 P28_c01.jpg scan_box=483,1633,719,1726 size=700x276
2026-12-03 12:04:18 UTC  CROP  P29 P29_c01.jpg scan_box=170,1742,446,1861 size=700x302
2026-12-03 12:04:19 UTC  CROP  P29 P29_c02.jpg scan_box=462,1749,788,1850 size=700x217
2026-12-03 12:04:19 UTC  CROP  P30 P30_c01.jpg scan_box=281,1994,590,2065 size=700x161
2026-12-03 12:04:19 UTC  CROP  P31 P31_c01.jpg scan_box=312,2065,638,2133 size=700x146
2026-12-03 12:04:19 UTC  CROP  P32 P32_c01.jpg scan_box=14,149,191,221 size=700x285 on=G01
2026-12-03 12:04:19 UTC  CROP  P36 P36_c01.jpg scan_box=4,590,455,942 size=700x546 on=G03
2026-12-03 12:04:19 UTC  CROP  P37 P37_c01.jpg scan_box=1350,1105,1680,1244 size=700x295 on=G03
2026-12-03 12:04:20 UTC  CROP  P40 P40_c01.jpg scan_box=1196,1303,1680,1432 size=700x187 on=G03
2026-12-03 12:04:20 UTC  CROP  P41 P41_c01.jpg scan_box=1146,1405,1673,1492 size=700x116 on=G03
2026-12-03 12:04:20 UTC  CROP  P42 P42_c01.jpg scan_box=694,1477,1237,1563 size=700x111 on=G03
2026-12-03 12:04:20 UTC  CROP  P42 P42_c02.jpg scan_box=1185,1475,1631,1566 size=700x143 on=G03
2026-12-03 12:04:20 UTC  CROP  P44 P44_c01.jpg scan_box=1330,1649,1670,1863 size=700x441 on=G04
2026-12-03 12:04:20 UTC  CROP  P45 P45_c01.jpg scan_box=842,1750,1336,2035 size=700x404 on=page.jpg
2026-12-03 12:04:20 UTC  CROP  P46 P46_c01.jpg scan_box=945,2005,1572,2115 size=700x123 on=page.jpg
2026-12-03 12:06:03 UTC  CROP  P26 P26_c02.jpg scan_box=891,1530,1161,1616 size=700x223
2026-12-03 12:07:41 UTC  READINGS  places=31 letters=60 seen_sha256=2c63cb9dddefb9f2e3a4407c50ca654f1bd1d640691384cbbb43de87c9648950
2026-12-03 12:10:41 UTC  CROP  X01 X01_c01.jpg scan_box=1135,208,1551,273 size=700x109 on=G01
2026-12-03 12:17:02 UTC  APPLY  places=31 changed=24 page_sha256=a397f2b5aa780dfafcc9fe95a59e97e9ed87614a04f4709e25fdbebb3c426305 answers_sha256=d4087f062fdbbe2d813188a9ec18136be9209458024f3503fca19c4bac77cee2 unknown_commands=0
2026-12-03 12:17:02 UTC  DONE  all conditions hold
```
