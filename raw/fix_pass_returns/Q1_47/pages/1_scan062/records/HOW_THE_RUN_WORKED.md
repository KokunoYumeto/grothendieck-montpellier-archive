# How the run worked: Q1_47_1_062

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_47_1_062

Page: cote 1, scan 62. Written by tools/done.py from out/progress.log, 2026-12-02 09:00:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 40 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

40 places listed.

| by choice | places |
|---|---|
| a letter | 25 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 16 |
| PAGE | 3 |
| SKELETON | 9 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 29 |
| low | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 31 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:31 UTC  PLACES  places=40 pictures=7 his=1 placed_by_map=47
2026-12-02 08:11:34 UTC  CROP  P01 P01_c01.jpg scan_box=1031,99,1328,195 size=700x226
2026-12-02 08:11:34 UTC  CROP  P02 P02_c01.jpg scan_box=269,279,353,357 size=700x650
2026-12-02 08:11:34 UTC  CROP  P03 P03_c01.jpg scan_box=353,287,544,364 size=700x282
2026-12-02 08:11:34 UTC  CROP  P04 P04_c01.jpg scan_box=659,304,776,362 size=700x347
2026-12-02 08:11:34 UTC  CROP  P05 P05_c01.jpg scan_box=269,364,498,441 size=700x235
2026-12-02 08:11:34 UTC  CROP  P06 P06_c01.jpg scan_box=697,450,929,532 size=700x247
2026-12-02 08:11:34 UTC  CROP  P07 P07_c01.jpg scan_box=1132,450,1598,544 size=700x141
2026-12-02 08:11:35 UTC  CROP  P08 P08_c01.jpg scan_box=878,525,986,596 size=700x460
2026-12-02 08:11:35 UTC  CROP  P09 P09_c01.jpg scan_box=1016,535,1155,602 size=700x337
2026-12-02 08:11:35 UTC  CROP  P11 P11_c01.jpg scan_box=1565,531,1692,605 size=700x408
2026-12-02 08:11:35 UTC  CROP  P13 P13_c01.jpg scan_box=973,585,1170,657 size=700x256
2026-12-02 08:11:35 UTC  CROP  P14 P14_c01.jpg scan_box=494,624,1332,706 size=700x68
2026-12-02 08:11:35 UTC  CROP  P15 P15_c01.jpg scan_box=471,680,923,750 size=700x108
2026-12-02 08:11:35 UTC  CROP  P16 P16_c01.jpg scan_box=1039,679,1228,740 size=700x226
2026-12-02 08:11:36 UTC  CROP  P17 P17_c01.jpg scan_box=1233,708,1397,772 size=700x273
2026-12-02 08:11:36 UTC  CROP  P18 P18_c01.jpg scan_box=301,714,968,799 size=700x89
2026-12-02 08:11:36 UTC  CROP  P18 P18_c02.jpg scan_box=971,797,1318,894 size=700x196
2026-12-02 08:11:36 UTC  CROP  P19 P19_c01.jpg scan_box=305,905,494,990 size=700x315
2026-12-02 08:11:36 UTC  CROP  P20 P20_c01.jpg scan_box=679,894,842,981 size=700x374
2026-12-02 08:11:36 UTC  CROP  P21 P21_c01.jpg scan_box=1471,948,1686,1007 size=700x192
2026-12-02 08:11:36 UTC  CROP  P22 P22_c01.jpg scan_box=308,984,582,1047 size=700x161
2026-12-02 08:11:37 UTC  CROP  P23 P23_c01.jpg scan_box=766,988,1397,1068 size=700x89
2026-12-02 08:11:37 UTC  CROP  P24 P24_c01.jpg scan_box=1342,1013,1461,1076 size=700x371
2026-12-02 08:11:37 UTC  CROP  P25 P25_c01.jpg scan_box=1469,1022,1569,1072 size=700x350
2026-12-02 08:11:37 UTC  CROP  P27 P27_c01.jpg scan_box=963,1062,1636,1140 size=700x81
2026-12-02 08:11:37 UTC  CROP  P28 P28_c01.jpg scan_box=1160,1097,1612,1200 size=700x160
2026-12-02 08:11:37 UTC  CROP  P29 P29_c01.jpg scan_box=400,1171,496,1229 size=700x423
2026-12-02 08:11:38 UTC  CROP  P31 P31_c01.jpg scan_box=1166,1194,1601,1282 size=700x142
2026-12-02 08:11:38 UTC  CROP  P33 P33_c01.jpg scan_box=1108,1242,1393,1352 size=700x270
2026-12-02 08:11:38 UTC  CROP  P34 P34_c01.jpg scan_box=880,1336,1367,1461 size=700x180
2026-12-02 08:11:38 UTC  CROP  P35 P35_c01.jpg scan_box=1436,1397,1577,1474 size=700x382
2026-12-02 08:11:38 UTC  CROP  P36 P36_c01.jpg scan_box=772,1451,1381,1558 size=700x123
2026-12-02 08:11:38 UTC  CROP  P37 P37_c01.jpg scan_box=703,1542,751,1608 size=509x700
2026-12-02 08:11:38 UTC  CROP  P38 P38_c01.jpg scan_box=720,1627,950,1699 size=700x219
2026-12-02 08:11:39 UTC  CROP  P39 P39_c01.jpg scan_box=1175,1636,1276,1701 size=700x450
2026-12-02 08:11:39 UTC  CROP  P40 P40_c01.jpg scan_box=595,1775,1244,1867 size=700x99
2026-12-02 08:11:39 UTC  CROP  P42 P42_c01.jpg scan_box=739,1887,1063,1952 size=700x140
2026-12-02 08:11:39 UTC  CROP  P43 P43_c01.jpg scan_box=1391,1899,1538,1959 size=700x286
2026-12-02 08:11:39 UTC  CROP  P48 P48_c01.jpg scan_box=38,777,403,1357 size=441x700 on=page.jpg
2026-12-02 08:11:39 UTC  CROP  P49 P49_c01.jpg scan_box=38,1267,406,1836 size=453x700 on=page.jpg
2026-12-02 08:13:43 UTC  CROP  X01 X01_c01.jpg scan_box=722,1618,1151,1701 size=700x135 on=G05
2026-12-02 08:13:43 UTC  CROP  P18 P18_c03.jpg scan_box=427,779,505,843 size=700x574
2026-12-02 08:13:44 UTC  CROP  P48 P48_c02.jpg scan_box=3,15,298,630 size=336x700 on=page.jpg
2026-12-02 08:13:44 UTC  CROP  P01 P01_c02.jpg scan_box=511,83,956,158 size=700x118
2026-12-02 08:13:44 UTC  CROP  P45 P45_c01.jpg scan_box=1435,1976,1661,2038 size=700x192
2026-12-02 08:13:44 UTC  CROP  P11 P11_c02.jpg scan_box=263,588,662,649 size=700x107
2026-12-02 08:14:51 UTC  READINGS  places=40 letters=78 seen_sha256=68997c36c4f28dd029995a37d9c9617645536bcd92ca53975a1c6a1c3ea1128f
2026-12-02 08:16:38 UTC  CROP  P12 P12_c01.jpg scan_box=854,581,1277,652 size=700x117 on=G02
2026-12-02 08:16:38 UTC  CROP  X02 X02_c01.jpg scan_box=1011,534,1162,600 size=700x306 on=G02
2026-12-02 08:18:35 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 08:18:53 UTC  APPLY  places=40 changed=11 page_sha256=2ac38e395c72b11ca7729eb67e983b2782468a632717ae2ca5325b6b37fb8e8b answers_sha256=210afc8a7acf4ee726f538277dd976601b461088a88e1cd798c9b74b2e1de33f unknown_commands=0
2026-12-02 08:18:53 UTC  DONE  all conditions hold
2026-12-02 08:44:36 UTC  APPLY  places=40 changed=11 page_sha256=2ac38e395c72b11ca7729eb67e983b2782468a632717ae2ca5325b6b37fb8e8b answers_sha256=a80e52a214a9c7b40cc00981637d9f5878bf2890fafa5671eda671db73c40ae0 unknown_commands=0
2026-12-02 08:44:36 UTC  DONE  all conditions hold
2026-12-02 09:00:50 UTC  DONE  all conditions hold
```
