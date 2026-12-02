# How the run worked: Q93_31_93_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_31_93_121

Page: cote 93, scan 121. Written by tools/done.py from out/progress.log, 2026-12-02 09:33:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 45 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 13 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 25 |
| low | 2 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 34 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: X02 (none (G06 x0.88)).

## The log

```
2026-12-02 09:06:25 UTC  PLACES  places=39 pictures=6 his=0 placed_by_map=50
2026-12-02 09:08:06 UTC  CROP  P01 P01_c01.jpg scan_box=751,43,1022,132 size=700x230
2026-12-02 09:08:07 UTC  CROP  P02 P02_c01.jpg scan_box=988,14,1280,132 size=700x283
2026-12-02 09:08:07 UTC  CROP  P03 P03_c01.jpg scan_box=776,114,1320,191 size=700x99
2026-12-02 09:08:07 UTC  CROP  P06 P06_c01.jpg scan_box=545,317,913,437 size=700x228
2026-12-02 09:08:07 UTC  CROP  P07 P07_c01.jpg scan_box=401,559,924,667 size=700x145
2026-12-02 09:08:07 UTC  CROP  P07 P07_c02.jpg scan_box=504,677,915,749 size=700x123
2026-12-02 09:08:07 UTC  CROP  P08 P08_c01.jpg scan_box=929,726,1374,833 size=700x168
2026-12-02 09:08:08 UTC  CROP  P09 P09_c01.jpg scan_box=497,878,975,982 size=700x152 on=G03
2026-12-02 09:08:08 UTC  CROP  P11 P11_c01.jpg scan_box=577,1027,751,1116 size=700x358 on=G03
2026-12-02 09:08:08 UTC  CROP  P13 P13_c01.jpg scan_box=601,1167,761,1252 size=700x372 on=G03
2026-12-02 09:08:08 UTC  CROP  P14 P14_c01.jpg scan_box=933,1151,1301,1244 size=700x177 on=G03
2026-12-02 09:08:08 UTC  CROP  P15 P15_c01.jpg scan_box=629,1218,813,1330 size=700x426 on=G04
2026-12-02 09:08:09 UTC  CROP  P16 P16_c01.jpg scan_box=720,1368,978,1446 size=700x212 on=G04
2026-12-02 09:08:09 UTC  CROP  P17 P17_c01.jpg scan_box=306,1443,813,1522 size=700x109 on=G04
2026-12-02 09:08:09 UTC  CROP  P19 P19_c01.jpg scan_box=602,1547,953,1760 size=700x425 on=G05
2026-12-02 09:08:09 UTC  CROP  P20 P20_c01.jpg scan_box=649,1696,1297,1818 size=700x132 on=G05
2026-12-02 09:08:09 UTC  CROP  P21 P21_c01.jpg scan_box=317,1776,735,1887 size=700x186 on=G05
2026-12-02 09:08:09 UTC  CROP  P22 P22_c01.jpg scan_box=842,1780,1524,1889 size=700x112 on=G05
2026-12-02 09:08:10 UTC  CROP  P23 P23_c01.jpg scan_box=526,1966,1110,2037 size=700x85 on=G06
2026-12-02 09:08:10 UTC  CROP  P24 P24_c01.jpg scan_box=1103,1970,1227,2037 size=700x378 on=G06
2026-12-02 09:08:10 UTC  CROP  P25 P25_c01.jpg scan_box=1225,1962,1457,2037 size=700x226 on=G06
2026-12-02 09:08:10 UTC  CROP  P26 P26_c01.jpg scan_box=422,2037,1058,2141 size=700x114 on=G06
2026-12-02 09:08:54 UTC  CROP  P27 P27_c01.jpg scan_box=2065,33,2895,140 size=700x90 on=G01
2026-12-02 09:08:54 UTC  CROP  P28 P28_c01.jpg scan_box=1705,98,2056,184 size=700x172 on=G01
2026-12-02 09:08:55 UTC  CROP  P30 P30_c01.jpg scan_box=2507,275,2947,409 size=700x213 on=G01
2026-12-02 09:08:55 UTC  CROP  P31 P31_c01.jpg scan_box=2084,377,2319,484 size=700x319 on=G01
2026-12-02 09:08:55 UTC  CROP  P32 P32_c01.jpg scan_box=2289,373,2951,488 size=700x122 on=G01
2026-12-02 09:08:55 UTC  CROP  P34 P34_c01.jpg scan_box=1919,708,2359,867 size=700x253 on=G02
2026-12-02 09:08:55 UTC  CROP  P34 P34_c02.jpg scan_box=2367,714,2723,867 size=700x301 on=G02
2026-12-02 09:08:56 UTC  CROP  P35 P35_c01.jpg scan_box=2285,849,2607,949 size=700x217 on=G02
2026-12-02 09:08:56 UTC  CROP  P38 P38_c01.jpg scan_box=2396,1090,2705,1178 size=700x199 on=G04
2026-12-02 09:08:56 UTC  CROP  P39 P39_c01.jpg scan_box=2123,1182,2459,1271 size=700x185 on=G04
2026-12-02 09:08:56 UTC  CROP  P41 P41_c01.jpg scan_box=2086,1410,2498,1545 size=700x229 on=G05
2026-12-02 09:08:56 UTC  CROP  P42 P42_c01.jpg scan_box=2444,1513,2841,1617 size=700x183 on=G05
2026-12-02 09:08:56 UTC  CROP  P43 P43_c01.jpg scan_box=1753,1596,2275,1714 size=700x158 on=G05
2026-12-02 09:08:57 UTC  CROP  P45 P45_c01.jpg scan_box=2245,1666,2575,1764 size=700x208 on=G05
2026-12-02 09:08:57 UTC  CROP  P48 P48_c01.jpg scan_box=2242,2046,2662,2130 size=700x140
2026-12-02 09:08:57 UTC  CROP  P49 P49_c01.jpg scan_box=1997,2105,2301,2184 size=700x182
2026-12-02 09:08:57 UTC  CROP  P50 P50_c01.jpg scan_box=2386,2121,2850,2199 size=700x118
2026-12-02 09:08:57 UTC  CROP  P52 P52_c01.jpg scan_box=63,1994,435,2206 size=700x399 on=G06
2026-12-02 09:08:58 UTC  CROP  P53 P53_c01.jpg scan_box=103,274,383,462 size=700x470 on=page.jpg
2026-12-02 09:09:53 UTC  CROP  P50 P50_c02.jpg scan_box=2594,2018,2988,2158 size=700x249 on=page.jpg
2026-12-02 09:09:54 UTC  CROP  P27 P27_c02.jpg scan_box=2238,33,2605,121 size=700x168 on=G01
2026-12-02 09:16:54 UTC  CROP  P26 P26_c02.jpg scan_box=434,2047,625,2135 size=700x323 on=G06
2026-12-02 09:16:54 UTC  CROP  P50 P50_c03.jpg scan_box=2651,2137,2994,2215 size=700x159 on=page.jpg
2026-12-02 09:17:45 UTC  READINGS  places=39 letters=77 seen_sha256=03cf163eb6dd03392a250c4b3f80635fde5b86217f22898f44c212455a80e8d4
2026-12-02 09:20:55 UTC  CROP  X01 X01_c01.jpg scan_box=1227,221,1557,347 size=700x267 on=G01
2026-12-02 09:20:55 UTC  CROP  X03 X03_c01.jpg scan_box=2214,485,2746,688 size=700x267 on=G01
2026-12-02 09:20:55 UTC  CROP  X04 X04_c01.jpg scan_box=1954,1693,2272,1815 size=700x269 on=G05
2026-12-02 09:20:55 UTC  CROP  X05 X05_c01.jpg scan_box=2317,1805,2689,1933 size=700x241 on=G05
2026-12-02 09:20:56 UTC  CROP  P36 P36_c01.jpg scan_box=2790,947,2888,1032 size=700x607 on=G03
2026-12-02 09:21:31 UTC  CROP  X06 X06_c01.jpg scan_box=2790,947,2888,1032 size=700x607 on=G03
2026-12-02 09:26:20 UTC  APPLY  places=39 changed=35 page_sha256=3399aee92755acbc853305f6049a7dbdca9b5a95b359a376a40de8ca8996d502 answers_sha256=d22de35733ec425be6db27a453cbdd546da083879c5df1fd13c778bb3d5b291a unknown_commands=0
2026-12-02 09:26:20 UTC  DONE  all conditions hold
2026-12-02 09:33:31 UTC  DONE  all conditions hold
```
