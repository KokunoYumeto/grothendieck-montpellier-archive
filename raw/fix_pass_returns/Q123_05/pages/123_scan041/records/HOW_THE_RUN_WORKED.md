# How the run worked: Q123_05_123_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_05_123_041

Page: cote 123, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 08:41:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 52 place pictures, 14 `_his` pictures |
| step 2, cut with crop.py | 57 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

52 places listed.

| by choice | places |
|---|---|
| a letter | 21 |
| mine | 9 |
| open | 22 |

| decided by | places |
|---|---|
| INK | 17 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 23 |

| confidence | places |
|---|---|
| high | 27 |
| low | 8 |
| medium | 17 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 34 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:32:47 UTC  PLACES  places=52 pictures=5 his=14 placed_by_map=61
2026-12-03 08:34:48 UTC  CROP  P02 P02_c01.jpg scan_box=1354,76,1473,138 size=700x365
2026-12-03 08:34:48 UTC  CROP  P03 P03_c01.jpg scan_box=1143,183,1242,224 size=700x290
2026-12-03 08:34:48 UTC  CROP  P04 P04_c01.jpg scan_box=935,210,1321,304 size=700x170
2026-12-03 08:34:48 UTC  CROP  P05 P05_c01.jpg scan_box=786,305,1216,365 size=700x98
2026-12-03 08:34:48 UTC  CROP  P07 P07_c01.jpg scan_box=1107,302,1262,397 size=700x429
2026-12-03 08:34:49 UTC  CROP  P08 P08_c01.jpg scan_box=862,401,1075,458 size=700x187
2026-12-03 08:34:49 UTC  CROP  P11 P11_c01.jpg scan_box=263,502,513,556 size=700x151
2026-12-03 08:34:49 UTC  CROP  P12 P12_c01.jpg scan_box=508,488,613,541 size=700x353
2026-12-03 08:34:49 UTC  CROP  P13 P13_c01.jpg scan_box=916,559,1087,625 size=700x270
2026-12-03 08:34:49 UTC  CROP  P15 P15_c01.jpg scan_box=656,641,904,698 size=700x161
2026-12-03 08:34:49 UTC  CROP  P17 P17_c01.jpg scan_box=1132,621,1325,695 size=700x268
2026-12-03 08:34:49 UTC  CROP  P19 P19_c01.jpg scan_box=176,673,243,748 size=625x700
2026-12-03 08:34:50 UTC  CROP  P20 P20_c01.jpg scan_box=1218,698,1641,819 size=700x200
2026-12-03 08:34:50 UTC  CROP  P21 P21_c01.jpg scan_box=1255,746,1646,860 size=700x204
2026-12-03 08:34:50 UTC  CROP  P22 P22_c01.jpg scan_box=1317,780,1652,864 size=700x176
2026-12-03 08:34:50 UTC  CROP  P24 P24_c01.jpg scan_box=1402,867,1639,933 size=700x195
2026-12-03 08:34:50 UTC  CROP  P25 P25_c01.jpg scan_box=1505,774,1646,837 size=700x313
2026-12-03 08:34:50 UTC  CROP  P26 P26_c01.jpg scan_box=1081,968,1481,1034 size=700x116
2026-12-03 08:34:51 UTC  CROP  P27 P27_c01.jpg scan_box=1511,970,1652,1036 size=700x328
2026-12-03 08:34:51 UTC  CROP  P28 P28_c01.jpg scan_box=1241,966,1445,1016 size=700x172
2026-12-03 08:34:51 UTC  CROP  P29 P29_c01.jpg scan_box=1457,961,1639,1031 size=700x269
2026-12-03 08:34:51 UTC  CROP  P30 P30_c01.jpg scan_box=349,993,618,1102 size=700x284
2026-12-03 08:34:51 UTC  CROP  P31 P31_c01.jpg scan_box=980,986,1117,1034 size=700x245
2026-12-03 08:34:51 UTC  CROP  P32 P32_c01.jpg scan_box=365,1076,609,1151 size=700x215
2026-12-03 08:34:52 UTC  CROP  P33 P33_c01.jpg scan_box=704,1069,964,1134 size=700x175
2026-12-03 08:34:52 UTC  CROP  P34 P34_c01.jpg scan_box=1161,1025,1380,1096 size=700x227
2026-12-03 08:34:52 UTC  CROP  P36 P36_c01.jpg scan_box=956,1117,1328,1183 size=700x124
2026-12-03 08:34:52 UTC  CROP  P37 P37_c01.jpg scan_box=676,1170,868,1235 size=700x237
2026-12-03 08:34:52 UTC  CROP  P38 P38_c01.jpg scan_box=836,1142,952,1219 size=700x465
2026-12-03 08:34:52 UTC  CROP  P39 P39_c01.jpg scan_box=955,1144,1055,1217 size=700x511
2026-12-03 08:35:29 UTC  CROP  P43 P43_c01.jpg scan_box=1120,1227,1293,1283 size=700x227
2026-12-03 08:35:29 UTC  CROP  P44 P44_c01.jpg scan_box=1330,1183,1499,1270 size=700x360
2026-12-03 08:35:29 UTC  CROP  P45 P45_c01.jpg scan_box=1184,1268,1534,1334 size=700x132
2026-12-03 08:35:29 UTC  CROP  P46 P46_c01.jpg scan_box=384,1421,511,1480 size=700x325
2026-12-03 08:35:30 UTC  CROP  P47 P47_c01.jpg scan_box=1152,1386,1615,1492 size=700x160 on=G04
2026-12-03 08:35:30 UTC  CROP  P48 P48_c01.jpg scan_box=1188,1518,1314,1580 size=700x344
2026-12-03 08:35:30 UTC  CROP  P49 P49_c01.jpg scan_box=1453,1500,1537,1551 size=700x425
2026-12-03 08:35:30 UTC  CROP  P50 P50_c01.jpg scan_box=266,1673,375,1723 size=700x321
2026-12-03 08:35:30 UTC  CROP  P51 P51_c01.jpg scan_box=1496,1598,1615,1657 size=700x347
2026-12-03 08:35:30 UTC  CROP  P52 P52_c01.jpg scan_box=1248,1708,1510,1779 size=700x190
2026-12-03 08:35:30 UTC  CROP  P53 P53_c01.jpg scan_box=1502,1699,1611,1762 size=700x405
2026-12-03 08:35:31 UTC  CROP  P54 P54_c01.jpg scan_box=1082,1802,1260,1853 size=700x201
2026-12-03 08:35:31 UTC  CROP  P55 P55_c01.jpg scan_box=1326,1850,1567,1896 size=700x134
2026-12-03 08:35:31 UTC  CROP  P56 P56_c01.jpg scan_box=1322,1864,1511,1938 size=700x274
2026-12-03 08:35:31 UTC  CROP  P57 P57_c01.jpg scan_box=810,1951,970,2022 size=700x311
2026-12-03 08:35:31 UTC  CROP  P58 P58_c01.jpg scan_box=1276,1922,1563,1989 size=700x163
2026-12-03 08:35:31 UTC  CROP  P59 P59_c01.jpg scan_box=195,2011,280,2075 size=700x527
2026-12-03 08:35:32 UTC  CROP  P60 P60_c01.jpg scan_box=283,2021,418,2090 size=700x358
2026-12-03 08:35:32 UTC  CROP  P61 P61_c01.jpg scan_box=1404,2018,1618,2087 size=700x226
2026-12-03 08:35:32 UTC  CROP  P63 P63_c01.jpg scan_box=20,971,323,1167 size=700x453 on=G03
2026-12-03 08:35:32 UTC  CROP  P64 P64_c01.jpg scan_box=20,1153,475,1327 size=700x268 on=G03
2026-12-03 08:35:32 UTC  CROP  P65 P65_c01.jpg scan_box=25,1552,202,1762 size=590x700
2026-12-03 08:35:32 UTC  CROP  P24 P24_c02.jpg scan_box=1278,844,1506,885 size=700x126 on=G03
2026-12-03 08:35:32 UTC  CROP  P25 P25_c02.jpg scan_box=1427,927,1653,984 size=700x177 on=G03
2026-12-03 08:35:33 UTC  CROP  P26 P26_c02.jpg scan_box=878,980,1051,1039 size=700x239 on=G03
2026-12-03 08:35:33 UTC  CROP  P27 P27_c02.jpg scan_box=1123,982,1229,1027 size=700x297 on=G03
2026-12-03 08:35:33 UTC  CROP  P36 P36_c02.jpg scan_box=1086,1082,1440,1150 size=700x134 on=G03
2026-12-03 08:37:03 UTC  READINGS  places=52 letters=103 seen_sha256=5f36926a31a8c27b1a4ce6c1f76bfe76ba599ca52836068553c2a8ca4dcd5cb2
2026-12-03 08:41:36 UTC  APPLY  places=52 changed=18 page_sha256=08c23cc899de528765e2975eced7e2085b613709d21fe0ecabc965873c6cae77 answers_sha256=c6586cd47711d3962c7cf368838c81f11274bdee3f870cc2d83223a1d5490977 unknown_commands=0
2026-12-03 08:41:36 UTC  DONE  all conditions hold
```
