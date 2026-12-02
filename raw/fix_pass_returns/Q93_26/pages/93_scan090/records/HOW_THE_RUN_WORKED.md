# How the run worked: Q93_26_93_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_26_93_090

Page: cote 93, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 46 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 56 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

46 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 12 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 7 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 29 |
| low | 7 |
| medium | 10 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 29 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:54 UTC  PLACES  places=46 pictures=6 his=0 placed_by_map=54
2026-12-02 08:35:55 UTC  CROP  P01 P01_c01.jpg scan_box=243,36,851,161 size=700x144 on=page.jpg
2026-12-02 08:35:55 UTC  CROP  P01 P01_c02.jpg scan_box=728,44,1358,229 size=700x206
2026-12-02 08:35:56 UTC  CROP  P02 P02_c01.jpg scan_box=275,227,995,414 size=700x182
2026-12-02 08:35:57 UTC  CROP  P02 P02_c02.jpg scan_box=275,376,1020,512 size=700x128
2026-12-02 08:35:57 UTC  CROP  P02 P02_c03.jpg scan_box=275,474,1034,667 size=700x178
2026-12-02 08:35:58 UTC  CROP  P03 P03_c01.jpg scan_box=1204,665,1422,751 size=700x276 on=G02
2026-12-02 08:35:58 UTC  CROP  P04 P04_c01.jpg scan_box=530,744,632,802 size=700x398 on=G02
2026-12-02 08:35:58 UTC  CROP  P05 P05_c01.jpg scan_box=333,807,629,888 size=700x192 on=G02
2026-12-02 08:35:59 UTC  CROP  P07 P07_c01.jpg scan_box=708,885,897,978 size=700x344 on=G02
2026-12-02 08:35:59 UTC  CROP  P08 P08_c01.jpg scan_box=535,953,919,1044 size=700x166 on=G03
2026-12-02 08:35:59 UTC  CROP  P08 P08_c02.jpg scan_box=1051,959,1463,1038 size=700x134 on=G03
2026-12-02 08:36:00 UTC  CROP  P10 P10_c01.jpg scan_box=619,1253,1282,1345 size=700x97 on=G04
2026-12-02 08:36:00 UTC  CROP  P12 P12_c01.jpg scan_box=423,1462,692,1530 size=700x177 on=G05
2026-12-02 08:36:00 UTC  CROP  P13 P13_c01.jpg scan_box=730,1531,919,1621 size=700x333 on=G05
2026-12-02 08:36:00 UTC  CROP  P15 P15_c01.jpg scan_box=392,1608,542,1693 size=700x397 on=G05
2026-12-02 08:36:01 UTC  CROP  P16 P16_c01.jpg scan_box=739,1622,917,1684 size=700x244 on=G05
2026-12-02 08:36:01 UTC  CROP  P17 P17_c01.jpg scan_box=969,1591,1441,1691 size=700x148 on=G05
2026-12-02 08:36:01 UTC  CROP  P18 P18_c01.jpg scan_box=1025,1691,1205,1768 size=700x299 on=G05
2026-12-02 08:36:01 UTC  CROP  P19 P19_c01.jpg scan_box=383,1778,626,1848 size=700x202 on=G06
2026-12-02 08:36:02 UTC  CROP  P20 P20_c01.jpg scan_box=761,1765,995,1842 size=700x230 on=G06
2026-12-02 08:36:02 UTC  CROP  P21 P21_c01.jpg scan_box=950,1925,1477,2020 size=700x126 on=G06
2026-12-02 08:36:02 UTC  CROP  P23 P23_c01.jpg scan_box=474,2084,1496,2173 size=700x61 on=G06
2026-12-02 08:36:45 UTC  CROP  P24 P24_c01.jpg scan_box=1804,49,1939,443 size=240x700 on=G01
2026-12-02 08:36:45 UTC  CROP  P25 P25_c01.jpg scan_box=1818,494,1944,557 size=700x350 on=G02
2026-12-02 08:36:45 UTC  CROP  P26 P26_c01.jpg scan_box=1647,546,1932,636 size=700x221 on=G02
2026-12-02 08:36:45 UTC  CROP  P28 P28_c01.jpg scan_box=1933,652,2492,742 size=700x113 on=G02
2026-12-02 08:36:46 UTC  CROP  P30 P30_c01.jpg scan_box=2497,713,2799,797 size=700x195 on=G02
2026-12-02 08:36:46 UTC  CROP  P31 P31_c01.jpg scan_box=1764,768,2311,866 size=700x125 on=G02
2026-12-02 08:36:46 UTC  CROP  P32 P32_c01.jpg scan_box=2063,801,2541,923 size=700x179 on=G02
2026-12-02 08:36:46 UTC  CROP  P33 P33_c01.jpg scan_box=1804,913,2202,988 size=700x132 on=G03
2026-12-02 08:36:46 UTC  CROP  P34 P34_c01.jpg scan_box=1661,963,1861,1050 size=700x304 on=G03
2026-12-02 08:36:46 UTC  CROP  P35 P35_c01.jpg scan_box=2403,951,2859,1043 size=700x141 on=G03
2026-12-02 08:36:47 UTC  CROP  P36 P36_c01.jpg scan_box=1836,1026,2533,1137 size=700x111 on=G03
2026-12-02 08:36:47 UTC  CROP  P36 P36_c02.jpg scan_box=1870,1132,2683,1240 size=700x93 on=G03
2026-12-02 08:36:47 UTC  CROP  P37 P37_c01.jpg scan_box=2580,1255,2945,1398 size=700x274
2026-12-02 08:36:47 UTC  CROP  P38 P38_c01.jpg scan_box=1922,1313,2030,1425 size=675x700
2026-12-02 08:36:47 UTC  CROP  P39 P39_c01.jpg scan_box=2002,1340,2244,1417 size=700x223
2026-12-02 08:36:47 UTC  CROP  P40 P40_c01.jpg scan_box=2204,1395,2494,1472 size=700x186
2026-12-02 08:36:48 UTC  CROP  P44 P44_c01.jpg scan_box=2062,1533,2223,1614 size=700x352
2026-12-02 08:36:48 UTC  CROP  P45 P45_c01.jpg scan_box=2225,1542,2379,1617 size=700x341
2026-12-02 08:36:48 UTC  CROP  P46 P46_c01.jpg scan_box=2228,1605,2426,1668 size=700x223
2026-12-02 08:36:48 UTC  CROP  P48 P48_c01.jpg scan_box=2445,1634,2790,1723 size=700x181
2026-12-02 08:36:48 UTC  CROP  P50 P50_c01.jpg scan_box=1861,1751,2297,1846 size=700x153
2026-12-02 08:36:49 UTC  CROP  P51 P51_c01.jpg scan_box=1976,1928,2391,2018 size=700x152
2026-12-02 08:36:49 UTC  CROP  P52 P52_c01.jpg scan_box=1683,1995,1879,2067 size=700x257
2026-12-02 08:36:49 UTC  CROP  P53 P53_c01.jpg scan_box=2205,1986,2601,2066 size=700x141
2026-12-02 08:36:49 UTC  CROP  P54 P54_c01.jpg scan_box=2091,2052,2481,2124 size=700x129
2026-12-02 08:36:49 UTC  CROP  P55 P55_c01.jpg scan_box=1949,2099,2594,2201 size=700x111
2026-12-02 08:36:50 UTC  CROP  P55 P55_c02.jpg scan_box=2648,2081,2871,2202 size=700x380
2026-12-02 08:36:50 UTC  CROP  P56 P56_c01.jpg scan_box=1130,254,1644,509 size=700x347
2026-12-02 08:36:50 UTC  CROP  P58 P58_c01.jpg scan_box=1882,41,2510,239 size=700x221
2026-12-02 08:36:50 UTC  CROP  P60 P60_c01.jpg scan_box=2863,2061,2993,2181 size=700x646
2026-12-02 08:37:47 UTC  CROP  P01 P01_c03.jpg scan_box=243,41,446,161 size=700x414 on=page.jpg
2026-12-02 08:37:47 UTC  CROP  P02 P02_c04.jpg scan_box=502,441,974,574 size=700x197
2026-12-02 08:37:47 UTC  CROP  P60 P60_c02.jpg scan_box=2941,2146,2993,2212 size=552x700 on=G06
2026-12-02 08:38:36 UTC  CROP  P36 P36_c03.jpg scan_box=2242,1132,2330,1212 size=700x636 on=G03
2026-12-02 08:40:06 UTC  READINGS  places=46 letters=89 seen_sha256=a785f8811c3a3a0e33e78c1c70ccfb993e0f739ad7da0ed35dddcee52f030476
2026-12-02 08:43:51 UTC  CROP  X01 X01_c01.jpg scan_box=1376,297,1469,409 size=581x700 on=G01
2026-12-02 08:43:51 UTC  CROP  X02 X02_c01.jpg scan_box=690,1172,809,1253 size=700x476 on=G03
2026-12-02 08:46:32 UTC  APPLY  places=46 changed=27 page_sha256=ab3aa34dffe3e62f4fc4f04e62209576cf998b41459e945873aa51d49c2daebc answers_sha256=96ead6c10c6bfb9e82cfd4841b237afdc165307c56647c8d43e4047e999e7cda unknown_commands=0
2026-12-02 08:46:32 UTC  DONE  all conditions hold
2026-12-02 08:51:42 UTC  CROP  X04 X04_c01.jpg scan_box=2595,1951,2681,2039 size=684x700 on=G06
2026-12-02 08:52:29 UTC  APPLY  places=46 changed=29 page_sha256=9141d8288abab87ec85c836fb06c3b9aac2582726e7f220f2689bd611db5de73 answers_sha256=ae9b59b8e8acaf65b230e74ffa08b4aff93c185e0a3d4fbc9bf5c99043d282c2 unknown_commands=0
2026-12-02 08:52:29 UTC  DONE  all conditions hold
2026-12-02 09:02:58 UTC  APPLY  places=46 changed=29 page_sha256=733b10292cc1119e29ce61bb9e45b88fb8293ca3c90b322a5eb0a2e154fa3eab answers_sha256=bddacbe7ece5bbeb84da6a6a041e6b1528a22307668437795904aa2ce3f9b4b6 unknown_commands=0
2026-12-02 09:02:58 UTC  DONE  all conditions hold
2026-12-02 09:06:40 UTC  DONE  all conditions hold
```
