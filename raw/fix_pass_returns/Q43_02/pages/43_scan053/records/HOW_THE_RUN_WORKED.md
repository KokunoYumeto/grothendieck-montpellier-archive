# How the run worked: Q43_02_43_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q43_02_43_053

Page: cote 43, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:52 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=23
2026-12-02 09:03:44 UTC  CROP  P01 P01_c01.jpg scan_box=249,38,675,251 size=700x350
2026-12-02 09:03:44 UTC  CROP  P02 P02_c01.jpg scan_box=370,251,804,348 size=700x156
2026-12-02 09:03:44 UTC  CROP  P03 P03_c01.jpg scan_box=62,429,395,555 size=700x265
2026-12-02 09:03:44 UTC  CROP  P04 P04_c01.jpg scan_box=385,432,569,793 size=357x700
2026-12-02 09:03:44 UTC  CROP  P05 P05_c01.jpg scan_box=115,806,535,1168 size=700x603
2026-12-02 09:03:45 UTC  CROP  P06 P06_c01.jpg scan_box=1209,790,1495,890 size=700x245
2026-12-02 09:03:45 UTC  CROP  P07 P07_c01.jpg scan_box=790,875,1101,999 size=700x279
2026-12-02 09:03:45 UTC  CROP  P08 P08_c01.jpg scan_box=836,881,1102,993 size=700x295
2026-12-02 09:03:45 UTC  CROP  P09 P09_c01.jpg scan_box=892,1018,1435,1182 size=700x211
2026-12-02 09:03:45 UTC  CROP  P10 P10_c01.jpg scan_box=1117,1266,1246,1338 size=700x391
2026-12-02 09:03:46 UTC  CROP  P11 P11_c01.jpg scan_box=1233,1238,1327,1343 size=627x700
2026-12-02 09:03:46 UTC  CROP  P12 P12_c01.jpg scan_box=972,1339,1144,1420 size=700x330
2026-12-02 09:03:46 UTC  CROP  P13 P13_c01.jpg scan_box=1190,1339,1283,1389 size=700x376
2026-12-02 09:03:46 UTC  CROP  P14 P14_c01.jpg scan_box=1436,1331,1541,1382 size=700x340
2026-12-02 09:03:46 UTC  CROP  P15 P15_c01.jpg scan_box=1272,1393,1417,1441 size=700x232
2026-12-02 09:03:47 UTC  CROP  P16 P16_c01.jpg scan_box=1200,1466,1368,1514 size=700x200
2026-12-02 09:03:47 UTC  CROP  P17 P17_c01.jpg scan_box=1069,1520,1171,1570 size=700x343
2026-12-02 09:03:47 UTC  CROP  P19 P19_c01.jpg scan_box=625,1595,1003,1658 size=700x117
2026-12-02 09:03:47 UTC  CROP  P20 P20_c01.jpg scan_box=1101,1574,1323,1668 size=700x296
2026-12-02 09:03:47 UTC  CROP  P21 P21_c01.jpg scan_box=1443,1576,1628,1632 size=700x212
2026-12-02 09:03:47 UTC  CROP  P22 P22_c01.jpg scan_box=942,1676,1508,1752 size=700x94
2026-12-02 09:03:48 UTC  CROP  P23 P23_c01.jpg scan_box=578,1750,1364,1821 size=700x63
2026-12-02 09:04:56 UTC  CROP  P03 P03_c02.jpg scan_box=649,411,986,531 size=700x249
2026-12-02 09:04:56 UTC  CROP  P05 P05_c02.jpg scan_box=57,579,286,782 size=700x621 on=G01
2026-12-02 09:04:56 UTC  CROP  P07 P07_c02.jpg scan_box=118,804,533,1156 size=700x594
2026-12-02 09:04:56 UTC  CROP  P23 P23_c02.jpg scan_box=746,1754,1005,1820 size=700x178
2026-12-02 09:06:02 UTC  READINGS  places=22 letters=39 seen_sha256=0e7793156cb6adc2d8469536265bb2df492a1797d6acf3830cfa7f6898e776df
2026-12-02 09:07:23 UTC  CROP  P23 P23_c03.jpg scan_box=1030,1740,1367,1816 size=700x158
2026-12-02 09:09:52 UTC  APPLY  places=22 changed=13 page_sha256=98405d86a28beaf09663c606d75189789c8fd852163abc8b273f0f136e860bbe answers_sha256=ce7e97575b99c966c32355abbbcc77721e488e64c0083bea2b39c8ff78e9dbac unknown_commands=0
2026-12-02 09:09:52 UTC  DONE  all conditions hold
2026-12-02 09:47:40 UTC  DONE  all conditions hold
```
