# How the run worked: Q119_12_119_158

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_12_119_158

Page: cote 119, scan 158. Written by tools/done.py from out/progress.log, 2026-12-02 19:56:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 38 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

38 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 16 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 7 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 27 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:47:15 UTC  PLACES  places=38 pictures=6 his=0 placed_by_map=29
2026-12-02 19:48:32 UTC  CROP  P01 P01_c01.jpg scan_box=207,177,314,268 size=700x595
2026-12-02 19:48:33 UTC  CROP  P02 P02_c01.jpg scan_box=328,187,409,268 size=700x700
2026-12-02 19:48:33 UTC  CROP  P03 P03_c01.jpg scan_box=474,200,884,281 size=700x138
2026-12-02 19:48:33 UTC  CROP  P05 P05_c01.jpg scan_box=222,408,437,463 size=700x179
2026-12-02 19:48:34 UTC  CROP  P06 P06_c01.jpg scan_box=419,413,491,462 size=700x476
2026-12-02 19:48:34 UTC  CROP  P07 P07_c01.jpg scan_box=517,409,708,459 size=700x183
2026-12-02 19:48:34 UTC  CROP  P08 P08_c01.jpg scan_box=230,446,661,478 size=700x52
2026-12-02 19:48:35 UTC  CROP  P09 P09_c01.jpg scan_box=254,460,407,506 size=700x210
2026-12-02 19:48:35 UTC  CROP  P10 P10_c01.jpg scan_box=410,437,950,507 size=700x91
2026-12-02 19:48:36 UTC  CROP  P11 P11_c01.jpg scan_box=222,491,305,584 size=625x700
2026-12-02 19:48:36 UTC  CROP  P12 P12_c01.jpg scan_box=347,498,410,581 size=531x700
2026-12-02 19:48:36 UTC  CROP  P13 P13_c01.jpg scan_box=225,656,485,730 size=700x199
2026-12-02 19:48:37 UTC  CROP  P14 P14_c01.jpg scan_box=444,664,578,728 size=700x334
2026-12-02 19:48:37 UTC  CROP  P15 P15_c01.jpg scan_box=553,654,873,730 size=700x166
2026-12-02 19:48:38 UTC  CROP  P16 P16_c01.jpg scan_box=175,873,298,989 size=700x660
2026-12-02 19:48:38 UTC  CROP  P17 P17_c01.jpg scan_box=685,1087,1071,1152 size=700x118
2026-12-02 19:48:38 UTC  CROP  P18 P18_c01.jpg scan_box=801,1164,1031,1240 size=700x231
2026-12-02 19:48:39 UTC  CROP  P19 P19_c01.jpg scan_box=1048,1173,1135,1228 size=700x443
2026-12-02 19:48:39 UTC  CROP  P20 P20_c01.jpg scan_box=1155,1166,1347,1260 size=700x343
2026-12-02 19:48:40 UTC  CROP  P21 P21_c01.jpg scan_box=532,1318,842,1431 size=700x255
2026-12-02 19:48:40 UTC  CROP  P23 P23_c01.jpg scan_box=727,1441,1093,1551 size=700x210
2026-12-02 19:48:40 UTC  CROP  P24 P24_c01.jpg scan_box=876,1544,1174,1640 size=700x226
2026-12-02 19:48:41 UTC  CROP  P25 P25_c01.jpg scan_box=499,1604,990,1673 size=700x98
2026-12-02 19:48:41 UTC  CROP  P26 P26_c01.jpg scan_box=1030,1712,1207,1771 size=700x233 on=G06
2026-12-02 19:48:41 UTC  CROP  P27 P27_c01.jpg scan_box=745,1824,1315,1899 size=700x92 on=G06
2026-12-02 19:48:42 UTC  CROP  P28 P28_c01.jpg scan_box=577,1915,884,2004 size=700x203 on=G06
2026-12-02 19:48:42 UTC  CROP  P29 P29_c01.jpg scan_box=906,1922,1409,2010 size=700x122
2026-12-02 19:48:43 UTC  CROP  P30 P30_c01.jpg scan_box=1436,1509,1540,1715 size=353x700 on=G05
2026-12-02 19:48:43 UTC  CROP  P31 P31_c01.jpg scan_box=1181,1543,1326,1633 size=700x434 on=G05
2026-12-02 19:48:44 UTC  CROP  P32 P32_c01.jpg scan_box=1184,1566,1322,1629 size=700x320
2026-12-02 19:48:44 UTC  CROP  P34 P34_c01.jpg scan_box=1203,1712,1352,1774 size=700x291
2026-12-02 19:48:45 UTC  CROP  P35 P35_c01.jpg scan_box=1199,1772,1347,1870 size=700x464
2026-12-02 19:48:45 UTC  CROP  P36 P36_c01.jpg scan_box=1432,1762,1573,1856 size=700x467
2026-12-02 19:48:46 UTC  CROP  P37 P37_c01.jpg scan_box=894,1647,1065,1872 size=532x700
2026-12-02 19:48:46 UTC  CROP  P38 P38_c01.jpg scan_box=987,1862,1174,1941 size=700x296
2026-12-02 19:50:07 UTC  READINGS  places=38 letters=70 seen_sha256=17b2bcc090d9cd2957f6350555b8acb65b4b0b5f43ec1e4431dd5abd8a31a426
2026-12-02 19:52:28 UTC  CROP  P03 P03_c02.jpg scan_box=893,191,1088,269 size=700x280 on=G01
2026-12-02 19:52:28 UTC  CROP  P31 P31_c02.jpg scan_box=856,1602,1075,1706 size=700x332 on=G06
2026-12-02 19:52:29 UTC  CROP  P32 P32_c02.jpg scan_box=992,1863,1174,1940 size=700x296 on=G06
2026-12-02 19:52:30 UTC  CROP  P34 P34_c02.jpg scan_box=1193,1760,1568,1874 size=700x213 on=G06
2026-12-02 19:52:30 UTC  CROP  P38 P38_c02.jpg scan_box=622,2130,788,2343 size=546x700 on=G06
2026-12-02 19:52:30 UTC  CROP  P39 P39_c01.jpg scan_box=1200,347,1372,436 size=700x362 on=G02
2026-12-02 19:52:31 UTC  CROP  P40 P40_c01.jpg scan_box=942,644,1584,844 size=700x218 on=G02
2026-12-02 19:52:31 UTC  CROP  X01 X01_c01.jpg scan_box=443,1071,704,1214 size=700x384 on=G04
2026-12-02 19:56:12 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-02 19:56:29 UTC  APPLY  places=38 changed=22 page_sha256=45c19e95d085efe272625994f4df025a934736355d604fb7ebd16a1792ba7ad4 answers_sha256=81bf61f62acf8f0a97b3eddf50edd04a193b51205d8218576443ab1459e98f0f unknown_commands=0
2026-12-02 19:56:29 UTC  DONE  all conditions hold
```
