# How the run worked: Q161x2_01_161-2_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_01_161-2_020

Page: cote 161-2, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 60 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 62 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

60 places listed.

| by choice | places |
|---|---|
| a letter | 37 |
| mine | 9 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 3 |
| SENSE | 6 |
| SKELETON | 12 |
| STROKE | 27 |

| confidence | places |
|---|---|
| high | 42 |
| low | 7 |
| medium | 11 |

Flags (out/flags.tsv): 5.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 25 |
| kept, on a close-up | 32 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:17:49 UTC  PLACES  places=60 pictures=6 his=0 placed_by_map=67
2026-12-02 08:18:56 UTC  CROP  P01 P01_c01.jpg scan_box=190,175,255,230 size=700x592
2026-12-02 08:18:57 UTC  CROP  P02 P02_c01.jpg scan_box=266,172,449,227 size=700x210
2026-12-02 08:18:57 UTC  CROP  P04 P04_c01.jpg scan_box=1419,167,1691,231 size=700x165
2026-12-02 08:18:57 UTC  CROP  P06 P06_c01.jpg scan_box=895,236,1159,303 size=700x178
2026-12-02 08:18:57 UTC  CROP  P07 P07_c01.jpg scan_box=1164,242,1248,305 size=700x525
2026-12-02 08:18:57 UTC  CROP  P08 P08_c01.jpg scan_box=1386,226,1454,287 size=700x628
2026-12-02 08:18:58 UTC  CROP  P09 P09_c01.jpg scan_box=621,284,803,338 size=700x208
2026-12-02 08:18:58 UTC  CROP  P10 P10_c01.jpg scan_box=259,297,443,378 size=700x308
2026-12-02 08:18:58 UTC  CROP  P11 P11_c01.jpg scan_box=454,309,549,380 size=700x523
2026-12-02 08:18:58 UTC  CROP  P12 P12_c01.jpg scan_box=701,292,985,375 size=700x205
2026-12-02 08:18:58 UTC  CROP  P13 P13_c01.jpg scan_box=1152,319,1314,381 size=700x268
2026-12-02 08:18:58 UTC  CROP  P14 P14_c01.jpg scan_box=1310,315,1666,380 size=700x128
2026-12-02 08:18:59 UTC  CROP  P15 P15_c01.jpg scan_box=462,358,802,417 size=700x121
2026-12-02 08:18:59 UTC  CROP  P16 P16_c01.jpg scan_box=893,365,1351,425 size=700x92
2026-12-02 08:18:59 UTC  CROP  P17 P17_c01.jpg scan_box=1414,354,1539,418 size=700x358
2026-12-02 08:18:59 UTC  CROP  P18 P18_c01.jpg scan_box=209,404,281,459 size=700x535
2026-12-02 08:18:59 UTC  CROP  P19 P19_c01.jpg scan_box=822,407,1022,453 size=700x161
2026-12-02 08:18:59 UTC  CROP  P21 P21_c01.jpg scan_box=274,468,370,540 size=700x525
2026-12-02 08:19:00 UTC  CROP  P22 P22_c01.jpg scan_box=713,445,1280,567 size=700x151
2026-12-02 08:19:00 UTC  CROP  P23 P23_c01.jpg scan_box=217,551,287,610 size=700x590
2026-12-02 08:19:00 UTC  CROP  P24 P24_c01.jpg scan_box=1028,544,1167,601 size=700x287
2026-12-02 08:19:00 UTC  CROP  P25 P25_c01.jpg scan_box=447,606,862,675 size=700x116
2026-12-02 08:19:00 UTC  CROP  P26 P26_c01.jpg scan_box=404,694,868,789 size=700x143
2026-12-02 08:19:00 UTC  CROP  P26 P26_c02.jpg scan_box=878,689,1267,778 size=700x160
2026-12-02 08:19:01 UTC  CROP  P26 P26_c03.jpg scan_box=1263,694,1674,778 size=700x143
2026-12-02 08:19:01 UTC  CROP  P28 P28_c01.jpg scan_box=1353,778,1517,841 size=700x269
2026-12-02 08:19:01 UTC  CROP  P29 P29_c01.jpg scan_box=284,854,371,921 size=700x539
2026-12-02 08:19:01 UTC  CROP  P30 P30_c01.jpg scan_box=509,861,737,926 size=700x200
2026-12-02 08:19:01 UTC  CROP  P31 P31_c01.jpg scan_box=1198,852,1280,922 size=700x598
2026-12-02 08:19:02 UTC  CROP  P32 P32_c01.jpg scan_box=217,932,287,991 size=700x590
2026-12-02 08:19:02 UTC  CROP  P33 P33_c01.jpg scan_box=584,907,980,998 size=700x161
2026-12-02 08:19:44 UTC  CROP  P35 P35_c01.jpg scan_box=227,1089,303,1151 size=700x571
2026-12-02 08:19:44 UTC  CROP  P36 P36_c01.jpg scan_box=866,1094,963,1155 size=700x440
2026-12-02 08:19:44 UTC  CROP  P37 P37_c01.jpg scan_box=919,1162,1328,1240 size=700x133
2026-12-02 08:19:44 UTC  CROP  P38 P38_c01.jpg scan_box=1434,1173,1568,1236 size=700x329
2026-12-02 08:19:44 UTC  CROP  P39 P39_c01.jpg scan_box=775,1244,959,1311 size=700x255
2026-12-02 08:19:45 UTC  CROP  P41 P41_c01.jpg scan_box=1311,1212,1668,1298 size=700x169
2026-12-02 08:19:45 UTC  CROP  P42 P42_c01.jpg scan_box=1477,1253,1601,1308 size=700x310
2026-12-02 08:19:45 UTC  CROP  P43 P43_c01.jpg scan_box=283,1303,502,1398 size=700x304
2026-12-02 08:19:45 UTC  CROP  P46 P46_c01.jpg scan_box=1010,1403,1124,1476 size=700x448
2026-12-02 08:19:45 UTC  CROP  P47 P47_c01.jpg scan_box=1121,1398,1224,1469 size=700x483
2026-12-02 08:19:45 UTC  CROP  P49 P49_c01.jpg scan_box=898,1539,1003,1618 size=700x527
2026-12-02 08:19:46 UTC  CROP  P50 P50_c01.jpg scan_box=1180,1551,1391,1619 size=700x226
2026-12-02 08:19:46 UTC  CROP  P51 P51_c01.jpg scan_box=1369,1632,1717,1696 size=700x129
2026-12-02 08:19:46 UTC  CROP  P56 P56_c01.jpg scan_box=1314,1782,1506,1852 size=700x255
2026-12-02 08:19:46 UTC  CROP  P58 P58_c01.jpg scan_box=1346,1849,1455,1910 size=700x392
2026-12-02 08:19:46 UTC  CROP  P60 P60_c01.jpg scan_box=865,1949,1054,2004 size=700x204
2026-12-02 08:19:46 UTC  CROP  P61 P61_c01.jpg scan_box=1142,1909,1472,1967 size=700x123
2026-12-02 08:19:47 UTC  CROP  P62 P62_c01.jpg scan_box=721,2022,886,2065 size=700x182
2026-12-02 08:19:47 UTC  CROP  P63 P63_c01.jpg scan_box=899,2007,1107,2066 size=700x199
2026-12-02 08:19:47 UTC  CROP  P64 P64_c01.jpg scan_box=326,2079,437,2124 size=700x284
2026-12-02 08:19:47 UTC  CROP  P65 P65_c01.jpg scan_box=490,2079,617,2145 size=700x364
2026-12-02 08:19:47 UTC  CROP  P66 P66_c01.jpg scan_box=620,2078,767,2134 size=700x267
2026-12-02 08:19:47 UTC  CROP  P67 P67_c01.jpg scan_box=1140,2047,1555,2126 size=700x133
2026-12-02 08:19:47 UTC  CROP  P68 P68_c01.jpg scan_box=61,260,255,529 size=505x700 on=G01
2026-12-02 08:19:48 UTC  CROP  P69 P69_c01.jpg scan_box=3,803,173,1284 size=247x700 on=page.jpg
2026-12-02 08:19:48 UTC  CROP  P69 P69_c02.jpg scan_box=0,1233,256,1584 size=511x700 on=page.jpg
2026-12-02 08:19:48 UTC  CROP  P69 P69_c03.jpg scan_box=0,1560,315,1915 size=621x700 on=page.jpg
2026-12-02 08:19:48 UTC  CROP  P70 P70_c01.jpg scan_box=50,2028,299,2214 size=700x523 on=G06
2026-12-02 08:19:48 UTC  CROP  P26 P26_c04.jpg scan_box=406,710,473,793 size=565x700
2026-12-02 08:19:48 UTC  CROP  P26 P26_c05.jpg scan_box=663,706,723,773 size=627x700
2026-12-02 08:20:40 UTC  CROP  P69 P69_c04.jpg scan_box=3,1504,299,1942 size=473x700 on=page.jpg
2026-12-02 08:22:05 UTC  READINGS  places=60 letters=119 seen_sha256=fd64fd76c8067ef639cfe39b782c9c44bae3cab2d77c41523c15c5dbf40d7c1c
2026-12-02 08:23:35 UTC  CROP  P69 P69_c05.jpg scan_box=94,1682,205,1828 size=532x700 on=page.jpg
2026-12-02 08:23:35 UTC  CROP  P50 P50_c02.jpg scan_box=1073,1549,1556,1623 size=700x107
2026-12-02 08:23:35 UTC  CROP  P09 P09_c02.jpg scan_box=612,286,805,377 size=700x330
2026-12-02 08:25:58 UTC  CROP  X01 X01_c01.jpg scan_box=1071,1552,1345,1616 size=700x164 on=G04
2026-12-02 08:25:59 UTC  CROP  X02 X02_c01.jpg scan_box=489,2075,621,2143 size=700x361 on=G06
2026-12-02 08:29:11 UTC  APPLY  places=60 changed=25 page_sha256=4e70bfeb22d02c5045afc9cae142bacb90ccbff27fb2726ad907bcef83084af8 answers_sha256=3ec702935de6df23235abab654a6e7e14dd503f5f84a9ce2cd1171bd3482b4be unknown_commands=0
2026-12-02 08:29:11 UTC  DONE  all conditions hold
2026-12-02 09:13:26 UTC  READINGS  places=60 letters=119 seen_sha256=f7ce5469cdbfb50643c9213b637a0bf92db74bce6b3eac49ca5274bebf21c629
2026-12-02 09:13:26 UTC  APPLY  places=60 changed=25 page_sha256=4e70bfeb22d02c5045afc9cae142bacb90ccbff27fb2726ad907bcef83084af8 answers_sha256=3ec702935de6df23235abab654a6e7e14dd503f5f84a9ce2cd1171bd3482b4be unknown_commands=0
2026-12-02 09:13:26 UTC  DONE  all conditions hold
2026-12-02 09:14:07 UTC  DONE  all conditions hold
```
