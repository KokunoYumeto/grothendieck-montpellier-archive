# How the run worked: Q161x1_01_161-1_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x1_01_161-1_005

Page: cote 161-1, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:01:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 45 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 51 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

45 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 7 |
| open | 17 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 27 |
| low | 10 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 28 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:41 UTC  PLACES  places=45 pictures=6 his=0 placed_by_map=59
2026-12-02 08:33:24 UTC  CROP  P01 P01_c01.jpg scan_box=268,80,629,145 size=700x126
2026-12-02 08:33:24 UTC  CROP  P03 P03_c01.jpg scan_box=803,86,878,158 size=700x672
2026-12-02 08:33:24 UTC  CROP  P04 P04_c01.jpg scan_box=1167,42,1261,159 size=562x700
2026-12-02 08:33:25 UTC  CROP  P07 P07_c01.jpg scan_box=1160,289,1238,344 size=700x494
2026-12-02 08:33:25 UTC  CROP  P09 P09_c01.jpg scan_box=518,385,577,450 size=635x700
2026-12-02 08:33:25 UTC  CROP  P10 P10_c01.jpg scan_box=912,360,988,446 size=619x700
2026-12-02 08:33:25 UTC  CROP  P12 P12_c01.jpg scan_box=1281,342,1467,433 size=700x342
2026-12-02 08:33:25 UTC  CROP  P13 P13_c01.jpg scan_box=1400,378,1455,444 size=583x700
2026-12-02 08:33:25 UTC  CROP  P15 P15_c01.jpg scan_box=369,552,449,610 size=700x508
2026-12-02 08:33:26 UTC  CROP  P17 P17_c01.jpg scan_box=1139,513,1392,595 size=700x227
2026-12-02 08:33:26 UTC  CROP  P18 P18_c01.jpg scan_box=1387,502,1615,586 size=700x258
2026-12-02 08:33:26 UTC  CROP  P19 P19_c01.jpg scan_box=413,622,558,698 size=700x367
2026-12-02 08:33:26 UTC  CROP  P25 P25_c01.jpg scan_box=614,787,993,852 size=700x120
2026-12-02 08:33:26 UTC  CROP  P26 P26_c01.jpg scan_box=1092,775,1219,837 size=700x342
2026-12-02 08:33:26 UTC  CROP  P28 P28_c01.jpg scan_box=1469,754,1665,843 size=700x318
2026-12-02 08:33:27 UTC  CROP  P29 P29_c01.jpg scan_box=628,854,706,928 size=700x664
2026-12-02 08:33:27 UTC  CROP  P30 P30_c01.jpg scan_box=1034,845,1289,920 size=700x206
2026-12-02 08:33:27 UTC  CROP  P31 P31_c01.jpg scan_box=678,909,1057,1012 size=700x190
2026-12-02 08:33:27 UTC  CROP  P32 P32_c01.jpg scan_box=31,1001,231,1226 size=622x700
2026-12-02 08:33:27 UTC  CROP  P33 P33_c01.jpg scan_box=608,1108,696,1182 size=700x589
2026-12-02 08:33:27 UTC  CROP  P34 P34_c01.jpg scan_box=912,1117,1132,1210 size=700x296
2026-12-02 08:33:28 UTC  CROP  P35 P35_c01.jpg scan_box=1558,1090,1709,1174 size=700x389
2026-12-02 08:33:28 UTC  CROP  P36 P36_c01.jpg scan_box=705,1150,855,1235 size=700x397 on=G04
2026-12-02 08:33:28 UTC  CROP  P37 P37_c01.jpg scan_box=960,1174,1344,1268 size=700x171 on=G04
2026-12-02 08:33:28 UTC  CROP  P38 P38_c01.jpg scan_box=1325,1163,1685,1245 size=700x159
2026-12-02 08:33:28 UTC  CROP  P39 P39_c01.jpg scan_box=383,1183,841,1268 size=700x130
2026-12-02 08:33:28 UTC  CROP  P40 P40_c01.jpg scan_box=580,1223,1280,1317 size=700x94
2026-12-02 08:33:28 UTC  CROP  P41 P41_c01.jpg scan_box=90,1346,312,1549 size=700x640
2026-12-02 08:33:29 UTC  CROP  P42 P42_c01.jpg scan_box=949,1377,1475,1539 size=700x216
2026-12-02 08:33:29 UTC  CROP  P43 P43_c01.jpg scan_box=731,1613,924,1677 size=700x232
2026-12-02 08:33:29 UTC  CROP  P44 P44_c01.jpg scan_box=1354,1682,1700,1765 size=700x168
2026-12-02 08:33:29 UTC  CROP  P44 P44_c02.jpg scan_box=984,1792,1706,1891 size=700x96
2026-12-02 08:33:29 UTC  CROP  P45 P45_c01.jpg scan_box=58,1917,238,2135 size=578x700 on=G06
2026-12-02 08:33:29 UTC  CROP  P46 P46_c01.jpg scan_box=320,1929,442,1983 size=700x310 on=G06
2026-12-02 08:33:30 UTC  CROP  P47 P47_c01.jpg scan_box=467,1903,693,1977 size=700x229
2026-12-02 08:33:30 UTC  CROP  P48 P48_c01.jpg scan_box=789,1910,959,1972 size=700x255
2026-12-02 08:33:30 UTC  CROP  P49 P49_c01.jpg scan_box=1020,1916,1149,1966 size=700x271
2026-12-02 08:33:30 UTC  CROP  P50 P50_c01.jpg scan_box=1498,1900,1655,1962 size=700x276
2026-12-02 08:33:30 UTC  CROP  P51 P51_c01.jpg scan_box=1435,1939,1607,2000 size=700x248
2026-12-02 08:33:30 UTC  CROP  P52 P52_c01.jpg scan_box=885,1975,986,2022 size=700x326
2026-12-02 08:33:30 UTC  CROP  P53 P53_c01.jpg scan_box=1319,1975,1387,2020 size=700x463
2026-12-02 08:33:31 UTC  CROP  P54 P54_c01.jpg scan_box=310,2013,817,2120 size=700x148
2026-12-02 08:33:31 UTC  CROP  P56 P56_c01.jpg scan_box=1251,2092,1452,2160 size=700x237
2026-12-02 08:33:31 UTC  CROP  P57 P57_c01.jpg scan_box=286,2152,402,2205 size=700x320
2026-12-02 08:33:31 UTC  CROP  P58 P58_c01.jpg scan_box=803,2128,1019,2202 size=700x240
2026-12-02 08:33:31 UTC  CROP  P60 P60_c01.jpg scan_box=1324,826,1723,1007 size=700x318 on=G03
2026-12-02 08:33:31 UTC  CROP  P60 P60_c02.jpg scan_box=1330,1001,1714,1123 size=700x222 on=G03
2026-12-02 08:34:38 UTC  CROP  P52 P52_c02.jpg scan_box=668,1971,765,2019 size=700x346
2026-12-02 08:34:38 UTC  CROP  P53 P53_c02.jpg scan_box=1229,1975,1312,2022 size=700x396
2026-12-02 08:34:39 UTC  CROP  P49 P49_c02.jpg scan_box=1121,1909,1205,1963 size=700x450
2026-12-02 08:34:39 UTC  CROP  P17 P17_c02.jpg scan_box=1228,516,1364,582 size=700x340
2026-12-02 08:36:15 UTC  READINGS  places=45 letters=90 seen_sha256=50f9e50e315b2dc4435217521b7b1a173d092d897f2b09549697bfafc8325ae1
2026-12-02 08:38:53 UTC  CROP  X01 X01_c01.jpg scan_box=1478,279,1618,343 size=700x320 on=G02
2026-12-02 08:41:05 UTC  APPLY  places=45 changed=18 page_sha256=1484ce8a35e2d0f7e28a87ee257a1545556b89289ec1999049a01ff7724b6a62 answers_sha256=797f0b2ca610aab5ef914758561a83253c0ff36bad34b0dfa5d5883c2c574561 unknown_commands=0
2026-12-02 08:41:05 UTC  DONE  all conditions hold
2026-12-02 09:01:12 UTC  DONE  all conditions hold
```
