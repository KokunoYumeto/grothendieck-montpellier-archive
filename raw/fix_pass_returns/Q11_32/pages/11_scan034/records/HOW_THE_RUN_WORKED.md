# How the run worked: Q11_32_11_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_32_11_034

Page: cote 11, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 39 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

39 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 8 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 32 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 19 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:06 UTC  PLACES  places=39 pictures=5 his=0 placed_by_map=42
2026-12-02 08:27:08 UTC  CROP  P01 P01_c01.jpg scan_box=1528,91,1713,163 size=700x272
2026-12-02 08:27:08 UTC  CROP  P03 P03_c01.jpg scan_box=234,300,473,378 size=700x228
2026-12-02 08:27:08 UTC  CROP  P05 P05_c01.jpg scan_box=1287,300,1514,386 size=700x265
2026-12-02 08:27:08 UTC  CROP  P06 P06_c01.jpg scan_box=657,348,940,402 size=700x134
2026-12-02 08:27:08 UTC  CROP  P07 P07_c01.jpg scan_box=227,463,472,533 size=700x200
2026-12-02 08:27:09 UTC  CROP  P08 P08_c01.jpg scan_box=563,524,996,621 size=700x157
2026-12-02 08:27:09 UTC  CROP  P08 P08_c02.jpg scan_box=1066,529,1519,618 size=700x138
2026-12-02 08:27:09 UTC  CROP  P09 P09_c01.jpg scan_box=586,607,801,678 size=700x231
2026-12-02 08:27:09 UTC  CROP  P10 P10_c01.jpg scan_box=249,653,376,719 size=700x364
2026-12-02 08:27:09 UTC  CROP  P11 P11_c01.jpg scan_box=707,651,918,716 size=700x216
2026-12-02 08:27:09 UTC  CROP  P12 P12_c01.jpg scan_box=952,653,1019,702 size=700x512
2026-12-02 08:27:10 UTC  CROP  P15 P15_c01.jpg scan_box=934,890,1036,969 size=700x542
2026-12-02 08:27:10 UTC  CROP  P17 P17_c01.jpg scan_box=326,951,588,1013 size=700x166
2026-12-02 08:27:10 UTC  CROP  P18 P18_c01.jpg scan_box=744,1171,1070,1258 size=700x187
2026-12-02 08:27:10 UTC  CROP  P19 P19_c01.jpg scan_box=402,1261,540,1339 size=700x396
2026-12-02 08:27:10 UTC  CROP  P20 P20_c01.jpg scan_box=770,1327,972,1388 size=700x211
2026-12-02 08:27:10 UTC  CROP  P21 P21_c01.jpg scan_box=232,1420,337,1505 size=700x567
2026-12-02 08:27:10 UTC  CROP  P22 P22_c01.jpg scan_box=529,1389,1138,1467 size=700x90
2026-12-02 08:27:11 UTC  CROP  P23 P23_c01.jpg scan_box=1470,1392,1672,1458 size=700x229
2026-12-02 08:27:11 UTC  CROP  P24 P24_c01.jpg scan_box=209,1494,466,1589 size=700x259
2026-12-02 08:27:11 UTC  CROP  P25 P25_c01.jpg scan_box=993,1447,1436,1517 size=700x111
2026-12-02 08:27:11 UTC  CROP  P26 P26_c01.jpg scan_box=808,1556,1097,1630 size=700x179
2026-12-02 08:27:11 UTC  CROP  P27 P27_c01.jpg scan_box=1114,1496,1658,1570 size=700x95
2026-12-02 08:27:11 UTC  CROP  P29 P29_c01.jpg scan_box=913,1630,1188,1701 size=700x181
2026-12-02 08:27:12 UTC  CROP  P30 P30_c01.jpg scan_box=1210,1632,1374,1709 size=700x329
2026-12-02 08:27:12 UTC  CROP  P33 P33_c01.jpg scan_box=1437,1662,1692,1744 size=700x225
2026-12-02 08:27:12 UTC  CROP  P34 P34_c01.jpg scan_box=870,1752,982,1816 size=700x400
2026-12-02 08:27:12 UTC  CROP  P36 P36_c01.jpg scan_box=598,1867,1064,1954 size=700x131
2026-12-02 08:27:12 UTC  CROP  P37 P37_c01.jpg scan_box=1033,1933,1161,2009 size=700x416
2026-12-02 08:27:12 UTC  CROP  P38 P38_c01.jpg scan_box=602,2036,729,2087 size=700x281
2026-12-02 08:27:12 UTC  CROP  P39 P39_c01.jpg scan_box=408,2130,488,2201 size=700x621
2026-12-02 08:27:13 UTC  CROP  P40 P40_c01.jpg scan_box=1198,1757,1321,1847 size=700x512 on=G04
2026-12-02 08:27:13 UTC  CROP  P41 P41_c01.jpg scan_box=1159,2093,1711,2162 size=700x88
2026-12-02 08:27:13 UTC  CROP  P42 P42_c01.jpg scan_box=1170,2165,1687,2223 size=700x79
2026-12-02 08:27:13 UTC  CROP  P43 P43_c01.jpg scan_box=1116,428,1683,544 size=700x143 on=G02
2026-12-02 08:27:13 UTC  CROP  P44 P44_c01.jpg scan_box=33,551,313,787 size=700x590 on=G02
2026-12-02 08:27:13 UTC  CROP  P45 P45_c01.jpg scan_box=13,950,414,1528 size=486x700 on=G03
2026-12-02 08:27:14 UTC  CROP  P46 P46_c01.jpg scan_box=1155,2036,1695,2116 size=700x104 on=G05
2026-12-02 08:28:15 UTC  CROP  P37 P37_c02.jpg scan_box=779,1947,890,2009 size=700x391
2026-12-02 08:28:15 UTC  CROP  P38 P38_c02.jpg scan_box=446,2050,606,2113 size=700x276
2026-12-02 08:28:16 UTC  CROP  P40 P40_c02.jpg scan_box=985,2092,1055,2162 size=700x700
2026-12-02 08:28:16 UTC  CROP  P42 P42_c02.jpg scan_box=287,2165,1124,2215 size=700x42
2026-12-02 08:28:16 UTC  CROP  P45 P45_c02.jpg scan_box=0,1139,308,1534 size=546x700 on=G03
2026-12-02 08:30:46 UTC  READINGS  places=39 letters=74 seen_sha256=18d0ef55bc97a8a3342b02a31b073d2a5d9d415f5a9c5d076fa605d35f4de5ab
2026-12-02 08:34:46 UTC  APPLY  places=39 changed=18 page_sha256=eb7ffbd5da9ff8a358baaa0de22bbe70eabb238ea88ab70d4713b616f68cf3ac answers_sha256=acbd69dffd890316e3827ceb7c12e78381d4b3f5b53523060e5b514bf0b9163d unknown_commands=0
2026-12-02 08:34:46 UTC  DONE  all conditions hold
2026-12-02 09:03:30 UTC  DONE  all conditions hold
```
