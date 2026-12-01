# How the run worked: FIXA117_69_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA117_69_030

Page: cote 69, scan 30. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:27:46 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=18
2026-12-01 15:28:22 UTC  CROP  P01 P01_c01.jpg scan_box=359,146,587,240 size=700x289
2026-12-01 15:28:22 UTC  CROP  P03 P03_c01.jpg scan_box=347,250,637,329 size=700x191
2026-12-01 15:28:22 UTC  CROP  P04 P04_c01.jpg scan_box=528,330,863,394 size=700x134
2026-12-01 15:28:22 UTC  CROP  P05 P05_c01.jpg scan_box=484,409,649,464 size=700x233
2026-12-01 15:28:22 UTC  CROP  P07 P07_c01.jpg scan_box=298,543,508,605 size=700x207
2026-12-01 15:28:22 UTC  CROP  P08 P08_c01.jpg scan_box=778,529,844,595 size=700x700
2026-12-01 15:28:22 UTC  CROP  P09 P09_c01.jpg scan_box=853,529,920,606 size=609x700
2026-12-01 15:28:22 UTC  CROP  P13 P13_c01.jpg scan_box=288,734,439,806 size=700x334
2026-12-01 15:28:22 UTC  CROP  P15 P15_c01.jpg scan_box=945,781,1504,848 size=700x84
2026-12-01 15:28:22 UTC  CROP  P15 P15_c02.jpg scan_box=951,844,1497,912 size=700x87
2026-12-01 15:28:22 UTC  CROP  P15 P15_c03.jpg scan_box=951,911,1500,1014 size=700x131
2026-12-01 15:28:22 UTC  CROP  P18 P18_c01.jpg scan_box=697,1319,883,1368 size=700x184
2026-12-01 15:28:22 UTC  CROP  P21 P21_c01.jpg scan_box=888,1376,1043,1442 size=700x298
2026-12-01 15:28:22 UTC  CROP  P22 P22_c01.jpg scan_box=1198,1374,1357,1445 size=700x313
2026-12-01 15:28:22 UTC  CROP  P23 P23_c01.jpg scan_box=1196,1444,1260,1502 size=700x634
2026-12-01 15:28:22 UTC  CROP  P24 P24_c01.jpg scan_box=1018,1503,1474,1577 size=700x114
2026-12-01 15:28:22 UTC  CROP  P24 P24_c02.jpg scan_box=256,1585,848,1648 size=700x74
2026-12-01 15:28:22 UTC  CROP  P24 P24_c03.jpg scan_box=857,1581,1414,1651 size=700x88
2026-12-01 15:28:22 UTC  CROP  P24 P24_c04.jpg scan_box=248,1648,850,1764 size=700x135
2026-12-01 15:28:22 UTC  CROP  P24 P24_c05.jpg scan_box=808,1650,1388,1765 size=700x139
2026-12-01 15:28:22 UTC  CROP  P25 P25_c01.jpg scan_box=1088,1763,1490,1851 size=700x153 on=G05
2026-12-01 15:28:22 UTC  CROP  P26 P26_c01.jpg scan_box=654,1838,904,1912 size=700x207
2026-12-01 15:28:22 UTC  CROP  P30 P30_c01.jpg scan_box=457,2098,779,2171 size=700x159
2026-12-01 15:28:22 UTC  CROP  P31 P31_c01.jpg scan_box=976,2105,1251,2169 size=700x163
2026-12-01 15:28:23 UTC  CROP  P32 P32_c01.jpg scan_box=3,586,269,966 size=490x700 on=page.jpg
2026-12-01 15:29:10 UTC  CROP  P15 P15_c04.jpg scan_box=1341,788,1505,862 size=700x316 on=G03
2026-12-01 15:29:10 UTC  CROP  P15 P15_c05.jpg scan_box=1338,841,1502,930 size=700x380 on=G03
2026-12-01 15:29:10 UTC  CROP  P24 P24_c06.jpg scan_box=256,1708,769,1831 size=700x168 on=G05
2026-12-01 15:29:10 UTC  CROP  P24 P24_c07.jpg scan_box=248,1743,710,1836 size=700x141 on=G05
2026-12-01 15:29:10 UTC  CROP  P31 P31_c02.jpg scan_box=1352,2104,1402,2164 size=583x700 on=G06
2026-12-01 15:29:47 UTC  READINGS  places=19 letters=30 seen_sha256=83d692e75712e744d3de7ea38fa7ca4ff27c82c1ceb41e05fc69c715699391b7
2026-12-01 15:30:14 UTC  CROP  P15 P15_c06.jpg scan_box=1228,789,1368,854 size=700x325 on=G03
2026-12-01 15:30:14 UTC  CROP  P15 P15_c07.jpg scan_box=1217,846,1351,914 size=700x355 on=G03
2026-12-01 15:30:14 UTC  CROP  P15 P15_c08.jpg scan_box=986,918,1492,1024 size=700x147 on=G03
2026-12-01 15:30:14 UTC  CROP  P24 P24_c08.jpg scan_box=739,1686,1202,1765 size=700x119 on=G05
2026-12-01 15:30:14 UTC  CROP  P24 P24_c09.jpg scan_box=1389,1501,1472,1576 size=700x633 on=G05
2026-12-01 15:30:14 UTC  CROP  P23 P23_c02.jpg scan_box=1196,1444,1260,1502 size=700x634 on=G04
2026-12-01 15:31:37 UTC  APPLY  places=19 changed=4 page_sha256=16597c7a0731b0e98493199444d6513e2eabee740b3824fe2b5bde1628ea16f6 answers_sha256=095c7a41e5ad1eaa7944b2efe3e5ea0c51876fb9dfb0e4ac07c729a531ffa0d6 unknown_commands=0
2026-12-01 15:31:59 UTC  DONE  all conditions hold
2026-12-01 15:44:46 UTC  DONE  all conditions hold
```
