# How the run worked: P84_09_84_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_09_84_050

Page: cote 84, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 08:28:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:15:26 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=33
2026-12-02 08:18:10 UTC  CROP  P01 P01_c01.jpg scan_box=473,56,1051,142 size=700x104
2026-12-02 08:18:10 UTC  CROP  P03 P03_c01.jpg scan_box=462,251,717,327 size=700x209
2026-12-02 08:18:10 UTC  CROP  P04 P04_c01.jpg scan_box=503,315,897,420 size=700x187
2026-12-02 08:18:10 UTC  CROP  P05 P05_c01.jpg scan_box=598,408,1129,542 size=700x177
2026-12-02 08:18:11 UTC  CROP  P06 P06_c01.jpg scan_box=900,539,1209,623 size=700x190
2026-12-02 08:18:11 UTC  CROP  P08 P08_c01.jpg scan_box=1505,452,1673,634 size=646x700
2026-12-02 08:18:11 UTC  CROP  P10 P10_c01.jpg scan_box=1248,830,1414,918 size=700x371
2026-12-02 08:18:11 UTC  CROP  P11 P11_c01.jpg scan_box=1213,929,1433,1051 size=700x388
2026-12-02 08:18:11 UTC  CROP  P12 P12_c01.jpg scan_box=538,1136,621,1208 size=700x607
2026-12-02 08:18:11 UTC  CROP  P15 P15_c01.jpg scan_box=1280,1283,1482,1389 size=700x367
2026-12-02 08:18:12 UTC  CROP  P16 P16_c01.jpg scan_box=1280,1382,1377,1438 size=700x404
2026-12-02 08:18:12 UTC  CROP  P17 P17_c01.jpg scan_box=1370,1361,1534,1448 size=700x371
2026-12-02 08:18:12 UTC  CROP  P19 P19_c01.jpg scan_box=380,1458,616,1607 size=700x442
2026-12-02 08:18:12 UTC  CROP  P19 P19_c02.jpg scan_box=828,1447,1197,1684 size=700x450
2026-12-02 08:18:12 UTC  CROP  P20 P20_c01.jpg scan_box=327,1569,704,1668 size=700x184
2026-12-02 08:18:12 UTC  CROP  P21 P21_c01.jpg scan_box=208,1732,585,1849 size=700x217
2026-12-02 08:18:12 UTC  CROP  P21 P21_c02.jpg scan_box=875,1718,1561,1878 size=700x163
2026-12-02 08:18:13 UTC  CROP  P21 P21_c03.jpg scan_box=407,1823,747,1963 size=700x288
2026-12-02 08:18:13 UTC  CROP  P22 P22_c01.jpg scan_box=1239,1870,1363,1949 size=700x446
2026-12-02 08:18:13 UTC  CROP  P23 P23_c01.jpg scan_box=1478,1858,1603,1935 size=700x431
2026-12-02 08:18:13 UTC  CROP  P24 P24_c01.jpg scan_box=1338,1919,1591,2008 size=700x246
2026-12-02 08:18:13 UTC  CROP  P25 P25_c01.jpg scan_box=518,1965,655,2062 size=700x496
2026-12-02 08:18:13 UTC  CROP  P26 P26_c01.jpg scan_box=692,1963,804,2054 size=700x569
2026-12-02 08:18:14 UTC  CROP  P27 P27_c01.jpg scan_box=881,1963,1071,2067 size=700x383
2026-12-02 08:18:14 UTC  CROP  P28 P28_c01.jpg scan_box=115,2081,387,2176 size=700x244
2026-12-02 08:18:14 UTC  CROP  P29 P29_c01.jpg scan_box=458,2073,700,2174 size=700x292
2026-12-02 08:18:14 UTC  CROP  P30 P30_c01.jpg scan_box=800,2130,957,2232 size=700x455
2026-12-02 08:18:14 UTC  CROP  P31 P31_c01.jpg scan_box=999,2129,1173,2234 size=700x422
2026-12-02 08:18:14 UTC  CROP  P32 P32_c01.jpg scan_box=822,2215,953,2321 size=700x566
2026-12-02 08:18:15 UTC  CROP  P33 P33_c01.jpg scan_box=1075,2214,1481,2347 size=700x229
2026-12-02 08:18:15 UTC  CROP  P34 P34_c01.jpg scan_box=1333,1443,1667,1553 size=700x231 on=G04
2026-12-02 08:18:15 UTC  CROP  P35 P35_c01.jpg scan_box=18,1854,281,2084 size=700x612
2026-12-02 08:18:15 UTC  CROP  P36 P36_c01.jpg scan_box=1257,1999,1676,2236 size=700x396 on=G05
2026-12-02 08:18:15 UTC  CROP  P37 P37_c01.jpg scan_box=981,1776,1668,1882 size=700x108 on=G05
2026-12-02 08:20:42 UTC  CROP  P08 P08_c02.jpg scan_box=1401,522,1621,623 size=700x321 on=G01
2026-12-02 08:20:42 UTC  CROP  P20 P20_c02.jpg scan_box=571,1562,694,1658 size=700x546
2026-12-02 08:21:53 UTC  READINGS  places=31 letters=59 seen_sha256=91bb3a9e5948fad8904f180547fa30e3846e4d9d6fbaf0de75c769bbe558150e
2026-12-02 08:24:20 UTC  CROP  P12 P12_c02.jpg scan_box=1169,1038,1601,1128 size=700x146
2026-12-02 08:28:18 UTC  APPLY  places=31 changed=12 page_sha256=cd795ec6aa15b700c5aed2b52adeb11c17e071bc53f14dd2da2550d3868e1050 answers_sha256=03313bf7b61cb87f0df55ea01718eab30d7f897c6be428ac1fbfd8f2a65dee2d unknown_commands=0
2026-12-02 08:28:18 UTC  DONE  all conditions hold
```
