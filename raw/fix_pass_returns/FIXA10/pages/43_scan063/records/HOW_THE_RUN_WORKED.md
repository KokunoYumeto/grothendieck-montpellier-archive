# How the run worked: FIXA10_43_063

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA10_43_063

Page: cote 43, scan 63. Written by tools/done.py from out/progress.log, 2026-12-01 10:52:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 46 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:33:19 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=0
2026-12-01 10:33:54 UTC  CROP  P01 P01_c01.jpg scan_box=40,75,103,164 size=496x700
2026-12-01 10:33:54 UTC  CROP  P01 P01_c02.jpg scan_box=106,77,186,166 size=629x700
2026-12-01 10:33:54 UTC  CROP  P01 P01_c03.jpg scan_box=204,74,378,162 size=700x354
2026-12-01 10:33:54 UTC  CROP  P01 P01_c04.jpg scan_box=201,147,353,196 size=700x226
2026-12-01 10:33:54 UTC  CROP  P02 P02_c01.jpg scan_box=942,179,1141,290 size=700x390 on=page.jpg
2026-12-01 10:33:54 UTC  CROP  P02 P02_c02.jpg scan_box=1113,171,1316,328 size=700x541 on=page.jpg
2026-12-01 10:33:54 UTC  CROP  P03 P03_c01.jpg scan_box=373,335,668,443 size=700x256 on=page.jpg
2026-12-01 10:33:55 UTC  CROP  P04 P04_c01.jpg scan_box=312,439,561,557 size=700x332 on=page.jpg
2026-12-01 10:33:55 UTC  CROP  P04 P04_c02.jpg scan_box=549,439,786,565 size=700x372 on=page.jpg
2026-12-01 10:33:55 UTC  CROP  P05 P05_c01.jpg scan_box=1190,435,1293,542 size=674x700 on=page.jpg
2026-12-01 10:34:13 UTC  CROP  P03 P03_c02.jpg scan_box=450,351,538,431 size=700x636 on=page.jpg
2026-12-01 10:34:13 UTC  CROP  P03 P03_c03.jpg scan_box=549,351,618,431 size=604x700 on=page.jpg
2026-12-01 10:34:13 UTC  CROP  P06 P06_c01.jpg scan_box=371,598,635,683 size=700x225
2026-12-01 10:34:13 UTC  CROP  P06 P06_c02.jpg scan_box=636,612,1016,676 size=700x118
2026-12-01 10:34:13 UTC  CROP  P07 P07_c01.jpg scan_box=454,729,638,812 size=700x316
2026-12-01 10:34:13 UTC  CROP  P07 P07_c02.jpg scan_box=1233,709,1296,762 size=700x589
2026-12-01 10:34:13 UTC  CROP  P08 P08_c01.jpg scan_box=297,897,465,973 size=700x317
2026-12-01 10:34:13 UTC  CROP  P08 P08_c02.jpg scan_box=470,899,655,972 size=700x276
2026-12-01 10:34:14 UTC  CROP  P09 P09_c01.jpg scan_box=855,910,1047,1007 size=700x354
2026-12-01 10:34:36 UTC  CROP  P10 P10_c01.jpg scan_box=1057,916,1326,996 size=700x208
2026-12-01 10:34:36 UTC  CROP  P11 P11_c01.jpg scan_box=1363,916,1651,990 size=700x180
2026-12-01 10:34:36 UTC  CROP  P12 P12_c01.jpg scan_box=545,1000,870,1084 size=700x181 on=page.jpg
2026-12-01 10:34:36 UTC  CROP  P13 P13_c01.jpg scan_box=571,1105,856,1152 size=700x115 on=G03
2026-12-01 10:34:37 UTC  CROP  P14 P14_c01.jpg scan_box=681,1105,758,1147 size=700x382 on=G03
2026-12-01 10:34:37 UTC  CROP  P15 P15_c01.jpg scan_box=562,1167,835,1223 size=700x144
2026-12-01 10:34:37 UTC  CROP  P15 P15_c02.jpg scan_box=564,1249,831,1308 size=700x155
2026-12-01 10:34:37 UTC  CROP  P16 P16_c01.jpg scan_box=221,1393,469,1477 size=700x237 on=page.jpg
2026-12-01 10:34:37 UTC  CROP  P16 P16_c02.jpg scan_box=360,1373,859,1459 size=700x121 on=G03
2026-12-01 10:34:56 UTC  CROP  P17 P17_c01.jpg scan_box=319,1507,610,1580 size=700x176 on=G04
2026-12-01 10:34:56 UTC  CROP  P17 P17_c02.jpg scan_box=770,1501,1035,1570 size=700x182 on=G04
2026-12-01 10:34:56 UTC  CROP  P17 P17_c03.jpg scan_box=358,1706,645,1794 size=700x215 on=page.jpg
2026-12-01 10:34:56 UTC  CROP  P17 P17_c04.jpg scan_box=789,1683,1049,1783 size=700x269 on=page.jpg
2026-12-01 10:34:56 UTC  CROP  P18 P18_c01.jpg scan_box=861,1811,916,1862 size=700x649 on=G05
2026-12-01 10:34:56 UTC  CROP  P19 P19_c01.jpg scan_box=954,1790,1108,1866 size=700x345 on=G05
2026-12-01 10:34:56 UTC  CROP  P19 P19_c02.jpg scan_box=1110,1783,1325,1864 size=700x264 on=G05
2026-12-01 10:34:56 UTC  CROP  P19 P19_c03.jpg scan_box=1320,1783,1524,1863 size=700x275 on=G05
2026-12-01 10:34:56 UTC  CROP  P19 P19_c04.jpg scan_box=1106,1905,1655,2004 size=700x126 on=page.jpg
2026-12-01 10:35:09 UTC  CROP  P19 P19_c05.jpg scan_box=1113,1916,1350,2008 size=700x272 on=page.jpg
2026-12-01 10:35:09 UTC  CROP  P19 P19_c06.jpg scan_box=1464,1908,1671,2008 size=700x338 on=page.jpg
2026-12-01 10:35:09 UTC  CROP  P20 P20_c01.jpg scan_box=1139,2031,1307,2096 size=700x271 on=G06
2026-12-01 10:35:09 UTC  CROP  P20 P20_c02.jpg scan_box=1304,2032,1465,2095 size=700x274 on=G06
2026-12-01 10:35:09 UTC  CROP  P20 P20_c03.jpg scan_box=1481,2027,1668,2100 size=700x273 on=G06
2026-12-01 10:35:09 UTC  CROP  P21 P21_c01.jpg scan_box=213,1870,378,1993 size=700x522 on=page.jpg
2026-12-01 10:35:09 UTC  CROP  P22 P22_c01.jpg scan_box=373,1863,534,1993 size=700x565 on=page.jpg
2026-12-01 10:35:09 UTC  CROP  P23 P23_c01.jpg scan_box=549,1866,687,1997 size=700x664 on=page.jpg
2026-12-01 10:35:09 UTC  CROP  P23 P23_c02.jpg scan_box=740,1870,858,1978 size=700x641 on=page.jpg
2026-12-01 10:35:50 UTC  READINGS  places=23 letters=46 seen_sha256=88e5eaf3525c5ff00000c568416693026068d4c3a2bd765ef14d4b6d7b332ccf
2026-12-01 10:36:15 UTC  CROP  P14 P14_c02.jpg scan_box=353,1182,456,1257 size=700x510 on=G03
2026-12-01 10:36:15 UTC  CROP  P15 P15_c03.jpg scan_box=650,1179,723,1214 size=700x336 on=G03
2026-12-01 10:36:15 UTC  CROP  P15 P15_c04.jpg scan_box=648,1264,731,1302 size=700x320 on=G03
2026-12-01 10:36:15 UTC  CROP  P12 P12_c02.jpg scan_box=545,1000,652,1073 size=700x478 on=page.jpg
2026-12-01 10:36:15 UTC  CROP  P06 P06_c03.jpg scan_box=869,611,1067,685 size=700x262 on=G02
2026-12-01 10:36:15 UTC  CROP  P20 P20_c04.jpg scan_box=1473,2025,1521,2077 size=646x700 on=G06
2026-12-01 10:36:16 UTC  CROP  P17 P17_c05.jpg scan_box=648,990,763,1051 size=700x371 on=G02
2026-12-01 10:37:24 UTC  APPLY  places=23 changed=13 page_sha256=5fa493ed240926ec5c26ec8067f46f748c4a0dd28a9579c4a4059de528952282 answers_sha256=0e922d3efe204d9c96521a48ae24664d53dcdc69507930124fa1efc91cc0a6d1 unknown_commands=0
2026-12-01 10:37:34 UTC  DONE  all conditions hold
2026-12-01 10:52:39 UTC  DONE  all conditions hold
```
