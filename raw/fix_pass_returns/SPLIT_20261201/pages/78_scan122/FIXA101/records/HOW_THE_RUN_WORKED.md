# How the run worked: FIXA101_78_122

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA101_78_122

Page: cote 78, scan 122. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:47 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=10
2026-12-01 15:22:34 UTC  CROP  P01 P01_c01.jpg scan_box=434,27,751,169 size=700x314
2026-12-01 15:22:34 UTC  CROP  P01 P01_c02.jpg scan_box=266,153,641,257 size=700x194
2026-12-01 15:22:34 UTC  CROP  P01 P01_c03.jpg scan_box=645,153,1136,240 size=700x124
2026-12-01 15:22:34 UTC  CROP  P01 P01_c04.jpg scan_box=1249,55,1637,292 size=700x428 on=page.jpg
2026-12-01 15:22:34 UTC  CROP  P02 P02_c01.jpg scan_box=316,272,753,379 size=700x171
2026-12-01 15:22:34 UTC  CROP  P02 P02_c02.jpg scan_box=750,270,1148,377 size=700x188
2026-12-01 15:22:34 UTC  CROP  P02 P02_c03.jpg scan_box=1138,283,1336,365 size=700x290
2026-12-01 15:22:34 UTC  CROP  P02 P02_c04.jpg scan_box=1125,311,1529,491 size=700x312 on=page.jpg
2026-12-01 15:22:35 UTC  CROP  P03 P03_c01.jpg scan_box=345,448,748,530 size=700x142
2026-12-01 15:22:35 UTC  CROP  P03 P03_c02.jpg scan_box=341,531,758,610 size=700x133
2026-12-01 15:22:35 UTC  CROP  P03 P03_c03.jpg scan_box=1000,465,1438,562 size=700x155
2026-12-01 15:22:35 UTC  CROP  P04 P04_c01.jpg scan_box=260,654,785,768 size=700x152
2026-12-01 15:22:35 UTC  CROP  P04 P04_c02.jpg scan_box=866,662,1324,766 size=700x159
2026-12-01 15:22:35 UTC  CROP  P04 P04_c03.jpg scan_box=1324,672,1624,767 size=700x222
2026-12-01 15:22:35 UTC  CROP  P05 P05_c01.jpg scan_box=155,748,697,835 size=700x112
2026-12-01 15:22:35 UTC  CROP  P05 P05_c02.jpg scan_box=280,854,514,945 size=700x272
2026-12-01 15:22:35 UTC  CROP  P06 P06_c01.jpg scan_box=678,802,1126,931 size=700x202
2026-12-01 15:22:36 UTC  CROP  P06 P06_c02.jpg scan_box=1110,802,1395,900 size=700x241
2026-12-01 15:22:36 UTC  CROP  P06 P06_c03.jpg scan_box=688,906,1097,1005 size=700x169
2026-12-01 15:22:36 UTC  CROP  P06 P06_c04.jpg scan_box=679,1148,1086,1221 size=700x126
2026-12-01 15:22:36 UTC  CROP  P07 P07_c01.jpg scan_box=168,1190,639,1329 size=700x207
2026-12-01 15:22:36 UTC  CROP  P08 P08_c01.jpg scan_box=203,1337,715,1453 size=700x159
2026-12-01 15:22:36 UTC  CROP  P08 P08_c02.jpg scan_box=886,1330,1359,1521 size=700x283
2026-12-01 15:22:36 UTC  CROP  P08 P08_c03.jpg scan_box=1389,1329,1682,1488 size=700x380
2026-12-01 15:22:36 UTC  CROP  P09 P09_c01.jpg scan_box=222,1623,742,1788 size=700x222
2026-12-01 15:22:36 UTC  CROP  P09 P09_c02.jpg scan_box=276,1757,759,1940 size=700x265
2026-12-01 15:22:36 UTC  CROP  P10 P10_c01.jpg scan_box=796,1549,1361,1812 size=700x326
2026-12-01 15:22:36 UTC  CROP  P11 P11_c01.jpg scan_box=43,950,112,1106 size=310x700 on=page.jpg
2026-12-01 15:22:37 UTC  CROP  P12 P12_c01.jpg scan_box=43,1154,112,1529 size=129x700 on=page.jpg
2026-12-01 15:22:37 UTC  CROP  P13 P13_c01.jpg scan_box=107,1477,216,1845 size=207x700 on=page.jpg
2026-12-01 15:22:37 UTC  CROP  P14 P14_c01.jpg scan_box=71,1932,260,2080 size=700x548 on=page.jpg
2026-12-01 15:22:37 UTC  CROP  P15 P15_c01.jpg scan_box=463,2184,1246,2360 size=700x157 on=page.jpg
2026-12-01 15:22:37 UTC  CROP  P16 P16_c01.jpg scan_box=1189,1780,1641,2312 size=595x700 on=page.jpg
2026-12-01 15:23:25 UTC  CROP  P10 P10_c02.jpg scan_box=656,1968,1364,2215 size=700x244 on=G05
2026-12-01 15:23:25 UTC  CROP  P11 P11_c02.jpg scan_box=119,2212,719,2336 size=700x145 on=page.jpg
2026-12-01 15:23:25 UTC  CROP  P12 P12_c02.jpg scan_box=618,1960,771,2260 size=357x700 on=page.jpg
2026-12-01 15:23:25 UTC  CROP  P13 P13_c02.jpg scan_box=906,2096,1497,2304 size=700x246 on=page.jpg
2026-12-01 15:23:25 UTC  CROP  P14 P14_c02.jpg scan_box=826,1920,1457,2124 size=700x226 on=page.jpg
2026-12-01 15:23:26 UTC  CROP  P15 P15_c02.jpg scan_box=1197,1753,1533,1961 size=700x433 on=page.jpg
2026-12-01 15:23:26 UTC  CROP  P16 P16_c02.jpg scan_box=31,1856,339,2116 size=700x591 on=page.jpg
2026-12-01 15:23:26 UTC  CROP  P08 P08_c04.jpg scan_box=240,1351,528,1446 size=700x231 on=G04
2026-12-01 15:23:26 UTC  CROP  P09 P09_c03.jpg scan_box=289,1625,455,1780 size=700x654 on=G05
2026-12-01 15:24:22 UTC  READINGS  places=16 letters=27 seen_sha256=4643505629e84970dd01576ece025dcff7087570e394604b64976ea20620ed15
2026-12-01 15:25:25 UTC  CROP  P03 P03_c04.jpg scan_box=992,476,1125,554 size=700x411 on=G02
2026-12-01 15:25:25 UTC  CROP  P08 P08_c05.jpg scan_box=228,1347,332,1440 size=700x626 on=G04
2026-12-01 15:25:25 UTC  CROP  P11 P11_c03.jpg scan_box=111,1553,184,1745 size=266x700 on=page.jpg
2026-12-01 15:25:26 UTC  CROP  P16 P16_c03.jpg scan_box=307,2232,479,2312 size=700x326 on=page.jpg
2026-12-01 15:25:26 UTC  CROP  P13 P13_c03.jpg scan_box=1217,1800,1493,1917 size=700x297 on=page.jpg
2026-12-01 15:29:47 UTC  APPLY  places=16 changed=10 page_sha256=9236c66fce030ba9d804e39893185274ea271f867f5ad75f1797a1ebe20f34d7 answers_sha256=4aa84507218e5a9ef00a6a9337c103da5ae6b896187049a173311eb2cd548a99 unknown_commands=0
2026-12-01 15:29:47 UTC  DONE  all conditions hold
2026-12-01 15:43:58 UTC  DONE  all conditions hold
```
