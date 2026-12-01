# How the run worked: FIXA16_43_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_202

Page: cote 43, scan 202. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 16 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 9 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 11 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:14:19 UTC  PLACES  places=30 pictures=5 his=0 placed_by_map=27
2026-12-01 11:15:01 UTC  CROP  P01 P01_c01.jpg scan_box=176,47,314,117 size=700x355
2026-12-01 11:15:01 UTC  CROP  P02 P02_c01.jpg scan_box=976,53,1324,145 size=700x185
2026-12-01 11:15:02 UTC  CROP  P03 P03_c01.jpg scan_box=1500,77,1582,154 size=700x657
2026-12-01 11:15:02 UTC  CROP  P04 P04_c01.jpg scan_box=1076,148,1206,235 size=700x468
2026-12-01 11:15:16 UTC  CROP  P05 P05_c01.jpg scan_box=1288,319,1682,441 size=700x217
2026-12-01 11:15:17 UTC  CROP  P06 P06_c01.jpg scan_box=738,416,927,502 size=700x319
2026-12-01 11:15:17 UTC  CROP  P07 P07_c01.jpg scan_box=249,506,635,599 size=700x169
2026-12-01 11:15:17 UTC  CROP  P08 P08_c01.jpg scan_box=542,610,724,694 size=700x323
2026-12-01 11:15:32 UTC  CROP  P09 P09_c01.jpg scan_box=496,825,847,894 size=700x138
2026-12-01 11:15:33 UTC  CROP  P10 P10_c01.jpg scan_box=580,910,878,997 size=700x204
2026-12-01 11:15:33 UTC  CROP  P11 P11_c01.jpg scan_box=38,1028,741,1222 size=700x193 on=G03
2026-12-01 11:15:34 UTC  CROP  P11 P11_c02.jpg scan_box=56,1203,540,1306 size=700x149 on=G03
2026-12-01 11:15:45 UTC  CROP  P09 P09_c02.jpg scan_box=194,817,802,940 size=700x142 on=page.jpg
2026-12-01 11:15:46 UTC  CROP  P10 P10_c02.jpg scan_box=714,894,1160,1032 size=700x217
2026-12-01 11:15:46 UTC  CROP  P11 P11_c03.jpg scan_box=27,1272,492,1545 size=700x411
2026-12-01 11:15:47 UTC  CROP  P11 P11_c04.jpg scan_box=1,1407,263,1686 size=657x700
2026-12-01 11:15:58 UTC  CROP  P12 P12_c01.jpg scan_box=514,1382,908,1454 size=700x128
2026-12-01 11:15:58 UTC  CROP  P13 P13_c01.jpg scan_box=425,1443,678,1509 size=700x183
2026-12-01 11:15:59 UTC  CROP  P14 P14_c01.jpg scan_box=644,1440,779,1505 size=700x337
2026-12-01 11:15:59 UTC  CROP  P15 P15_c01.jpg scan_box=598,1488,747,1550 size=700x291
2026-12-01 11:16:08 UTC  CROP  P16 P16_c01.jpg scan_box=582,1521,798,1579 size=700x188
2026-12-01 11:16:09 UTC  CROP  P17 P17_c01.jpg scan_box=541,1560,757,1625 size=700x211
2026-12-01 11:16:09 UTC  CROP  P18 P18_c01.jpg scan_box=771,1547,931,1627 size=700x350
2026-12-01 11:16:09 UTC  CROP  P19 P19_c01.jpg scan_box=955,1503,1164,1616 size=700x378
2026-12-01 11:16:27 UTC  CROP  P20 P20_c01.jpg scan_box=864,1596,1026,1681 size=700x367
2026-12-01 11:16:28 UTC  CROP  P21 P21_c01.jpg scan_box=1021,1590,1140,1670 size=700x471
2026-12-01 11:16:28 UTC  CROP  P22 P22_c01.jpg scan_box=212,1701,490,1811 size=700x277
2026-12-01 11:16:28 UTC  CROP  P22 P22_c02.jpg scan_box=490,1674,863,1774 size=700x188
2026-12-01 11:16:49 UTC  CROP  P23 P23_c01.jpg scan_box=394,1836,765,1955 size=700x225
2026-12-01 11:16:49 UTC  CROP  P24 P24_c01.jpg scan_box=404,1917,856,2010 size=700x144
2026-12-01 11:16:50 UTC  CROP  P25 P25_c01.jpg scan_box=320,2004,947,2108 size=700x116
2026-12-01 11:16:50 UTC  CROP  P26 P26_c01.jpg scan_box=1023,1991,1155,2083 size=700x488
2026-12-01 11:17:12 UTC  CROP  P27 P27_c01.jpg scan_box=4,2103,135,2159 size=700x299
2026-12-01 11:17:12 UTC  CROP  P28 P28_c01.jpg scan_box=1187,1712,1632,1890 size=700x280 on=G04
2026-12-01 11:17:13 UTC  CROP  P29 P29_c01.jpg scan_box=1214,2033,1650,2137 size=700x167 on=G05
2026-12-01 11:17:13 UTC  CROP  P30 P30_c01.jpg scan_box=14,1405,274,1702 size=613x700 on=G04
2026-12-01 11:17:30 UTC  CROP  P27 P27_c02.jpg scan_box=1255,1739,1584,1827 size=700x187 on=G04
2026-12-01 11:17:30 UTC  CROP  P28 P28_c02.jpg scan_box=57,1560,285,1671 size=700x341 on=G04
2026-12-01 11:17:31 UTC  CROP  P11 P11_c05.jpg scan_box=244,1478,354,1644 size=464x700
2026-12-01 11:17:31 UTC  CROP  P11 P11_c06.jpg scan_box=662,1091,725,1156 size=678x700 on=G03
2026-12-01 11:18:27 UTC  READINGS  places=30 letters=52 seen_sha256=9d122af41cb18ad32b3128c338ba57ab12e51d86d3db88f27e94e33bec72df01
2026-12-01 11:18:42 UTC  CROP  P02 P02_c02.jpg scan_box=981,86,1265,149 size=700x155
2026-12-01 11:18:42 UTC  CROP  P04 P04_c02.jpg scan_box=1199,148,1488,233 size=700x206
2026-12-01 11:18:43 UTC  CROP  P07 P07_c02.jpg scan_box=508,515,654,583 size=700x326
2026-12-01 11:18:43 UTC  CROP  P08 P08_c02.jpg scan_box=542,623,715,676 size=700x214
2026-12-01 11:19:08 UTC  CROP  P23 P23_c02.jpg scan_box=536,1861,668,1935 size=700x392
2026-12-01 11:19:09 UTC  CROP  P24 P24_c02.jpg scan_box=560,1932,716,1997 size=700x292
2026-12-01 11:19:09 UTC  CROP  P25 P25_c02.jpg scan_box=320,1998,473,2081 size=700x380
2026-12-01 11:19:09 UTC  CROP  P25 P25_c03.jpg scan_box=577,2002,732,2081 size=700x357
2026-12-01 11:19:27 UTC  CROP  P28 P28_c03.jpg scan_box=33,1416,204,1479 size=700x258 on=G04
2026-12-01 11:19:27 UTC  CROP  P28 P28_c04.jpg scan_box=18,1456,162,1515 size=700x287 on=G04
2026-12-01 11:19:28 UTC  CROP  P24 P24_c03.jpg scan_box=698,1900,945,2014 size=700x323
2026-12-01 11:19:28 UTC  CROP  P26 P26_c02.jpg scan_box=1052,2000,1150,2075 size=700x536
2026-12-01 11:19:54 UTC  CROP  P06 P06_c02.jpg scan_box=749,425,875,495 size=700x389
2026-12-01 11:19:55 UTC  CROP  P18 P18_c02.jpg scan_box=740,1561,970,1621 size=700x183
2026-12-01 11:19:55 UTC  CROP  P18 P18_c03.jpg scan_box=437,912,566,980 size=700x369 on=G03
2026-12-01 11:19:56 UTC  CROP  P03 P03_c02.jpg scan_box=1339,80,1592,164 size=700x232
2026-12-01 11:21:36 UTC  APPLY  places=30 changed=17 page_sha256=d2e89d81f3bb36813f1c04da5d759852a843c53c4f118627886610444df7b5b6 answers_sha256=894583d93f445b382e0ee2029a752beb69eb9b14dc59e38486a829cf620bb42a unknown_commands=0
2026-12-01 11:22:02 UTC  DONE  all conditions hold
2026-12-01 11:33:59 UTC  DONE  all conditions hold
```
