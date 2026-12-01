# How the run worked: FIXA101_78_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA101_78_121

Page: cote 78, scan 121. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 42 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:18:30 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=16
2026-12-01 15:19:01 UTC  CROP  P01 P01_c01.jpg scan_box=111,29,227,150 size=671x700
2026-12-01 15:19:01 UTC  CROP  P02 P02_c01.jpg scan_box=265,26,516,124 size=700x273
2026-12-01 15:19:01 UTC  CROP  P03 P03_c01.jpg scan_box=568,21,908,128 size=700x220
2026-12-01 15:19:01 UTC  CROP  P03 P03_c02.jpg scan_box=892,31,1103,128 size=700x322
2026-12-01 15:19:01 UTC  CROP  P04 P04_c01.jpg scan_box=123,133,359,229 size=700x285
2026-12-01 15:19:01 UTC  CROP  P05 P05_c01.jpg scan_box=602,134,875,316 size=700x467
2026-12-01 15:19:01 UTC  CROP  P05 P05_c02.jpg scan_box=864,133,1140,317 size=700x467
2026-12-01 15:19:01 UTC  CROP  P05 P05_c03.jpg scan_box=1127,137,1387,323 size=700x501
2026-12-01 15:19:01 UTC  CROP  P06 P06_c01.jpg scan_box=102,332,673,407 size=700x92
2026-12-01 15:19:01 UTC  CROP  P07 P07_c01.jpg scan_box=87,389,347,483 size=700x253
2026-12-01 15:19:01 UTC  CROP  P08 P08_c01.jpg scan_box=349,388,714,473 size=700x163
2026-12-01 15:19:01 UTC  CROP  P09 P09_c01.jpg scan_box=101,477,758,568 size=700x97
2026-12-01 15:19:01 UTC  CROP  P09 P09_c02.jpg scan_box=704,363,1068,484 size=700x233
2026-12-01 15:19:01 UTC  CROP  P10 P10_c01.jpg scan_box=102,577,428,674 size=700x208
2026-12-01 15:19:01 UTC  CROP  P11 P11_c01.jpg scan_box=509,564,709,746 size=700x637
2026-12-01 15:19:01 UTC  CROP  P11 P11_c02.jpg scan_box=833,570,1146,638 size=700x152
2026-12-01 15:19:02 UTC  CROP  P11 P11_c03.jpg scan_box=815,639,1304,734 size=700x136
2026-12-01 15:19:02 UTC  CROP  P11 P11_c04.jpg scan_box=1318,575,1625,715 size=700x319
2026-12-01 15:19:02 UTC  CROP  P11 P11_c05.jpg scan_box=95,802,748,1054 size=700x270 on=page.jpg
2026-12-01 15:19:02 UTC  CROP  P12 P12_c01.jpg scan_box=121,1092,386,1349 size=700x679
2026-12-01 15:19:02 UTC  CROP  P12 P12_c02.jpg scan_box=379,1091,638,1361 size=671x700
2026-12-01 15:19:02 UTC  CROP  P12 P12_c03.jpg scan_box=628,1075,889,1379 size=601x700
2026-12-01 15:19:02 UTC  CROP  P12 P12_c04.jpg scan_box=885,1075,1280,1392 size=700x562
2026-12-01 15:19:02 UTC  CROP  P13 P13_c01.jpg scan_box=625,1480,877,1547 size=700x186
2026-12-01 15:19:02 UTC  CROP  P13 P13_c02.jpg scan_box=216,1541,879,1651 size=700x116
2026-12-01 15:19:02 UTC  CROP  P13 P13_c03.jpg scan_box=214,1616,806,1750 size=700x158
2026-12-01 15:19:02 UTC  CROP  P14 P14_c01.jpg scan_box=432,1570,640,1627 size=700x192
2026-12-01 15:19:02 UTC  CROP  P15 P15_c01.jpg scan_box=267,1740,568,1927 size=700x435
2026-12-01 15:19:02 UTC  CROP  P15 P15_c02.jpg scan_box=537,1742,946,1917 size=700x300
2026-12-01 15:19:02 UTC  CROP  P16 P16_c01.jpg scan_box=1067,1892,1415,2026 size=700x270
2026-12-01 15:19:02 UTC  CROP  P17 P17_c01.jpg scan_box=985,2052,1312,2202 size=700x321
2026-12-01 15:19:02 UTC  CROP  P17 P17_c02.jpg scan_box=1309,2050,1617,2217 size=700x380
2026-12-01 15:19:02 UTC  CROP  P18 P18_c01.jpg scan_box=911,1545,1631,1713 size=700x163 on=page.jpg
2026-12-01 15:19:02 UTC  CROP  P18 P18_c02.jpg scan_box=935,1689,1639,1909 size=700x219 on=page.jpg
2026-12-01 15:19:02 UTC  CROP  P18 P18_c03.jpg scan_box=1303,2164,1491,2312 size=700x551 on=page.jpg
2026-12-01 15:19:20 UTC  CROP  P16 P16_c02.jpg scan_box=999,1895,1216,2001 size=700x342 on=G04
2026-12-01 15:19:20 UTC  CROP  P14 P14_c02.jpg scan_box=286,1737,539,1836 size=700x274 on=G03
2026-12-01 15:19:20 UTC  CROP  P18 P18_c04.jpg scan_box=1275,1582,1624,1688 size=700x213 on=G04
2026-12-01 15:19:21 UTC  CROP  P18 P18_c05.jpg scan_box=984,1655,1189,1737 size=700x280 on=G04
2026-12-01 15:19:21 UTC  CROP  P18 P18_c06.jpg scan_box=1019,1724,1540,1831 size=700x144 on=G04
2026-12-01 15:19:21 UTC  CROP  P08 P08_c02.jpg scan_box=553,388,699,485 size=700x465 on=G01
2026-12-01 15:19:21 UTC  CROP  P07 P07_c02.jpg scan_box=492,334,784,478 size=700x345 on=G01
2026-12-01 15:19:53 UTC  READINGS  places=18 letters=29 seen_sha256=82f7651586ed8d5e43ea233bf79416ddb0337103003d91e1f1dc29ff5f3f64a2
2026-12-01 15:20:24 UTC  CROP  P09 P09_c03.jpg scan_box=746,376,860,448 size=700x442
2026-12-01 15:20:24 UTC  CROP  P10 P10_c02.jpg scan_box=896,399,1063,467 size=700x285
2026-12-01 15:20:24 UTC  CROP  P11 P11_c06.jpg scan_box=838,550,994,653 size=700x462
2026-12-01 15:20:24 UTC  CROP  P12 P12_c05.jpg scan_box=189,1235,313,1351 size=700x655
2026-12-01 15:20:24 UTC  CROP  P15 P15_c03.jpg scan_box=404,1749,501,1841 size=700x664
2026-12-01 15:20:24 UTC  CROP  P18 P18_c07.jpg scan_box=981,1663,1172,1724 size=700x224 on=G04
2026-12-01 15:21:45 UTC  APPLY  places=18 changed=3 page_sha256=5fef729c845fc12b2670f9e987503a76df5738346b096456c7cd8c3df2c7d2b2 answers_sha256=88b12abf70e0a10ba2423c9ede994f01414370a0d6b3625df2fb1e5b5f88b3ec unknown_commands=0
2026-12-01 15:21:45 UTC  DONE  all conditions hold
2026-12-01 15:43:57 UTC  DONE  all conditions hold
```
