# How the run worked: FIXA115_69_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA115_69_012

Page: cote 69, scan 12. Written by tools/done.py from out/progress.log, 2026-12-01 15:34:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 51 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:24:33 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=18
2026-12-01 15:25:36 UTC  CROP  P02 P02_c01.jpg scan_box=155,126,533,301 size=700x324
2026-12-01 15:25:36 UTC  CROP  P02 P02_c02.jpg scan_box=167,277,508,398 size=700x248
2026-12-01 15:25:36 UTC  CROP  P02 P02_c03.jpg scan_box=177,367,519,523 size=700x319
2026-12-01 15:25:36 UTC  CROP  P02 P02_c04.jpg scan_box=202,508,516,666 size=700x352
2026-12-01 15:25:36 UTC  CROP  P02 P02_c05.jpg scan_box=207,654,528,794 size=700x305
2026-12-01 15:25:36 UTC  CROP  P02 P02_c06.jpg scan_box=189,791,472,951 size=700x396
2026-12-01 15:25:36 UTC  CROP  P02 P02_c07.jpg scan_box=359,866,610,1029 size=700x455
2026-12-01 15:25:37 UTC  CROP  P02 P02_c08.jpg scan_box=652,330,882,476 size=700x444
2026-12-01 15:25:37 UTC  CROP  P02 P02_c09.jpg scan_box=674,538,1152,634 size=700x141
2026-12-01 15:25:37 UTC  CROP  P02 P02_c10.jpg scan_box=665,677,1199,785 size=700x142
2026-12-01 15:25:37 UTC  CROP  P02 P02_c11.jpg scan_box=674,852,944,969 size=700x303
2026-12-01 15:25:37 UTC  CROP  P02 P02_c12.jpg scan_box=1274,217,1665,400 size=700x328
2026-12-01 15:25:37 UTC  CROP  P02 P02_c13.jpg scan_box=1259,416,1677,615 size=700x333
2026-12-01 15:25:37 UTC  CROP  P02 P02_c14.jpg scan_box=1247,658,1680,750 size=700x149
2026-12-01 15:25:37 UTC  CROP  P02 P02_c15.jpg scan_box=1244,830,1680,945 size=700x185
2026-12-01 15:25:37 UTC  CROP  P03 P03_c01.jpg scan_box=325,1054,573,1170 size=700x327
2026-12-01 15:25:37 UTC  CROP  P05 P05_c01.jpg scan_box=1221,1097,1346,1181 size=700x470
2026-12-01 15:25:37 UTC  CROP  P06 P06_c01.jpg scan_box=497,1165,792,1246 size=700x192
2026-12-01 15:25:37 UTC  CROP  P08 P08_c01.jpg scan_box=406,1252,596,1342 size=700x332
2026-12-01 15:25:37 UTC  CROP  P10 P10_c01.jpg scan_box=1603,1266,1666,1353 size=507x700
2026-12-01 15:25:37 UTC  CROP  P11 P11_c01.jpg scan_box=784,1327,1087,1426 size=700x229
2026-12-01 15:25:38 UTC  CROP  P11 P11_c02.jpg scan_box=1062,1330,1380,1442 size=700x247
2026-12-01 15:25:38 UTC  CROP  P12 P12_c01.jpg scan_box=1435,1353,1664,1450 size=700x297
2026-12-01 15:25:38 UTC  CROP  P13 P13_c01.jpg scan_box=1083,1425,1330,1501 size=700x215
2026-12-01 15:25:38 UTC  CROP  P15 P15_c01.jpg scan_box=1264,1576,1357,1650 size=700x557
2026-12-01 15:25:38 UTC  CROP  P17 P17_c01.jpg scan_box=490,1748,779,1819 size=700x172
2026-12-01 15:25:38 UTC  CROP  P18 P18_c01.jpg scan_box=882,1705,1135,1792 size=700x241
2026-12-01 15:25:38 UTC  CROP  P19 P19_c01.jpg scan_box=1367,1710,1506,1825 size=700x579
2026-12-01 15:25:38 UTC  CROP  P20 P20_c01.jpg scan_box=1496,1713,1660,1817 size=700x444
2026-12-01 15:25:38 UTC  CROP  P21 P21_c01.jpg scan_box=495,1815,573,1894 size=691x700
2026-12-01 15:25:38 UTC  CROP  P22 P22_c01.jpg scan_box=1079,1814,1279,1897 size=700x290
2026-12-01 15:25:38 UTC  CROP  P23 P23_c01.jpg scan_box=398,1901,831,1987 size=700x139
2026-12-01 15:26:06 UTC  CROP  P24 P24_c01.jpg scan_box=319,1965,483,2352 size=297x700
2026-12-01 15:26:06 UTC  CROP  P24 P24_c02.jpg scan_box=624,1961,935,2136 size=700x394
2026-12-01 15:26:06 UTC  CROP  P24 P24_c03.jpg scan_box=625,2133,938,2258 size=700x280
2026-12-01 15:26:06 UTC  CROP  P24 P24_c04.jpg scan_box=643,2240,941,2344 size=700x244
2026-12-01 15:26:06 UTC  CROP  P24 P24_c05.jpg scan_box=899,2178,1156,2345 size=700x455
2026-12-01 15:26:06 UTC  CROP  P24 P24_c06.jpg scan_box=1170,1964,1509,2148 size=700x380
2026-12-01 15:26:06 UTC  CROP  P24 P24_c07.jpg scan_box=1159,2122,1519,2258 size=700x264
2026-12-01 15:26:06 UTC  CROP  P24 P24_c08.jpg scan_box=1167,2230,1594,2347 size=700x192
2026-12-01 15:26:06 UTC  CROP  P24 P24_c09.jpg scan_box=1328,2303,1598,2347 size=700x114
2026-12-01 15:26:06 UTC  CROP  P02 P02_c16.jpg scan_box=712,372,845,469 size=700x511 on=G01
2026-12-01 15:26:06 UTC  CROP  P17 P17_c02.jpg scan_box=328,1752,542,1825 size=700x239 on=G03
2026-12-01 15:26:06 UTC  CROP  P17 P17_c03.jpg scan_box=605,1748,779,1825 size=700x310 on=G03
2026-12-01 15:26:06 UTC  CROP  P03 P03_c02.jpg scan_box=241,1158,488,1245 size=700x247 on=G02
2026-12-01 15:26:07 UTC  CROP  P12 P12_c02.jpg scan_box=1561,1365,1641,1441 size=700x665 on=G02
2026-12-01 15:26:07 UTC  CROP  P23 P23_c02.jpg scan_box=1199,1575,1660,1662 size=700x132 on=G03
2026-12-01 15:26:31 UTC  CROP  P24 P24_c10.jpg scan_box=1154,2259,1674,2351 size=700x124 on=page.jpg
2026-12-01 15:26:31 UTC  CROP  P02 P02_c17.jpg scan_box=323,804,597,1026 size=700x567 on=G01
2026-12-01 15:26:31 UTC  CROP  P02 P02_c18.jpg scan_box=148,127,320,1012 size=136x700 on=G01
2026-12-01 15:26:31 UTC  CROP  P12 P12_c03.jpg scan_box=1444,1368,1579,1434 size=700x342 on=G02
2026-12-01 15:27:19 UTC  READINGS  places=18 letters=26 seen_sha256=ac2941b878e1f71f1082e3edfc15eda8605e21defc4a576151409aa63c802d67
2026-12-01 15:28:28 UTC  CROP  P23 P23_c03.jpg scan_box=621,1897,750,1973 size=700x412 on=G03
2026-12-01 15:28:28 UTC  CROP  P17 P17_c04.jpg scan_box=250,1750,788,1823 size=700x95 on=G03
2026-12-01 15:28:28 UTC  CROP  P02 P02_c19.jpg scan_box=190,817,325,929 size=700x581 on=G01
2026-12-01 15:30:12 UTC  APPLY  places=18 changed=4 page_sha256=676433ac55634ed6d4763256aa3ad5f278a6efaab7551c5039201ffa9d95a947 answers_sha256=8b46d90d63b21bf7cc7b8ec6609b5fa183960ebb65dfeb9e0730f4e9064cf0bd unknown_commands=0
2026-12-01 15:30:13 UTC  DONE  all conditions hold
2026-12-01 15:34:32 UTC  DONE  all conditions hold
```
