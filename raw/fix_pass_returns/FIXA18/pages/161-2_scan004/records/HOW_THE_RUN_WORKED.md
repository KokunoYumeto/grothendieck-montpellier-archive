# How the run worked: FIXA18_161-2_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA18_161-2_004

Page: cote 161-2, scan 4. Written by tools/done.py from out/progress.log, 2026-12-01 11:35:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 52 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

52 places listed.

| by choice | places |
|---|---|
| a letter | 39 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 13 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 29 |

| confidence | places |
|---|---|
| high | 39 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:43:16 UTC  PLACES  places=52 pictures=6 his=0 placed_by_map=52
2026-12-01 10:44:06 UTC  CROP  P02 P02_c01.jpg scan_box=625,194,826,248 size=700x188
2026-12-01 10:44:07 UTC  CROP  P05 P05_c01.jpg scan_box=482,326,664,380 size=700x208
2026-12-01 10:44:07 UTC  CROP  P07 P07_c01.jpg scan_box=694,397,791,440 size=700x310
2026-12-01 10:44:07 UTC  CROP  P09 P09_c01.jpg scan_box=1077,373,1242,423 size=700x212
2026-12-01 10:44:08 UTC  CROP  P13 P13_c01.jpg scan_box=1035,463,1192,529 size=700x294
2026-12-01 10:44:08 UTC  CROP  P15 P15_c01.jpg scan_box=449,540,571,603 size=700x361
2026-12-01 10:44:08 UTC  CROP  P16 P16_c01.jpg scan_box=231,582,295,666 size=533x700
2026-12-01 10:44:09 UTC  CROP  P18 P18_c01.jpg scan_box=643,581,791,664 size=700x393
2026-12-01 10:44:09 UTC  CROP  P19 P19_c01.jpg scan_box=1336,600,1507,668 size=700x278
2026-12-01 10:44:10 UTC  CROP  P20 P20_c01.jpg scan_box=733,669,866,732 size=700x332
2026-12-01 10:44:10 UTC  CROP  P22 P22_c01.jpg scan_box=465,734,528,813 size=558x700
2026-12-01 10:44:10 UTC  CROP  P23 P23_c01.jpg scan_box=1139,732,1299,806 size=700x324
2026-12-01 10:44:11 UTC  CROP  P24 P24_c01.jpg scan_box=872,821,1153,887 size=700x164
2026-12-01 10:44:28 UTC  CROP  P27 P27_c01.jpg scan_box=533,1037,954,1115 size=700x130
2026-12-01 10:44:28 UTC  CROP  P27 P27_c02.jpg scan_box=947,1040,1325,1116 size=700x141
2026-12-01 10:44:29 UTC  CROP  P28 P28_c01.jpg scan_box=371,1122,516,1183 size=700x294
2026-12-01 10:44:29 UTC  CROP  P31 P31_c01.jpg scan_box=1044,1192,1122,1261 size=700x619
2026-12-01 10:44:29 UTC  CROP  P35 P35_c01.jpg scan_box=1061,1353,1304,1420 size=700x193
2026-12-01 10:44:30 UTC  CROP  P37 P37_c01.jpg scan_box=501,1440,606,1487 size=700x313
2026-12-01 10:44:30 UTC  CROP  P38 P38_c01.jpg scan_box=628,1437,706,1487 size=700x449
2026-12-01 10:44:31 UTC  CROP  P39 P39_c01.jpg scan_box=713,1416,985,1484 size=700x175
2026-12-01 10:44:31 UTC  CROP  P40 P40_c01.jpg scan_box=1001,1439,1141,1505 size=700x330
2026-12-01 10:44:31 UTC  CROP  P41 P41_c01.jpg scan_box=317,1522,399,1568 size=700x393
2026-12-01 10:44:32 UTC  CROP  P43 P43_c01.jpg scan_box=1015,1523,1076,1568 size=700x516
2026-12-01 10:44:32 UTC  CROP  P46 P46_c01.jpg scan_box=703,1682,809,1757 size=700x495 on=G05
2026-12-01 10:44:33 UTC  CROP  P47 P47_c01.jpg scan_box=1258,1708,1331,1766 size=700x556
2026-12-01 10:44:33 UTC  CROP  P49 P49_c01.jpg scan_box=534,1746,597,1801 size=700x611
2026-12-01 10:44:33 UTC  CROP  P50 P50_c01.jpg scan_box=1009,1751,1201,1808 size=700x208
2026-12-01 10:44:34 UTC  CROP  P51 P51_c01.jpg scan_box=441,1819,785,1886 size=700x136
2026-12-01 10:44:34 UTC  CROP  P52 P52_c01.jpg scan_box=303,1904,693,1966 size=700x111
2026-12-01 10:44:35 UTC  CROP  P52 P52_c02.jpg scan_box=290,1953,957,2046 size=700x98
2026-12-01 10:44:35 UTC  CROP  P52 P52_c03.jpg scan_box=297,2054,765,2118 size=700x96
2026-12-01 10:44:35 UTC  CROP  P52 P52_c04.jpg scan_box=295,2126,711,2228 size=700x172
2026-12-01 10:44:36 UTC  CROP  P52 P52_c05.jpg scan_box=1256,2124,1660,2223 size=700x172
2026-12-01 10:48:49 UTC  READINGS  places=52 letters=85 seen_sha256=79ad705970edf3773d8edef397a00443142a704b7a685e9524f17ea0134c9253
2026-12-01 10:49:15 UTC  CROP  P33 P33_c01.jpg scan_box=489,1353,598,1412 size=700x379
2026-12-01 10:49:15 UTC  CROP  P44 P44_c01.jpg scan_box=1038,1593,1104,1645 size=700x552
2026-12-01 10:49:16 UTC  CROP  P51 P51_c02.jpg scan_box=641,1835,707,1884 size=700x520
2026-12-01 10:49:16 UTC  CROP  P52 P52_c06.jpg scan_box=607,2129,664,2179 size=700x614
2026-12-01 10:49:16 UTC  CROP  P09 P09_c02.jpg scan_box=612,378,832,440 size=700x197 on=G01
2026-12-01 10:50:28 UTC  APPLY  places=52 changed=13 page_sha256=8b43bf8613626f41ad67a5112074b1600f41617736fa51e20a5b83518c314c09 answers_sha256=09e177834fcedd9f7f2766b41c596158cfb6a2e348e277a45a28cc7ecc6d803f unknown_commands=0
2026-12-01 10:50:50 UTC  DONE  all conditions hold
2026-12-01 11:34:25 UTC  DONE  all conditions hold
2026-12-01 11:35:14 UTC  DONE  all conditions hold
```
