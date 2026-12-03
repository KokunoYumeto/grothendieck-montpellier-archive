# How the run worked: Q156x6_03_156-6_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_03_156-6_048

Page: cote 156-6, scan 48. Written by tools/done.py from out/progress.log, 2026-12-03 12:21:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 12 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 23 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| changed, without a close-up | 1 |
| kept, on a close-up | 18 |

Changed without a close-up: P04 (none (G01 x0.76)).

## The log

```
2026-12-03 12:09:08 UTC  PLACES  places=32 pictures=5 his=2 placed_by_map=35
2026-12-03 12:11:02 UTC  CROP  P01 P01_c01.jpg scan_box=803,77,1391,161 size=700x100
2026-12-03 12:11:02 UTC  CROP  P02 P02_c01.jpg scan_box=281,175,797,273 size=700x133
2026-12-03 12:11:02 UTC  CROP  P03 P03_c01.jpg scan_box=282,257,900,412 size=700x176
2026-12-03 12:11:03 UTC  CROP  P05 P05_c01.jpg scan_box=1101,368,1255,435 size=700x305
2026-12-03 12:11:03 UTC  CROP  P06 P06_c01.jpg scan_box=266,478,540,575 size=700x248
2026-12-03 12:11:03 UTC  CROP  P08 P08_c01.jpg scan_box=757,508,929,620 size=700x456
2026-12-03 12:11:03 UTC  CROP  P09 P09_c01.jpg scan_box=278,652,456,719 size=700x263
2026-12-03 12:11:03 UTC  CROP  P10 P10_c01.jpg scan_box=938,591,1083,672 size=700x391
2026-12-03 12:11:03 UTC  CROP  P13 P13_c01.jpg scan_box=1083,999,1460,1082 size=700x154
2026-12-03 12:11:03 UTC  CROP  P14 P14_c01.jpg scan_box=647,1068,793,1137 size=700x331
2026-12-03 12:11:04 UTC  CROP  P17 P17_c01.jpg scan_box=1460,1171,1668,1250 size=700x266
2026-12-03 12:11:04 UTC  CROP  P18 P18_c01.jpg scan_box=639,1270,1092,1342 size=700x111
2026-12-03 12:11:04 UTC  CROP  P19 P19_c01.jpg scan_box=395,1440,671,1529 size=700x226
2026-12-03 12:11:04 UTC  CROP  P20 P20_c01.jpg scan_box=808,1433,1130,1507 size=700x161
2026-12-03 12:11:04 UTC  CROP  P21 P21_c01.jpg scan_box=628,1541,780,1633 size=700x424
2026-12-03 12:11:04 UTC  CROP  P21 P21_c02.jpg scan_box=802,1496,1115,1571 size=700x168
2026-12-03 12:11:04 UTC  CROP  P22 P22_c01.jpg scan_box=912,1564,1269,1661 size=700x190
2026-12-03 12:11:05 UTC  CROP  P23 P23_c01.jpg scan_box=655,1715,955,1806 size=700x212
2026-12-03 12:11:05 UTC  CROP  P24 P24_c01.jpg scan_box=1111,1699,1270,1778 size=700x348
2026-12-03 12:11:05 UTC  CROP  P25 P25_c01.jpg scan_box=1419,1674,1587,1799 size=700x521
2026-12-03 12:11:57 UTC  CROP  P26 P26_c01.jpg scan_box=279,1928,537,2019 size=700x247
2026-12-03 12:11:58 UTC  CROP  P27 P27_c01.jpg scan_box=556,1901,932,2012 size=700x207
2026-12-03 12:11:58 UTC  CROP  P28 P28_c01.jpg scan_box=611,1985,995,2073 size=700x160
2026-12-03 12:11:58 UTC  CROP  P29 P29_c01.jpg scan_box=1097,1954,1190,2061 size=608x700
2026-12-03 12:11:58 UTC  CROP  P30 P30_c01.jpg scan_box=1176,1944,1562,2047 size=700x187
2026-12-03 12:11:58 UTC  CROP  P31 P31_c01.jpg scan_box=265,2059,775,2161 size=700x140
2026-12-03 12:11:58 UTC  CROP  P32 P32_c01.jpg scan_box=1136,2046,1319,2145 size=700x379
2026-12-03 12:11:58 UTC  CROP  P33 P33_c01.jpg scan_box=333,2123,933,2236 size=700x132
2026-12-03 12:11:59 UTC  CROP  P34 P34_c01.jpg scan_box=705,2188,901,2293 size=700x375
2026-12-03 12:11:59 UTC  CROP  P35 P35_c01.jpg scan_box=1050,2190,1266,2261 size=700x230
2026-12-03 12:11:59 UTC  CROP  P36 P36_c01.jpg scan_box=0,658,359,1257 size=420x700 on=page.jpg
2026-12-03 12:11:59 UTC  CROP  P37 P37_c01.jpg scan_box=13,1779,281,2105 size=575x700 on=G04
2026-12-03 12:11:59 UTC  CROP  P37 P37_c02.jpg scan_box=19,1983,288,2302 size=590x700 on=G04
2026-12-03 12:14:07 UTC  READINGS  places=32 letters=61 seen_sha256=a901316704ba37fa56629ea5e154f3bda2d2bd5515aefee1a24ec8e36e7df70a
2026-12-03 12:16:25 UTC  CROP  P37 P37_c03.jpg scan_box=135,1842,310,2098 size=479x700 on=G04
2026-12-03 12:16:26 UTC  CROP  X01 X01_c01.jpg scan_box=1397,651,1558,747 size=700x417 on=G02
2026-12-03 12:16:26 UTC  CROP  X02 X02_c01.jpg scan_box=458,609,926,729 size=700x179 on=G01
2026-12-03 12:21:00 UTC  APPLY  places=32 changed=15 page_sha256=11a1322e9689ac356bdf7f98ce7d4194d57b6b769ae2a7813cdcf336d5688537 answers_sha256=7636a20a4443c7243f47cd22590e75dd4d85dc35745c492d872d6bda228599f9 unknown_commands=0
2026-12-03 12:21:00 UTC  DONE  all conditions hold
2026-12-03 12:21:33 UTC  DONE  all conditions hold
```
