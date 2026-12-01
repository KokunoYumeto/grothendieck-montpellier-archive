# How the run worked: FIXB02_70_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_016

Page: cote 70, scan 16. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:20 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=15
2026-12-01 15:10:39 UTC  CROP  P01 P01_c01.jpg scan_box=337,132,620,260 size=700x317
2026-12-01 15:10:39 UTC  CROP  P01 P01_c02.jpg scan_box=244,35,907,149 size=700x120
2026-12-01 15:10:39 UTC  CROP  P01 P01_c03.jpg scan_box=855,26,1623,144 size=700x108
2026-12-01 15:10:39 UTC  CROP  P02 P02_c01.jpg scan_box=608,353,843,430 size=700x229
2026-12-01 15:10:39 UTC  CROP  P03 P03_c01.jpg scan_box=234,438,302,514 size=626x700
2026-12-01 15:10:40 UTC  CROP  P04 P04_c01.jpg scan_box=1082,404,1327,499 size=700x271
2026-12-01 15:10:40 UTC  CROP  P05 P05_c01.jpg scan_box=665,555,1028,652 size=700x187
2026-12-01 15:10:40 UTC  CROP  P06 P06_c01.jpg scan_box=657,692,751,763 size=700x529
2026-12-01 15:10:40 UTC  CROP  P07 P07_c01.jpg scan_box=247,783,491,916 size=700x382
2026-12-01 15:10:40 UTC  CROP  P08 P08_c01.jpg scan_box=1395,733,1506,866 size=584x700
2026-12-01 15:10:40 UTC  CROP  P09 P09_c01.jpg scan_box=694,972,837,1040 size=700x333 on=G03
2026-12-01 15:10:40 UTC  CROP  P10 P10_c01.jpg scan_box=776,1029,1137,1097 size=700x132
2026-12-01 15:10:40 UTC  CROP  P10 P10_c02.jpg scan_box=613,1561,775,1651 size=700x389
2026-12-01 15:10:40 UTC  CROP  P10 P10_c03.jpg scan_box=374,1443,851,1548 size=700x154
2026-12-01 15:10:40 UTC  CROP  P11 P11_c01.jpg scan_box=275,1667,1027,1811 size=700x134 on=page.jpg
2026-12-01 15:10:40 UTC  CROP  P12 P12_c01.jpg scan_box=684,1669,785,1742 size=700x506
2026-12-01 15:10:40 UTC  CROP  P13 P13_c01.jpg scan_box=332,1831,427,1899 size=700x501
2026-12-01 15:10:40 UTC  CROP  P14 P14_c01.jpg scan_box=672,1719,989,1966 size=700x545
2026-12-01 15:10:40 UTC  CROP  P14 P14_c02.jpg scan_box=984,1723,1386,1989 size=700x463
2026-12-01 15:10:40 UTC  CROP  P14 P14_c03.jpg scan_box=1000,1970,1408,2137 size=700x287
2026-12-01 15:10:40 UTC  CROP  P14 P14_c04.jpg scan_box=1367,1730,1563,2111 size=360x700
2026-12-01 15:10:40 UTC  CROP  P14 P14_c05.jpg scan_box=283,1719,739,2091 size=700x571 on=page.jpg
2026-12-01 15:10:40 UTC  CROP  P15 P15_c01.jpg scan_box=239,2197,744,2285 size=700x122
2026-12-01 15:10:41 UTC  CROP  P15 P15_c02.jpg scan_box=743,2202,1414,2265 size=700x66
2026-12-01 15:10:41 UTC  CROP  P15 P15_c03.jpg scan_box=633,2257,1672,2308 size=700x34
2026-12-01 15:10:41 UTC  CROP  P15 P15_c04.jpg scan_box=726,2299,1657,2350 size=700x38
2026-12-01 15:11:00 UTC  CROP  P15 P15_c05.jpg scan_box=636,2258,1183,2308 size=700x64
2026-12-01 15:11:00 UTC  CROP  P15 P15_c06.jpg scan_box=1163,2263,1662,2311 size=700x67
2026-12-01 15:11:00 UTC  CROP  P15 P15_c07.jpg scan_box=717,2305,1211,2356 size=700x72
2026-12-01 15:11:00 UTC  CROP  P15 P15_c08.jpg scan_box=1206,2296,1657,2356 size=700x93
2026-12-01 15:11:00 UTC  CROP  P14 P14_c06.jpg scan_box=487,1816,680,1902 size=700x312 on=G04
2026-12-01 15:11:00 UTC  CROP  P14 P14_c07.jpg scan_box=1390,2100,1557,2170 size=700x293
2026-12-01 15:11:00 UTC  CROP  P01 P01_c04.jpg scan_box=669,158,1272,238 size=700x93
2026-12-01 15:11:36 UTC  READINGS  places=15 letters=22 seen_sha256=5451f3084a43ea6e0266a2d25a856ec8f4703c23f1633e94d9ff52cec8d0b702
2026-12-01 15:11:55 UTC  CROP  P10 P10_c04.jpg scan_box=476,1088,621,1180 size=700x444
2026-12-01 15:11:55 UTC  CROP  P14 P14_c08.jpg scan_box=983,1839,1227,1915 size=700x218
2026-12-01 15:11:55 UTC  CROP  P14 P14_c09.jpg scan_box=629,1962,809,2079 size=700x455
2026-12-01 15:11:55 UTC  CROP  P15 P15_c09.jpg scan_box=451,2203,529,2269 size=700x592
2026-12-01 15:11:56 UTC  CROP  P07 P07_c02.jpg scan_box=338,800,438,896 size=700x672
2026-12-01 15:13:06 UTC  APPLY  places=15 changed=7 page_sha256=49de8feca4312d7f35b2e70bc6658a41f17bff43e2bcd031a279fbc21afa658d answers_sha256=b9e06354bd3a77f9ac54b7f199091d8134a7d3e8ef79da1d54010e1e9cb4e0ee unknown_commands=0
2026-12-01 15:13:07 UTC  DONE  all conditions hold
2026-12-01 15:38:32 UTC  DONE  all conditions hold
```
