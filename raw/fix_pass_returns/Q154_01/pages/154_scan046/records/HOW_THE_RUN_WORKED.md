# How the run worked: Q154_01_154_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q154_01_154_046

Page: cote 154, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 08:54:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 54 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 54 |
| steps 3 and 4, cut with crop.py | 11 |
| crops refused (the page's crops used up) | 0 |

## Places

54 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 11 |
| open | 24 |

| decided by | places |
|---|---|
| INK | 22 |
| PAGE | 6 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 27 |
| low | 8 |
| medium | 19 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 43 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:07 UTC  PLACES  places=54 pictures=5 his=0 placed_by_map=51
2026-12-02 08:12:27 UTC  CROP  P01 P01_c01.jpg scan_box=200,56,471,151 size=700x245
2026-12-02 08:12:27 UTC  CROP  P04 P04_c01.jpg scan_box=1046,167,1328,360 size=700x479
2026-12-02 08:12:27 UTC  CROP  P05 P05_c01.jpg scan_box=275,507,566,630 size=700x296
2026-12-02 08:12:27 UTC  CROP  P06 P06_c01.jpg scan_box=512,555,1139,734 size=700x200
2026-12-02 08:12:28 UTC  CROP  P07 P07_c01.jpg scan_box=261,696,336,776 size=656x700
2026-12-02 08:12:28 UTC  CROP  P08 P08_c01.jpg scan_box=827,696,1125,798 size=700x240
2026-12-02 08:12:28 UTC  CROP  P09 P09_c01.jpg scan_box=1509,746,1748,828 size=700x240
2026-12-02 08:12:28 UTC  CROP  P10 P10_c01.jpg scan_box=255,755,1027,897 size=700x129 on=G02
2026-12-02 08:12:28 UTC  CROP  P11 P11_c01.jpg scan_box=799,858,1432,977 size=700x132
2026-12-02 08:12:29 UTC  CROP  P13 P13_c01.jpg scan_box=908,1069,1176,1170 size=700x264
2026-12-02 08:12:29 UTC  CROP  P14 P14_c01.jpg scan_box=215,1150,709,1271 size=700x171
2026-12-02 08:12:29 UTC  CROP  P15 P15_c01.jpg scan_box=938,1144,1090,1269 size=700x576
2026-12-02 08:12:29 UTC  CROP  P18 P18_c01.jpg scan_box=283,1431,967,1585 size=700x158 on=G03
2026-12-02 08:12:29 UTC  CROP  P19 P19_c01.jpg scan_box=813,1423,1124,1564 size=700x317 on=G03
2026-12-02 08:12:29 UTC  CROP  P20 P20_c01.jpg scan_box=646,1569,944,1696 size=700x298 on=G03
2026-12-02 08:12:29 UTC  CROP  P21 P21_c01.jpg scan_box=123,1646,608,1778 size=700x191 on=G04
2026-12-02 08:12:30 UTC  CROP  P22 P22_c01.jpg scan_box=630,1605,1283,1759 size=700x165 on=G04
2026-12-02 08:12:30 UTC  CROP  P23 P23_c01.jpg scan_box=1375,1625,1599,1715 size=700x281 on=G04
2026-12-02 08:12:30 UTC  CROP  P24 P24_c01.jpg scan_box=526,1788,1382,1951 size=700x133 on=G04
2026-12-02 08:12:30 UTC  CROP  P25 P25_c01.jpg scan_box=761,2047,1108,2172 size=700x252 on=G04
2026-12-02 08:13:06 UTC  CROP  P07 P07_c02.jpg scan_box=206,697,268,776 size=549x700
2026-12-02 08:13:07 UTC  CROP  P14 P14_c02.jpg scan_box=1438,1067,1585,1178 size=700x529
2026-12-02 08:13:07 UTC  CROP  P25 P25_c02.jpg scan_box=350,2101,789,2186 size=700x136 on=G04
2026-12-02 08:13:07 UTC  CROP  P26 P26_c01.jpg scan_box=1931,83,2186,207 size=700x340 on=G01
2026-12-02 08:13:07 UTC  CROP  P28 P28_c01.jpg scan_box=2433,290,2732,386 size=700x225 on=G01
2026-12-02 08:13:07 UTC  CROP  P29 P29_c01.jpg scan_box=2080,379,2195,479 size=700x609 on=G01
2026-12-02 08:13:07 UTC  CROP  P30 P30_c01.jpg scan_box=2267,393,2392,493 size=700x560 on=G01
2026-12-02 08:13:08 UTC  CROP  P31 P31_c01.jpg scan_box=2570,494,2930,591 size=700x189 on=G01
2026-12-02 08:13:08 UTC  CROP  P32 P32_c01.jpg scan_box=2007,555,2077,653 size=500x700 on=G01
2026-12-02 08:13:08 UTC  CROP  P35 P35_c01.jpg scan_box=2324,830,2558,953 size=700x368 on=G02
2026-12-02 08:13:08 UTC  CROP  P36 P36_c01.jpg scan_box=2334,918,2538,1023 size=700x360 on=G02
2026-12-02 08:13:08 UTC  CROP  P37 P37_c01.jpg scan_box=2439,971,2578,1092 size=700x609 on=G02
2026-12-02 08:13:08 UTC  CROP  P38 P38_c01.jpg scan_box=2656,983,2931,1098 size=700x293 on=G02
2026-12-02 08:13:09 UTC  CROP  P39 P39_c01.jpg scan_box=2402,1029,2554,1134 size=700x484 on=G02
2026-12-02 08:13:09 UTC  CROP  P40 P40_c01.jpg scan_box=1879,1284,2112,1371 size=700x261 on=G03
2026-12-02 08:13:09 UTC  CROP  P41 P41_c01.jpg scan_box=2231,1278,2530,1377 size=700x232 on=G03
2026-12-02 08:13:09 UTC  CROP  P42 P42_c01.jpg scan_box=2261,1475,2630,1589 size=700x216 on=G03
2026-12-02 08:13:09 UTC  CROP  P44 P44_c01.jpg scan_box=1560,1077,1803,1305 size=700x657 on=G02
2026-12-02 08:13:09 UTC  CROP  P45 P45_c01.jpg scan_box=1633,1089,1801,1293 size=576x700 on=G02
2026-12-02 08:13:10 UTC  CROP  P47 P47_c01.jpg scan_box=1669,1168,1748,1243 size=700x665 on=G02
2026-12-02 08:13:10 UTC  CROP  P48 P48_c01.jpg scan_box=1693,1226,1811,1313 size=700x516 on=G02
2026-12-02 08:13:10 UTC  CROP  P49 P49_c01.jpg scan_box=1669,1250,1835,1355 size=700x443 on=G02
2026-12-02 08:13:39 UTC  CROP  P51 P51_c01.jpg scan_box=2544,1776,2838,1865 size=700x212
2026-12-02 08:13:39 UTC  CROP  P52 P52_c01.jpg scan_box=2556,1833,2944,1935 size=700x184 on=G04
2026-12-02 08:13:39 UTC  CROP  P53 P53_c01.jpg scan_box=2399,1969,2941,2046 size=700x99
2026-12-02 08:13:39 UTC  CROP  P54 P54_c01.jpg scan_box=1990,2047,2545,2118 size=700x90
2026-12-02 08:13:39 UTC  CROP  P55 P55_c01.jpg scan_box=2551,2039,2828,2123 size=700x212
2026-12-02 08:13:39 UTC  CROP  P56 P56_c01.jpg scan_box=2430,2145,2708,2203 size=700x146
2026-12-02 08:13:39 UTC  CROP  P57 P57_c01.jpg scan_box=2697,2142,2952,2191 size=700x135
2026-12-02 08:13:40 UTC  CROP  P58 P58_c01.jpg scan_box=2580,2168,2887,2214 size=700x105
2026-12-02 08:13:40 UTC  CROP  P59 P59_c01.jpg scan_box=84,2158,138,2216 size=652x700 on=G04
2026-12-02 08:13:40 UTC  CROP  P60 P60_c01.jpg scan_box=38,828,610,1124 size=700x362 on=G02
2026-12-02 08:13:40 UTC  CROP  P61 P61_c01.jpg scan_box=1485,275,1905,686 size=700x685 on=M01
2026-12-02 08:13:40 UTC  CROP  P62 P62_c01.jpg scan_box=1510,1337,1907,1679 size=700x603 on=G03
2026-12-02 08:15:34 UTC  READINGS  places=54 letters=104 seen_sha256=0f1028ddb96d05ab578a156d9aa3e0914c3529b8e0d6e56d7b340754b998e3fc
2026-12-02 08:15:56 UTC  CROP  P19 P19_c02.jpg scan_box=1157,1433,1527,1608 size=700x331 on=G03
2026-12-02 08:15:56 UTC  CROP  P34 P34_c01.jpg scan_box=2521,661,2653,754 size=700x493 on=G02
2026-12-02 08:15:56 UTC  CROP  P61 P61_c02.jpg scan_box=1495,1349,1909,1664 size=700x533 on=G03
2026-12-02 08:15:56 UTC  CROP  P62 P62_c02.jpg scan_box=1457,529,1950,935 size=700x576 on=M01
2026-12-02 08:19:35 UTC  CROP  X01 X01_c01.jpg scan_box=282,498,557,623 size=700x318 on=G01
2026-12-02 08:19:35 UTC  CROP  X02 X02_c01.jpg scan_box=1158,701,1337,799 size=700x383 on=G01
2026-12-02 08:19:36 UTC  CROP  X03 X03_c01.jpg scan_box=2691,199,2891,304 size=700x368 on=G01
2026-12-02 08:19:36 UTC  CROP  X04 X04_c01.jpg scan_box=2463,1283,2900,1396 size=700x181 on=G02
2026-12-02 08:19:36 UTC  CROP  X05 X05_c01.jpg scan_box=2430,1972,2660,2046 size=700x225 on=G04
2026-12-02 08:19:36 UTC  CROP  X06 X06_c01.jpg scan_box=2236,2042,2422,2123 size=700x305 on=G04
2026-12-02 08:19:36 UTC  CROP  X07 X07_c01.jpg scan_box=2234,2137,2512,2198 size=700x154 on=G04
2026-12-02 08:23:00 UTC  APPLY-STOPPED  out/extra.tsv, row 1: the text under `before` stands 0 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 08:23:21 UTC  APPLY  places=54 changed=43 page_sha256=1c20c1648df159bc2e241c9f047bb5a26b9cecb190237f77ba426275621a0d72 answers_sha256=6530b3b8707d424d85b78699f9a69ac048b6ca7a797be6b1e8f1381567fd2fd0 unknown_commands=0
2026-12-02 08:23:21 UTC  DONE  all conditions hold
2026-12-02 08:54:47 UTC  DONE  all conditions hold
```
