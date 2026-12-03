# How the run worked: Q153_01_153_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q153_01_153_008

Page: cote 153, scan 8. Written by tools/done.py from out/progress.log, 2026-12-03 12:29:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 12 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 32 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 29 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:10:13 UTC  PLACES  places=39 pictures=6 his=0 placed_by_map=44
2026-12-03 12:12:15 UTC  CROP  P01 P01_c01.jpg scan_box=595,118,1343,221 size=700x96
2026-12-03 12:12:15 UTC  CROP  P02 P02_c01.jpg scan_box=1609,103,1940,250 size=700x311
2026-12-03 12:12:15 UTC  CROP  P03 P03_c01.jpg scan_box=219,249,844,356 size=700x120
2026-12-03 12:12:15 UTC  CROP  P04 P04_c01.jpg scan_box=1179,258,1450,347 size=700x230
2026-12-03 12:12:16 UTC  CROP  P05 P05_c01.jpg scan_box=1591,252,1761,350 size=700x404
2026-12-03 12:12:16 UTC  CROP  P06 P06_c01.jpg scan_box=386,488,512,594 size=700x589
2026-12-03 12:12:16 UTC  CROP  P07 P07_c01.jpg scan_box=1327,479,1561,589 size=700x329
2026-12-03 12:12:16 UTC  CROP  P08 P08_c01.jpg scan_box=1738,485,1896,594 size=700x483
2026-12-03 12:12:16 UTC  CROP  P09 P09_c01.jpg scan_box=228,608,474,705 size=700x276
2026-12-03 12:12:16 UTC  CROP  P10 P10_c01.jpg scan_box=1494,598,1944,704 size=700x165
2026-12-03 12:12:17 UTC  CROP  P11 P11_c01.jpg scan_box=287,729,427,821 size=700x460
2026-12-03 12:12:17 UTC  CROP  P12 P12_c01.jpg scan_box=1617,692,1713,786 size=700x685
2026-12-03 12:12:17 UTC  CROP  P13 P13_c01.jpg scan_box=1816,698,1920,783 size=700x572
2026-12-03 12:12:17 UTC  CROP  P14 P14_c01.jpg scan_box=1916,710,2093,800 size=700x356
2026-12-03 12:12:17 UTC  CROP  P15 P15_c01.jpg scan_box=782,819,1207,912 size=700x153
2026-12-03 12:12:17 UTC  CROP  P16 P16_c01.jpg scan_box=1173,884,1308,985 size=700x524
2026-12-03 12:12:17 UTC  CROP  P18 P18_c01.jpg scan_box=1682,918,1853,1001 size=700x340
2026-12-03 12:12:18 UTC  CROP  P20 P20_c01.jpg scan_box=1394,983,1965,1090 size=700x131
2026-12-03 12:12:18 UTC  CROP  P21 P21_c01.jpg scan_box=255,1220,481,1357 size=700x424
2026-12-03 12:12:18 UTC  CROP  P21 P21_c02.jpg scan_box=596,1208,854,1308 size=700x271
2026-12-03 12:12:18 UTC  CROP  P22 P22_c01.jpg scan_box=770,1124,1079,1221 size=700x220
2026-12-03 12:12:18 UTC  CROP  P23 P23_c01.jpg scan_box=254,1477,536,1650 size=700x429
2026-12-03 12:12:18 UTC  CROP  P23 P23_c02.jpg scan_box=606,1451,923,1627 size=700x389
2026-12-03 12:12:19 UTC  CROP  P24 P24_c01.jpg scan_box=1193,1486,1332,1551 size=700x327
2026-12-03 12:12:19 UTC  CROP  P25 P25_c01.jpg scan_box=1973,1420,2189,1513 size=700x301
2026-12-03 12:12:19 UTC  CROP  P26 P26_c01.jpg scan_box=420,1737,828,1837 size=700x172
2026-12-03 12:12:19 UTC  CROP  P27 P27_c01.jpg scan_box=1362,1858,1843,1975 size=700x170
2026-12-03 12:12:19 UTC  CROP  P28 P28_c01.jpg scan_box=1986,1854,2112,1960 size=700x589
2026-12-03 12:12:19 UTC  CROP  P29 P29_c01.jpg scan_box=372,1960,867,2067 size=700x151
2026-12-03 12:12:19 UTC  CROP  P30 P30_c01.jpg scan_box=608,2055,972,2144 size=700x171
2026-12-03 12:12:20 UTC  CROP  P32 P32_c01.jpg scan_box=1514,2032,1668,2093 size=700x277
2026-12-03 12:12:20 UTC  CROP  P33 P33_c01.jpg scan_box=1885,2021,2027,2095 size=700x365
2026-12-03 12:12:20 UTC  CROP  P34 P34_c01.jpg scan_box=1141,2082,1250,2158 size=700x488
2026-12-03 12:12:20 UTC  CROP  P38 P38_c01.jpg scan_box=1076,2166,1203,2258 size=700x507
2026-12-03 12:12:20 UTC  CROP  P39 P39_c01.jpg scan_box=1238,2172,1672,2265 size=700x150
2026-12-03 12:12:20 UTC  CROP  P40 P40_c01.jpg scan_box=1311,2259,1816,2374 size=700x159
2026-12-03 12:12:21 UTC  CROP  P41 P41_c01.jpg scan_box=1654,2372,1951,2468 size=700x226
2026-12-03 12:12:21 UTC  CROP  P42 P42_c01.jpg scan_box=603,2481,734,2592 size=700x593
2026-12-03 12:12:21 UTC  CROP  P43 P43_c01.jpg scan_box=1917,2486,2109,2572 size=700x314
2026-12-03 12:12:21 UTC  CROP  P44 P44_c01.jpg scan_box=338,2590,853,2706 size=700x158
2026-12-03 12:12:21 UTC  CROP  P47 P47_c01.jpg scan_box=73,1807,439,1978 size=700x327
2026-12-03 12:12:21 UTC  CROP  P47 P47_c02.jpg scan_box=71,1933,352,2149 size=700x538
2026-12-03 12:12:21 UTC  CROP  P47 P47_c03.jpg scan_box=79,2083,345,2262 size=700x471
2026-12-03 12:14:55 UTC  READINGS  places=39 letters=77 seen_sha256=156cd7d2c2206aae601692268571c333ad1ebd5ec8d9e976546c83b351365a7d
2026-12-03 12:17:56 UTC  CROP  X01 X01_c01.jpg scan_box=1666,1169,2112,1306 size=700x215 on=G03
2026-12-03 12:17:56 UTC  CROP  X02 X02_c01.jpg scan_box=137,1621,438,1768 size=700x342 on=M01
2026-12-03 12:17:56 UTC  CROP  X03 X03_c01.jpg scan_box=1454,1748,2063,1863 size=700x132 on=G03
2026-12-03 12:17:56 UTC  CROP  X04 X04_c01.jpg scan_box=565,933,1214,1110 size=700x191 on=page.jpg
2026-12-03 12:17:57 UTC  CROP  X05 X05_c01.jpg scan_box=670,1657,1029,1760 size=700x201 on=G03
2026-12-03 12:19:46 UTC  CROP  X06 X06_c01.jpg scan_box=1451,1542,1900,1639 size=700x151 on=G03
2026-12-03 12:19:46 UTC  CROP  X07 X07_c01.jpg scan_box=124,1779,763,1971 size=700x210 on=page.jpg
2026-12-03 12:19:46 UTC  CROP  X08 X08_c01.jpg scan_box=703,1741,1264,1857 size=700x145 on=G03
2026-12-03 12:25:10 UTC  APPLY  places=39 changed=14 page_sha256=fb45db4e174a8a48895889d527a97f3b5bffb75cbca1975b323d832e07d29ecf answers_sha256=867916f96e17158fda7bbb90c75bbddefa9a1ac13f36daffcf360e12bc0ce1bc unknown_commands=0
2026-12-03 12:25:10 UTC  DONE  all conditions hold
2026-12-03 12:29:05 UTC  DONE  all conditions hold
```
