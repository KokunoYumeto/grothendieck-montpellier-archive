# How the run worked: Q161x4_02_161-4_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x4_02_161-4_011

Page: cote 161-4, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:15:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 42 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 48 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

42 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 8 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 14 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 26 |
| low | 9 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| kept, on a close-up | 26 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:39:00 UTC  PLACES  places=42 pictures=6 his=0 placed_by_map=47
2026-12-02 08:41:50 UTC  CROP  P01 P01_c01.jpg scan_box=340,70,551,112 size=700x139
2026-12-02 08:41:51 UTC  CROP  P02 P02_c01.jpg scan_box=170,99,557,135 size=700x65
2026-12-02 08:41:51 UTC  CROP  P03 P03_c01.jpg scan_box=20,117,565,224 size=700x137
2026-12-02 08:41:51 UTC  CROP  P04 P04_c01.jpg scan_box=316,229,750,300 size=700x115
2026-12-02 08:41:51 UTC  CROP  P05 P05_c01.jpg scan_box=225,286,336,342 size=700x353
2026-12-02 08:41:51 UTC  CROP  P07 P07_c01.jpg scan_box=704,445,912,501 size=700x188
2026-12-02 08:41:51 UTC  CROP  P08 P08_c01.jpg scan_box=839,481,988,539 size=700x272
2026-12-02 08:41:52 UTC  CROP  P09 P09_c01.jpg scan_box=1363,51,1534,154 size=700x422
2026-12-02 08:41:52 UTC  CROP  P10 P10_c01.jpg scan_box=1386,144,1608,198 size=700x170
2026-12-02 08:41:52 UTC  CROP  P11 P11_c01.jpg scan_box=999,425,1276,488 size=700x159
2026-12-02 08:41:52 UTC  CROP  P13 P13_c01.jpg scan_box=455,584,1095,653 size=700x75
2026-12-02 08:41:52 UTC  CROP  P14 P14_c01.jpg scan_box=130,628,647,680 size=700x70
2026-12-02 08:41:53 UTC  CROP  P15 P15_c01.jpg scan_box=550,660,723,709 size=700x198
2026-12-02 08:41:53 UTC  CROP  P16 P16_c01.jpg scan_box=560,686,769,745 size=700x198
2026-12-02 08:41:53 UTC  CROP  P17 P17_c01.jpg scan_box=1285,688,1540,751 size=700x173
2026-12-02 08:41:53 UTC  CROP  P18 P18_c01.jpg scan_box=1449,718,1710,766 size=700x129
2026-12-02 08:41:53 UTC  CROP  P19 P19_c01.jpg scan_box=1533,736,1719,795 size=700x222
2026-12-02 08:41:54 UTC  CROP  P21 P21_c01.jpg scan_box=824,728,912,784 size=700x445
2026-12-02 08:41:54 UTC  CROP  P22 P22_c01.jpg scan_box=599,816,787,888 size=700x268
2026-12-02 08:41:54 UTC  CROP  P23 P23_c01.jpg scan_box=896,820,1006,890 size=700x445
2026-12-02 08:41:54 UTC  CROP  P24 P24_c01.jpg scan_box=1099,824,1432,881 size=700x120
2026-12-02 08:41:54 UTC  CROP  P25 P25_c01.jpg scan_box=1260,864,1376,908 size=700x266
2026-12-02 08:41:55 UTC  CROP  P26 P26_c01.jpg scan_box=1475,859,1688,910 size=700x168
2026-12-02 08:41:55 UTC  CROP  P27 P27_c01.jpg scan_box=272,842,855,925 size=700x100
2026-12-02 08:41:55 UTC  CROP  P28 P28_c01.jpg scan_box=850,896,975,944 size=700x269
2026-12-02 08:43:19 UTC  CROP  P25 P25_c02.jpg scan_box=1095,863,1295,906 size=700x150
2026-12-02 08:43:20 UTC  CROP  P29 P29_c01.jpg scan_box=1335,895,1448,948 size=700x328
2026-12-02 08:43:20 UTC  CROP  P30 P30_c01.jpg scan_box=1567,899,1705,948 size=700x249
2026-12-02 08:43:20 UTC  CROP  P31 P31_c01.jpg scan_box=335,1019,539,1089 size=700x240
2026-12-02 08:43:20 UTC  CROP  P34 P34_c01.jpg scan_box=405,1074,688,1132 size=700x143
2026-12-02 08:43:20 UTC  CROP  P35 P35_c01.jpg scan_box=56,1134,133,1215 size=665x700
2026-12-02 08:43:20 UTC  CROP  P36 P36_c01.jpg scan_box=583,1131,773,1193 size=700x228
2026-12-02 08:43:21 UTC  CROP  P37 P37_c01.jpg scan_box=756,1178,1226,1221 size=700x64
2026-12-02 08:43:21 UTC  CROP  P39 P39_c01.jpg scan_box=1267,1463,1608,1550 size=700x179
2026-12-02 08:43:21 UTC  CROP  P39 P39_c02.jpg scan_box=1301,1544,1675,1629 size=700x159
2026-12-02 08:43:21 UTC  CROP  P39 P39_c03.jpg scan_box=1303,1618,1711,1716 size=700x168
2026-12-02 08:43:21 UTC  CROP  P40 P40_c01.jpg scan_box=1058,1802,1360,2103 size=700x698
2026-12-02 08:43:21 UTC  CROP  P40 P40_c02.jpg scan_box=1140,1894,1350,2020 size=700x420
2026-12-02 08:43:21 UTC  CROP  P41 P41_c01.jpg scan_box=1447,1846,1684,1960 size=700x337
2026-12-02 08:43:22 UTC  CROP  P41 P41_c02.jpg scan_box=1447,1923,1702,2078 size=700x425
2026-12-02 08:43:22 UTC  CROP  P44 P44_c01.jpg scan_box=227,1994,772,2109 size=700x148 on=G06
2026-12-02 08:43:22 UTC  CROP  P45 P45_c01.jpg scan_box=283,2095,729,2158 size=700x99
2026-12-02 08:43:22 UTC  CROP  P46 P46_c01.jpg scan_box=282,2140,391,2198 size=700x372
2026-12-02 08:43:22 UTC  CROP  P47 P47_c01.jpg scan_box=841,2142,981,2201 size=700x295
2026-12-02 08:43:22 UTC  CROP  P50 P50_c01.jpg scan_box=3,812,283,1036 size=700x560 on=page.jpg
2026-12-02 08:44:44 UTC  CROP  P18 P18_c02.jpg scan_box=1389,730,1559,769 size=700x161
2026-12-02 08:44:44 UTC  CROP  P50 P50_c02.jpg scan_box=104,771,308,942 size=700x587 on=G03
2026-12-02 08:44:44 UTC  CROP  X01 X01_c01.jpg scan_box=1247,454,1686,536 size=700x131 on=G01
2026-12-02 08:46:28 UTC  READINGS  places=42 letters=83 seen_sha256=0cfbf508955b765d266fba11a7f6ce89892c08e0c30300eac57c9a0ab3c2c24f
2026-12-02 08:49:10 UTC  CROP  P08 P08_c02.jpg scan_box=733,485,1008,544 size=700x150
2026-12-02 08:49:10 UTC  CROP  P10 P10_c02.jpg scan_box=922,69,1291,126 size=700x108
2026-12-02 08:49:10 UTC  CROP  P10 P10_c03.jpg scan_box=886,197,1592,255 size=700x58
2026-12-02 08:49:10 UTC  CROP  X02 X02_c01.jpg scan_box=1387,141,1608,199 size=700x184 on=G01
2026-12-02 08:49:10 UTC  CROP  X03 X03_c01.jpg scan_box=557,662,668,731 size=700x435 on=G02
2026-12-02 08:49:10 UTC  CROP  X04 X04_c01.jpg scan_box=1253,646,1719,749 size=700x155 on=G02
2026-12-02 08:49:10 UTC  CROP  X05 X05_c01.jpg scan_box=1406,745,1718,800 size=700x123 on=G02
2026-12-02 08:49:11 UTC  CROP  X06 X06_c01.jpg scan_box=978,1531,1099,1598 size=700x388 on=G05
2026-12-02 08:51:09 UTC  CROP  X07 X07_c01.jpg scan_box=803,481,1004,544 size=700x219 on=G01
2026-12-02 08:54:05 UTC  APPLY  places=42 changed=21 page_sha256=73a7347236ec1bf2780f7e93d49b1954bc18fad9bba55ad8f232bb12e5bfec09 answers_sha256=2d170270d2df0d2cbd128d166f6eb60a0d074410ee39012e9bc846861c071771 unknown_commands=0
2026-12-02 08:54:05 UTC  DONE  all conditions hold
2026-12-02 09:14:00 UTC  APPLY  places=42 changed=21 page_sha256=73a7347236ec1bf2780f7e93d49b1954bc18fad9bba55ad8f232bb12e5bfec09 answers_sha256=87c9233559d0d6a4629d02bd6a023174e76af98ce15c838c6e32d40fafa2b88a unknown_commands=0
2026-12-02 09:14:00 UTC  DONE  all conditions hold
2026-12-02 09:15:51 UTC  DONE  all conditions hold
```
