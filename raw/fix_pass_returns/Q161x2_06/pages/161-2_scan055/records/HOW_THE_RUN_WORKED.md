# How the run worked: Q161x2_06_161-2_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_06_161-2_055

Page: cote 161-2, scan 55. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 49 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 53 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

49 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 7 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 16 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 30 |
| low | 15 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 19 |
| kept, on a close-up | 35 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:06:39 UTC  PLACES  places=49 pictures=9 his=0 placed_by_map=59
2026-12-02 08:08:47 UTC  CROP  P01 P01_c01.jpg scan_box=402,31,557,100 size=700x312
2026-12-02 08:08:48 UTC  CROP  P02 P02_c01.jpg scan_box=602,46,660,104 size=700x700
2026-12-02 08:08:48 UTC  CROP  P03 P03_c01.jpg scan_box=872,34,1154,110 size=700x189
2026-12-02 08:08:48 UTC  CROP  P04 P04_c01.jpg scan_box=319,167,447,262 size=700x520
2026-12-02 08:08:48 UTC  CROP  P05 P05_c01.jpg scan_box=1140,155,1422,224 size=700x171
2026-12-02 08:08:48 UTC  CROP  P08 P08_c01.jpg scan_box=842,518,1492,566 size=700x52
2026-12-02 08:08:48 UTC  CROP  P09 P09_c01.jpg scan_box=599,548,1247,596 size=700x52
2026-12-02 08:08:48 UTC  CROP  P09 P09_c02.jpg scan_box=1234,547,1619,595 size=700x87
2026-12-02 08:08:49 UTC  CROP  P10 P10_c01.jpg scan_box=410,570,859,629 size=700x92
2026-12-02 08:08:49 UTC  CROP  P12 P12_c01.jpg scan_box=234,615,512,663 size=700x121
2026-12-02 08:08:49 UTC  CROP  P13 P13_c01.jpg scan_box=810,633,909,681 size=700x339
2026-12-02 08:08:49 UTC  CROP  P15 P15_c01.jpg scan_box=1157,644,1385,688 size=700x135
2026-12-02 08:08:49 UTC  CROP  P16 P16_c01.jpg scan_box=232,672,715,742 size=700x101
2026-12-02 08:08:49 UTC  CROP  P17 P17_c01.jpg scan_box=1180,729,1700,815 size=700x116
2026-12-02 08:08:50 UTC  CROP  P20 P20_c01.jpg scan_box=757,911,840,973 size=700x523
2026-12-02 08:08:50 UTC  CROP  P23 P23_c01.jpg scan_box=576,977,1033,1059 size=700x126
2026-12-02 08:08:50 UTC  CROP  P24 P24_c01.jpg scan_box=815,977,960,1041 size=700x309
2026-12-02 08:08:50 UTC  CROP  P25 P25_c01.jpg scan_box=878,967,1082,1015 size=700x165
2026-12-02 08:08:50 UTC  CROP  P26 P26_c01.jpg scan_box=1074,959,1194,1033 size=700x432
2026-12-02 08:08:50 UTC  CROP  P27 P27_c01.jpg scan_box=1182,976,1250,1024 size=700x494
2026-12-02 08:08:50 UTC  CROP  P28 P28_c01.jpg scan_box=711,1028,968,1082 size=700x147
2026-12-02 08:08:51 UTC  CROP  P29 P29_c01.jpg scan_box=961,1034,1248,1085 size=700x124
2026-12-02 08:08:51 UTC  CROP  P31 P31_c01.jpg scan_box=297,1104,905,1154 size=700x58
2026-12-02 08:08:51 UTC  CROP  P32 P32_c01.jpg scan_box=472,1150,734,1230 size=700x214
2026-12-02 08:08:51 UTC  CROP  P33 P33_c01.jpg scan_box=780,1166,836,1222 size=700x700
2026-12-02 08:08:51 UTC  CROP  P34 P34_c01.jpg scan_box=1225,1145,1329,1193 size=700x323
2026-12-02 08:08:51 UTC  CROP  P35 P35_c01.jpg scan_box=935,887,1196,959 size=700x193 on=G04
2026-12-02 08:08:52 UTC  CROP  P36 P36_c01.jpg scan_box=874,1350,1104,1440 size=700x274
2026-12-02 08:08:52 UTC  CROP  P37 P37_c01.jpg scan_box=369,1424,653,1485 size=700x150
2026-12-02 08:08:52 UTC  CROP  P39 P39_c01.jpg scan_box=890,1449,1029,1532 size=700x418
2026-12-02 08:08:52 UTC  CROP  P40 P40_c01.jpg scan_box=865,1461,1028,1536 size=700x322
2026-12-02 08:08:52 UTC  CROP  P41 P41_c01.jpg scan_box=902,1529,1040,1597 size=700x345
2026-12-02 08:08:52 UTC  CROP  P42 P42_c01.jpg scan_box=287,1575,1020,1665 size=700x86
2026-12-02 08:08:53 UTC  CROP  P43 P43_c01.jpg scan_box=563,1601,753,1660 size=700x217
2026-12-02 08:08:53 UTC  CROP  P45 P45_c01.jpg scan_box=1393,1694,1705,1791 size=700x218
2026-12-02 08:08:53 UTC  CROP  P46 P46_c01.jpg scan_box=837,1829,1063,1900 size=700x220
2026-12-02 08:08:53 UTC  CROP  P47 P47_c01.jpg scan_box=1446,1785,1592,1875 size=700x432
2026-12-02 08:08:53 UTC  CROP  P48 P48_c01.jpg scan_box=1490,1830,1586,1882 size=700x379
2026-12-02 08:08:53 UTC  CROP  P49 P49_c01.jpg scan_box=724,1886,817,1971 size=700x640
2026-12-02 08:08:54 UTC  CROP  P50 P50_c01.jpg scan_box=909,1908,993,1966 size=700x483
2026-12-02 08:08:54 UTC  CROP  P51 P51_c01.jpg scan_box=1046,1915,1323,1973 size=700x147
2026-12-02 08:08:54 UTC  CROP  P52 P52_c01.jpg scan_box=603,1988,675,2050 size=700x603
2026-12-02 08:08:54 UTC  CROP  P54 P54_c01.jpg scan_box=1309,1976,1362,2039 size=589x700
2026-12-02 08:08:54 UTC  CROP  P55 P55_c01.jpg scan_box=1529,2128,1692,2207 size=700x339
2026-12-02 08:08:54 UTC  CROP  P57 P57_c01.jpg scan_box=342,2555,577,2613 size=700x173
2026-12-02 08:08:55 UTC  CROP  P58 P58_c01.jpg scan_box=672,2555,761,2604 size=700x385
2026-12-02 08:08:55 UTC  CROP  P60 P60_c01.jpg scan_box=847,1188,1419,1303 size=700x141 on=G05
2026-12-02 08:08:55 UTC  CROP  P63 P63_c01.jpg scan_box=182,2615,385,2708 size=700x321 on=G09
2026-12-02 08:08:55 UTC  CROP  P64 P64_c01.jpg scan_box=52,2697,168,2812 size=700x694
2026-12-02 08:08:55 UTC  CROP  P65 P65_c01.jpg scan_box=990,1265,1435,1361 size=700x151 on=G05
2026-12-02 08:09:41 UTC  CROP  P35 P35_c02.jpg scan_box=275,1218,812,1292 size=700x96 on=G05
2026-12-02 08:09:41 UTC  CROP  P43 P43_c02.jpg scan_box=1274,1584,1633,1661 size=700x150
2026-12-02 08:09:41 UTC  CROP  P51 P51_c02.jpg scan_box=1279,1914,1519,1975 size=700x178
2026-12-02 08:11:31 UTC  READINGS  places=49 letters=97 seen_sha256=7e77a36235701219103e86dbdbf224f516d32d184e54e321d677d98d1803d0dc
2026-12-02 08:12:30 UTC  CROP  P64 P64_c02.jpg scan_box=42,1459,246,1581 size=700x419 on=G07
2026-12-02 08:12:30 UTC  CROP  P65 P65_c02.jpg scan_box=92,2366,195,2431 size=700x442 on=G08
2026-12-02 08:12:30 UTC  CROP  X01 X01_c01.jpg scan_box=904,1486,1020,1532 size=700x278 on=G06
2026-12-02 08:15:38 UTC  CROP  X02 X02_c01.jpg scan_box=591,963,853,1020 size=700x152 on=G04
2026-12-02 08:15:38 UTC  CROP  X03 X03_c01.jpg scan_box=1062,963,1227,1022 size=700x250 on=G04
2026-12-02 08:15:38 UTC  CROP  X04 X04_c01.jpg scan_box=199,628,829,686 size=700x64 on=G02
2026-12-02 08:15:38 UTC  CROP  X05 X05_c01.jpg scan_box=1413,580,1705,638 size=700x139 on=G02
2026-12-02 08:20:08 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:20:39 UTC  APPLY  places=49 changed=19 page_sha256=59142bdd53bf0911c478fdd77e13f5850a5b99b3a9dc1a0368c207f8e733a298 answers_sha256=cbd76f44d514231ae5d1fadb306a253840e2679d0562211e345028b6273fa1b3 unknown_commands=0
2026-12-02 08:20:39 UTC  DONE  all conditions hold
2026-12-02 08:56:34 UTC  DONE  all conditions hold
2026-12-02 08:59:50 UTC  DONE  all conditions hold
```
