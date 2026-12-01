# How the run worked: FIXS06_34_026

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS06_34_026

Page: cote 34, scan 26. Written by tools/done.py from out/progress.log, 2026-12-01 10:57:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:52:19 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=0
2026-12-01 10:53:15 UTC  CROP  P01 P01_c01.jpg scan_box=828,34,1482,148 size=700x122 on=page.jpg
2026-12-01 10:53:16 UTC  CROP  P01 P01_c02.jpg scan_box=307,239,965,425 size=700x198 on=page.jpg
2026-12-01 10:53:17 UTC  CROP  P01 P01_c03.jpg scan_box=950,242,1646,520 size=700x280 on=page.jpg
2026-12-01 10:53:18 UTC  CROP  P01 P01_c04.jpg scan_box=694,158,896,239 size=700x281
2026-12-01 10:53:19 UTC  CROP  P02 P02_c01.jpg scan_box=601,595,930,720 size=700x266
2026-12-01 10:53:20 UTC  CROP  P02 P02_c02.jpg scan_box=1218,596,1567,691 size=700x191
2026-12-01 10:53:21 UTC  CROP  P03 P03_c01.jpg scan_box=583,685,1005,759 size=700x123
2026-12-01 10:53:22 UTC  CROP  P03 P03_c02.jpg scan_box=999,673,1628,750 size=700x86
2026-12-01 10:53:22 UTC  CROP  P04 P04_c01.jpg scan_box=661,835,1119,918 size=700x127
2026-12-01 10:53:23 UTC  CROP  P05 P05_c01.jpg scan_box=585,1009,712,1095 size=700x474
2026-12-01 10:53:24 UTC  CROP  P05 P05_c02.jpg scan_box=1095,991,1566,1086 size=700x141
2026-12-01 10:53:25 UTC  CROP  P05 P05_c03.jpg scan_box=1007,1169,1634,1378 size=700x233 on=page.jpg
2026-12-01 10:53:26 UTC  CROP  P06 P06_c01.jpg scan_box=1283,1392,1487,1467 size=700x257
2026-12-01 10:53:27 UTC  CROP  P07 P07_c01.jpg scan_box=1396,1333,1627,1455 size=700x370
2026-12-01 10:53:28 UTC  CROP  P08 P08_c01.jpg scan_box=324,1495,437,1581 size=700x533 on=G04
2026-12-01 10:53:28 UTC  CROP  P09 P09_c01.jpg scan_box=540,1513,923,1591 size=700x143 on=G04
2026-12-01 10:53:29 UTC  CROP  P10 P10_c01.jpg scan_box=937,1501,1238,1550 size=700x114 on=G04
2026-12-01 10:53:30 UTC  CROP  P12 P12_c01.jpg scan_box=1061,1585,1169,1650 size=700x421
2026-12-01 10:53:30 UTC  CROP  P13 P13_c01.jpg scan_box=1382,1642,1509,1731 size=700x491
2026-12-01 10:53:32 UTC  CROP  P14 P14_c01.jpg scan_box=1511,1676,1652,1732 size=700x278
2026-12-01 10:53:32 UTC  CROP  P15 P15_c01.jpg scan_box=663,1769,1080,1845 size=700x128
2026-12-01 10:53:33 UTC  CROP  P16 P16_c01.jpg scan_box=1513,1773,1592,1827 size=700x478
2026-12-01 10:53:34 UTC  CROP  P16 P16_c02.jpg scan_box=378,1859,450,1926 size=700x651
2026-12-01 10:53:35 UTC  CROP  P17 P17_c01.jpg scan_box=879,1848,968,1906 size=700x456
2026-12-01 10:53:35 UTC  CROP  P18 P18_c01.jpg scan_box=599,1930,730,1993 size=700x337
2026-12-01 10:53:37 UTC  CROP  P19 P19_c01.jpg scan_box=658,2003,775,2070 size=700x401
2026-12-01 10:53:38 UTC  CROP  P20 P20_c01.jpg scan_box=1072,1991,1223,2055 size=700x297
2026-12-01 10:53:39 UTC  CROP  P21 P21_c01.jpg scan_box=961,2063,1168,2123 size=700x203
2026-12-01 10:53:40 UTC  CROP  P22 P22_c01.jpg scan_box=68,1469,350,1633 size=700x407 on=page.jpg
2026-12-01 10:53:40 UTC  CROP  P22 P22_c02.jpg scan_box=102,1583,380,1750 size=700x421 on=page.jpg
2026-12-01 10:54:41 UTC  READINGS  places=22 letters=38 seen_sha256=fd02560a77c0b6587ce4e8b6492329aac71ade51a1245c412cf496da021897c5
2026-12-01 10:55:31 UTC  CROP  P02 P02_c03.jpg scan_box=1186,626,1269,681 size=700x464
2026-12-01 10:55:31 UTC  CROP  P18 P18_c02.jpg scan_box=581,1939,721,1999 size=700x300 on=G05
2026-12-01 10:57:18 UTC  APPLY  places=22 changed=5 page_sha256=9887124ff9942f2948c431a9b1d89262eeef9b25bbeb2253d66c380952233201 answers_sha256=74592aa86a6732b8146bfafe28b3a8f3e0df480f58093be9814325f19bcd419e unknown_commands=0
2026-12-01 10:57:19 UTC  DONE  all conditions hold
```
