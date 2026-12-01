# How the run worked: FIXA87_77_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_142

Page: cote 77, scan 142. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 43 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 11:06:52 UTC  PLACES  places=25 pictures=9 his=0 placed_by_map=0
2026-12-01 11:07:13 UTC  CROP  P01 P01_c01.jpg scan_box=464,37,562,124 size=700x621 on=G01
2026-12-01 11:07:13 UTC  CROP  P02 P02_c01.jpg scan_box=905,95,1149,219 size=700x356 on=page.jpg
2026-12-01 11:07:13 UTC  CROP  P03 P03_c01.jpg scan_box=602,323,882,463 size=700x350 on=page.jpg
2026-12-01 11:07:13 UTC  CROP  P03 P03_c02.jpg scan_box=822,323,1165,463 size=700x286 on=page.jpg
2026-12-01 11:07:32 UTC  CROP  P04 P04_c01.jpg scan_box=280,590,604,688 size=700x212
2026-12-01 11:07:32 UTC  CROP  P05 P05_c01.jpg scan_box=944,588,1193,683 size=700x267
2026-12-01 11:07:32 UTC  CROP  P06 P06_c01.jpg scan_box=297,683,607,766 size=700x187
2026-12-01 11:07:32 UTC  CROP  P07 P07_c01.jpg scan_box=1034,685,1247,759 size=700x243
2026-12-01 11:07:32 UTC  CROP  P08 P08_c01.jpg scan_box=278,743,434,826 size=700x372
2026-12-01 11:07:47 UTC  CROP  P09 P09_c01.jpg scan_box=766,739,1008,849 size=700x318
2026-12-01 11:07:47 UTC  CROP  P09 P09_c02.jpg scan_box=971,751,1069,827 size=700x543
2026-12-01 11:07:47 UTC  CROP  P10 P10_c01.jpg scan_box=1220,745,1377,833 size=700x392
2026-12-01 11:07:47 UTC  CROP  P11 P11_c01.jpg scan_box=735,824,996,902 size=700x209
2026-12-01 11:07:47 UTC  CROP  P12 P12_c01.jpg scan_box=1172,826,1353,892 size=700x255
2026-12-01 11:07:57 UTC  CROP  P13 P13_c01.jpg scan_box=973,930,1057,1010 size=700x667
2026-12-01 11:07:57 UTC  CROP  P14 P14_c01.jpg scan_box=1229,930,1440,1016 size=700x285
2026-12-01 11:07:58 UTC  CROP  P15 P15_c01.jpg scan_box=311,1037,417,1120 size=700x548
2026-12-01 11:07:58 UTC  CROP  P15 P15_c02.jpg scan_box=460,1028,663,1119 size=700x314
2026-12-01 11:07:58 UTC  CROP  P15 P15_c03.jpg scan_box=589,1027,827,1178 size=700x444
2026-12-01 11:08:10 UTC  CROP  P16 P16_c01.jpg scan_box=911,1202,1207,1337 size=700x319
2026-12-01 11:08:10 UTC  CROP  P17 P17_c01.jpg scan_box=295,1356,746,1500 size=700x224 on=page.jpg
2026-12-01 11:08:10 UTC  CROP  P18 P18_c01.jpg scan_box=1347,1658,1567,1754 size=700x305
2026-12-01 11:08:10 UTC  CROP  P19 P19_c01.jpg scan_box=1376,1687,1664,1819 size=700x321 on=page.jpg
2026-12-01 11:08:10 UTC  CROP  P19 P19_c02.jpg scan_box=303,1703,990,1803 size=700x102 on=page.jpg
2026-12-01 11:08:24 UTC  CROP  P19 P19_c03.jpg scan_box=845,1711,1484,1827 size=700x127 on=page.jpg
2026-12-01 11:08:25 UTC  CROP  P19 P19_c04.jpg scan_box=259,1743,882,1883 size=700x157 on=page.jpg
2026-12-01 11:08:25 UTC  CROP  P20 P20_c01.jpg scan_box=857,2026,1042,2135 size=700x412 on=page.jpg
2026-12-01 11:08:25 UTC  CROP  P21 P21_c01.jpg scan_box=1245,1931,1425,2107 size=700x684 on=page.jpg
2026-12-01 11:08:25 UTC  CROP  P22 P22_c01.jpg scan_box=1160,2191,1315,2291 size=700x452 on=G08
2026-12-01 11:08:38 UTC  CROP  P23 P23_c01.jpg scan_box=1415,2270,1595,2357 size=700x338 on=G08
2026-12-01 11:08:38 UTC  CROP  P23 P23_c02.jpg scan_box=1344,2230,1632,2350 size=700x292 on=page.jpg
2026-12-01 11:08:39 UTC  CROP  P24 P24_c01.jpg scan_box=1516,2234,1680,2350 size=700x495 on=page.jpg
2026-12-01 11:08:39 UTC  CROP  P25 P25_c01.jpg scan_box=19,438,267,742 size=571x700 on=page.jpg
2026-12-01 11:08:53 UTC  CROP  P09 P09_c03.jpg scan_box=819,807,968,866 size=700x277
2026-12-01 11:08:53 UTC  CROP  P07 P07_c02.jpg scan_box=1123,689,1245,765 size=700x436
2026-12-01 11:08:53 UTC  CROP  P05 P05_c02.jpg scan_box=1051,588,1202,666 size=700x362
2026-12-01 11:08:54 UTC  CROP  P18 P18_c02.jpg scan_box=1384,1611,1656,1752 size=700x363 on=page.jpg
2026-12-01 11:08:54 UTC  CROP  P15 P15_c04.jpg scan_box=612,1100,772,1187 size=700x381
2026-12-01 11:09:09 UTC  CROP  P17 P17_c02.jpg scan_box=511,1382,776,1428 size=700x122 on=G05
2026-12-01 11:09:09 UTC  CROP  P17 P17_c03.jpg scan_box=486,1376,830,1472 size=700x195 on=page.jpg
2026-12-01 11:09:09 UTC  CROP  P19 P19_c05.jpg scan_box=1187,1732,1363,1786 size=700x215 on=G06
2026-12-01 11:09:09 UTC  CROP  P21 P21_c02.jpg scan_box=1268,2024,1430,2097 size=700x315 on=G08
2026-12-01 11:09:09 UTC  CROP  P24 P24_c02.jpg scan_box=1556,2258,1652,2314 size=700x408 on=page.jpg
2026-12-01 11:09:54 UTC  READINGS  places=25 letters=42 seen_sha256=b121f8fc7b0175dc0a5571476ed6e009287dec0407ae8e178d8aa699adf289c7
2026-12-01 11:11:09 UTC  CROP  P11 P11_c02.jpg scan_box=239,323,583,467 size=700x293 on=page.jpg
2026-12-01 11:11:09 UTC  CROP  P11 P11_c03.jpg scan_box=725,840,1006,904 size=700x159 on=G04
2026-12-01 11:11:09 UTC  CROP  P16 P16_c02.jpg scan_box=489,1246,933,1349 size=700x162 on=G04
2026-12-01 11:11:09 UTC  CROP  P25 P25_c02.jpg scan_box=75,506,192,638 size=620x700 on=page.jpg
2026-12-01 11:11:09 UTC  CROP  P25 P25_c03.jpg scan_box=83,446,247,567 size=700x516 on=page.jpg
2026-12-01 11:11:24 UTC  CROP  P16 P16_c03.jpg scan_box=807,1252,984,1327 size=700x297 on=G04
2026-12-01 11:11:24 UTC  CROP  P18 P18_c03.jpg scan_box=1516,1615,1608,1716 size=638x700 on=page.jpg
2026-12-01 11:11:24 UTC  CROP  P01 P01_c02.jpg scan_box=495,62,531,104 size=600x700 on=G01
2026-12-01 11:11:24 UTC  CROP  P24 P24_c03.jpg scan_box=1504,2218,1660,2322 size=700x467 on=page.jpg
2026-12-01 11:11:38 UTC  CROP  P16 P16_c04.jpg scan_box=1332,1228,1664,1361 size=700x280 on=page.jpg
2026-12-01 11:11:38 UTC  CROP  P18 P18_c04.jpg scan_box=1453,1660,1489,1694 size=700x661 on=G06
2026-12-01 11:11:38 UTC  CROP  P09 P09_c04.jpg scan_box=844,775,968,844 size=700x390 on=G04
2026-12-01 11:13:01 UTC  APPLY  places=25 changed=13 page_sha256=4f8cac99c2a9271d9ccdea8888b70743c209e3a42e12a7e9c042ddb3b79d2b7f answers_sha256=c7df74087bbfc3da6de1f5ac5902c9c8df02b9b58ae94aabf82665b7c8d69c0d unknown_commands=0
2026-12-01 11:13:23 UTC  CROP  P09 P09_c05.jpg scan_box=983,753,1088,829 size=700x507 on=G04
2026-12-01 11:13:39 UTC  DONE  all conditions hold
2026-12-01 11:19:25 UTC  DONE  all conditions hold
```
