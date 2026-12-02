# How the run worked: Q105_06_105_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_06_105_052

Page: cote 105, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 11 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 8 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 22 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:07 UTC  PLACES  places=34 pictures=3 his=0 placed_by_map=39
2026-12-02 09:12:36 UTC  CROP  P01 P01_c01.jpg scan_box=806,234,1132,464 size=700x494
2026-12-02 09:12:37 UTC  CROP  P03 P03_c01.jpg scan_box=771,806,1359,902 size=700x114
2026-12-02 09:12:37 UTC  CROP  P04 P04_c01.jpg scan_box=1255,893,1544,997 size=700x252
2026-12-02 09:12:37 UTC  CROP  P05 P05_c01.jpg scan_box=439,1102,892,1217 size=700x178 on=G02
2026-12-02 09:12:37 UTC  CROP  P06 P06_c01.jpg scan_box=1132,1126,1513,1243 size=700x215 on=G02
2026-12-02 09:12:37 UTC  CROP  P08 P08_c01.jpg scan_box=434,1326,1006,1814 size=700x597
2026-12-02 09:12:37 UTC  CROP  P08 P08_c02.jpg scan_box=998,1366,1559,1645 size=700x348
2026-12-02 09:12:38 UTC  CROP  P10 P10_c01.jpg scan_box=937,1643,1474,1717 size=700x96 on=G03
2026-12-02 09:12:38 UTC  CROP  P11 P11_c01.jpg scan_box=887,1681,1389,1770 size=700x124 on=G03
2026-12-02 09:12:38 UTC  CROP  P12 P12_c01.jpg scan_box=597,1700,1466,1812 size=700x90 on=G03
2026-12-02 09:12:38 UTC  CROP  P13 P13_c01.jpg scan_box=964,1717,1381,1785 size=700x114 on=G03
2026-12-02 09:12:38 UTC  CROP  P14 P14_c01.jpg scan_box=377,1805,805,1891 size=700x141 on=G03
2026-12-02 09:12:39 UTC  CROP  P15 P15_c01.jpg scan_box=859,1807,1368,1878 size=700x98 on=G03
2026-12-02 09:12:39 UTC  CROP  P16 P16_c01.jpg scan_box=377,1839,889,1936 size=700x133 on=G03
2026-12-02 09:12:39 UTC  CROP  P17 P17_c01.jpg scan_box=1213,1831,1457,1910 size=700x227 on=G03
2026-12-02 09:12:39 UTC  CROP  P18 P18_c01.jpg scan_box=676,1861,1484,1950 size=700x77 on=G03
2026-12-02 09:12:39 UTC  CROP  P19 P19_c01.jpg scan_box=163,1902,1474,2187 size=700x152 on=G03
2026-12-02 09:12:39 UTC  CROP  P20 P20_c01.jpg scan_box=2247,45,2476,237 size=700x587 on=G01
2026-12-02 09:12:40 UTC  CROP  P21 P21_c01.jpg scan_box=2143,230,2416,358 size=700x328 on=G01
2026-12-02 09:12:40 UTC  CROP  P24 P24_c01.jpg scan_box=2008,521,2353,764 size=700x493 on=G01
2026-12-02 09:12:40 UTC  CROP  P28 P28_c01.jpg scan_box=1794,1121,2011,1219 size=700x316 on=G02
2026-12-02 09:12:40 UTC  CROP  P29 P29_c01.jpg scan_box=1980,1116,2552,1214 size=700x120 on=G02
2026-12-02 09:12:40 UTC  CROP  P30 P30_c01.jpg scan_box=1980,1202,2554,1302 size=700x122 on=G02
2026-12-02 09:12:40 UTC  CROP  P31 P31_c01.jpg scan_box=2208,1361,2778,1759 size=700x489 on=G02
2026-12-02 09:12:41 UTC  CROP  P32 P32_c01.jpg scan_box=1636,1824,2041,1894 size=700x121
2026-12-02 09:12:41 UTC  CROP  P34 P34_c01.jpg scan_box=1944,1876,2157,1952 size=700x250
2026-12-02 09:12:41 UTC  CROP  P36 P36_c01.jpg scan_box=1960,1926,2355,2063 size=700x243
2026-12-02 09:12:41 UTC  CROP  P37 P37_c01.jpg scan_box=2623,1916,2908,2002 size=700x211
2026-12-02 09:12:41 UTC  CROP  P38 P38_c01.jpg scan_box=1580,2019,1973,2195 size=700x313
2026-12-02 09:12:41 UTC  CROP  P39 P39_c01.jpg scan_box=2589,2079,2929,2179 size=700x206
2026-12-02 09:12:42 UTC  CROP  P40 P40_c01.jpg scan_box=49,346,399,960 size=399x700 on=G01
2026-12-02 09:12:42 UTC  CROP  P41 P41_c01.jpg scan_box=46,1416,458,2002 size=492x700 on=G02
2026-12-02 09:12:42 UTC  CROP  P43 P43_c01.jpg scan_box=2430,394,3004,747 size=700x430 on=G01
2026-12-02 09:12:42 UTC  CROP  P45 P45_c01.jpg scan_box=1595,1546,2121,1836 size=700x386 on=G03
2026-12-02 09:12:42 UTC  CROP  P46 P46_c01.jpg scan_box=2632,1543,2998,1814 size=700x518 on=G03
2026-12-02 09:14:56 UTC  CROP  P05 P05_c02.jpg scan_box=698,1097,1170,1212 size=700x171 on=G02
2026-12-02 09:14:56 UTC  CROP  P38 P38_c02.jpg scan_box=1667,2019,1787,2148 size=651x700
2026-12-02 09:14:56 UTC  CROP  P40 P40_c02.jpg scan_box=0,576,441,1038 size=668x700 on=page.jpg
2026-12-02 09:14:57 UTC  CROP  P41 P41_c02.jpg scan_box=0,1666,322,2149 size=467x700 on=page.jpg
2026-12-02 09:14:57 UTC  CROP  P45 P45_c02.jpg scan_box=1515,1541,2123,1838 size=700x342 on=page.jpg
2026-12-02 09:14:57 UTC  CROP  P46 P46_c02.jpg scan_box=2590,1344,3011,1858 size=573x700 on=page.jpg
2026-12-02 09:14:57 UTC  CROP  X01 X01_c01.jpg scan_box=846,1214,1166,1321 size=700x234 on=G02
2026-12-02 09:14:57 UTC  CROP  X02 X02_c01.jpg scan_box=2582,1028,2899,1119 size=700x201 on=G02
2026-12-02 09:16:32 UTC  READINGS  places=34 letters=66 seen_sha256=e613e52c56ea21055ac4b741c49551ec99886b4fb46345cdc9883d872e19bc72
2026-12-02 09:17:43 UTC  CROP  P03 P03_c02.jpg scan_box=245,782,944,916 size=700x134
2026-12-02 09:17:43 UTC  CROP  X02 X02_c02.jpg scan_box=966,788,1400,896 size=700x174 on=G01
2026-12-02 09:17:43 UTC  CROP  X01 X01_c02.jpg scan_box=438,103,1159,205 size=700x99 on=G01
2026-12-02 09:17:43 UTC  CROP  P18 P18_c02.jpg scan_box=1089,1881,1478,1992 size=700x200 on=G03
2026-12-02 09:24:24 UTC  CROP  X03 X03_c01.jpg scan_box=1950,342,2064,430 size=700x540 on=G01
2026-12-02 09:28:31 UTC  APPLY  places=34 changed=21 page_sha256=541cdaed125dfb82902e00a172e6a4882ca97814e03362b04c3ed43dcf015dab answers_sha256=fb7d7df42fb0e4ff0780447b24be42f51160896a45917c2fff8620a1a50031a4 unknown_commands=0
2026-12-02 09:28:31 UTC  DONE  all conditions hold
2026-12-02 09:32:08 UTC  DONE  all conditions hold
```
