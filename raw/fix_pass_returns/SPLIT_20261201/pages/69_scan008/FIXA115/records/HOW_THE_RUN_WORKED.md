# How the run worked: FIXA115_69_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA115_69_008

Page: cote 69, scan 8. Written by tools/done.py from out/progress.log, 2026-12-01 15:34:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 41 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 24 |
| medium | 8 |

Flags (out/flags.tsv): 6.

## The log

```
2026-12-01 15:09:38 UTC  PLACES  places=32 pictures=6 his=0 placed_by_map=30
2026-12-01 15:10:24 UTC  CROP  P01 P01_c01.jpg scan_box=809,112,1129,215 size=700x225
2026-12-01 15:10:25 UTC  CROP  P03 P03_c01.jpg scan_box=1030,208,1315,293 size=700x209
2026-12-01 15:10:25 UTC  CROP  P04 P04_c01.jpg scan_box=745,295,1072,392 size=700x208
2026-12-01 15:10:25 UTC  CROP  P04 P04_c02.jpg scan_box=1059,294,1413,392 size=700x194
2026-12-01 15:10:25 UTC  CROP  P05 P05_c01.jpg scan_box=278,419,442,499 size=700x341
2026-12-01 15:10:25 UTC  CROP  P06 P06_c01.jpg scan_box=451,417,602,486 size=700x320
2026-12-01 15:10:25 UTC  CROP  P08 P08_c01.jpg scan_box=379,306,407,391 size=231x700 on=G01
2026-12-01 15:10:25 UTC  CROP  P08 P08_c02.jpg scan_box=1202,544,1318,626 size=700x495
2026-12-01 15:10:25 UTC  CROP  P09 P09_c01.jpg scan_box=727,616,806,683 size=700x594
2026-12-01 15:10:25 UTC  CROP  P10 P10_c01.jpg scan_box=577,684,763,787 size=700x388
2026-12-01 15:10:25 UTC  CROP  P10 P10_c02.jpg scan_box=816,686,1097,771 size=700x212
2026-12-01 15:10:25 UTC  CROP  P11 P11_c01.jpg scan_box=99,499,375,739 size=700x609 on=page.jpg
2026-12-01 15:10:25 UTC  CROP  P13 P13_c01.jpg scan_box=1089,869,1484,978 size=700x193
2026-12-01 15:10:25 UTC  CROP  P14 P14_c01.jpg scan_box=444,960,570,1069 size=700x606
2026-12-01 15:10:25 UTC  CROP  P16 P16_c01.jpg scan_box=772,1073,846,1140 size=700x634
2026-12-01 15:10:25 UTC  CROP  P17 P17_c01.jpg scan_box=1107,1062,1388,1144 size=700x204
2026-12-01 15:10:25 UTC  CROP  P18 P18_c01.jpg scan_box=329,1166,649,1262 size=700x210
2026-12-01 15:10:25 UTC  CROP  P20 P20_c01.jpg scan_box=712,1253,819,1345 size=700x602
2026-12-01 15:10:25 UTC  CROP  P22 P22_c01.jpg scan_box=1045,1242,1354,1348 size=700x240
2026-12-01 15:10:40 UTC  CROP  P24 P24_c01.jpg scan_box=1358,1335,1575,1420 size=700x274
2026-12-01 15:10:40 UTC  CROP  P25 P25_c01.jpg scan_box=791,1425,1165,1604 size=700x335
2026-12-01 15:10:40 UTC  CROP  P25 P25_c02.jpg scan_box=1181,1436,1406,1583 size=700x457
2026-12-01 15:10:40 UTC  CROP  P26 P26_c01.jpg scan_box=345,1560,739,1669 size=700x194
2026-12-01 15:10:40 UTC  CROP  P27 P27_c01.jpg scan_box=860,1555,1164,1654 size=700x228
2026-12-01 15:10:40 UTC  CROP  P28 P28_c01.jpg scan_box=343,1680,631,1791 size=700x270
2026-12-01 15:10:40 UTC  CROP  P30 P30_c01.jpg scan_box=680,1666,870,1769 size=700x379
2026-12-01 15:10:40 UTC  CROP  P30 P30_c02.jpg scan_box=838,1679,1193,1841 size=700x319
2026-12-01 15:10:40 UTC  CROP  P31 P31_c01.jpg scan_box=439,1765,780,1921 size=700x320
2026-12-01 15:10:40 UTC  CROP  P32 P32_c01.jpg scan_box=1346,1813,1647,1911 size=700x228
2026-12-01 15:10:40 UTC  CROP  P33 P33_c01.jpg scan_box=376,1918,857,2026 size=700x157
2026-12-01 15:10:40 UTC  CROP  P33 P33_c02.jpg scan_box=850,1913,1303,2026 size=700x175
2026-12-01 15:10:40 UTC  CROP  P34 P34_c01.jpg scan_box=807,2035,1182,2112 size=700x144
2026-12-01 15:10:41 UTC  CROP  P35 P35_c01.jpg scan_box=518,2116,643,2188 size=700x403
2026-12-01 15:10:41 UTC  CROP  P36 P36_c01.jpg scan_box=901,2111,1158,2189 size=700x212
2026-12-01 15:10:41 UTC  CROP  P38 P38_c01.jpg scan_box=616,2180,706,2264 size=700x653
2026-12-01 15:10:41 UTC  CROP  P40 P40_c01.jpg scan_box=1292,2182,1469,2265 size=700x328
2026-12-01 15:10:41 UTC  CROP  P41 P41_c01.jpg scan_box=447,2268,785,2336 size=700x141
2026-12-01 15:11:00 UTC  CROP  P41 P41_c02.jpg scan_box=1124,2259,1591,2330 size=700x106
2026-12-01 15:11:00 UTC  CROP  P40 P40_c02.jpg scan_box=1143,2173,1468,2243 size=700x151
2026-12-01 15:11:00 UTC  CROP  P08 P08_c03.jpg scan_box=520,549,742,613 size=700x202 on=G02
2026-12-01 15:11:00 UTC  CROP  P09 P09_c02.jpg scan_box=501,631,669,687 size=700x233 on=G02
2026-12-01 15:11:30 UTC  READINGS  places=32 letters=52 seen_sha256=ae0c4f6fa3e61f59fa95ed9831c356f50479ef4ceea68a411bfd399040d8a229
2026-12-01 15:12:10 UTC  CROP  P22 P22_c02.jpg scan_box=691,1337,802,1453 size=670x700
2026-12-01 15:12:10 UTC  CROP  P25 P25_c03.jpg scan_box=1189,1430,1382,1525 size=700x345
2026-12-01 15:12:11 UTC  CROP  P33 P33_c03.jpg scan_box=1012,1937,1213,2009 size=700x251
2026-12-01 15:12:11 UTC  CROP  P40 P40_c03.jpg scan_box=1351,2188,1440,2251 size=700x496
2026-12-01 15:12:11 UTC  CROP  P10 P10_c03.jpg scan_box=813,683,942,764 size=700x440
2026-12-01 15:12:11 UTC  CROP  P31 P31_c02.jpg scan_box=505,1834,616,1921 size=700x549
2026-12-01 15:13:49 UTC  APPLY  places=32 changed=12 page_sha256=36844dc6b939ea91491ee555aefd7bbe0c2c61cdc98df4eba6fcc3883de9acb6 answers_sha256=b34a01691e87c86394108b7ff9b3bce8349c7d3d1799297e227ae1d5479752e1 unknown_commands=0
2026-12-01 15:13:54 UTC  DONE  all conditions hold
2026-12-01 15:34:29 UTC  DONE  all conditions hold
```
