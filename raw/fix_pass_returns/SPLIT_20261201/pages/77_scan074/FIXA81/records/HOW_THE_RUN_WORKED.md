# How the run worked: FIXA81_77_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA81_77_074

Page: cote 77, scan 74. Written by tools/done.py from out/progress.log, 2026-12-01 15:44:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:21:43 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=23
2026-12-01 15:22:08 UTC  CROP  P01 P01_c01.jpg scan_box=181,161,353,230 size=700x281
2026-12-01 15:22:08 UTC  CROP  P01 P01_c02.jpg scan_box=183,238,485,320 size=700x190
2026-12-01 15:22:08 UTC  CROP  P02 P02_c01.jpg scan_box=620,364,949,442 size=700x166
2026-12-01 15:22:09 UTC  CROP  P03 P03_c01.jpg scan_box=645,500,902,618 size=700x321
2026-12-01 15:22:09 UTC  CROP  P03 P03_c02.jpg scan_box=1150,487,1576,598 size=700x182
2026-12-01 15:22:09 UTC  CROP  P05 P05_c01.jpg scan_box=624,604,892,728 size=700x324
2026-12-01 15:22:09 UTC  CROP  P05 P05_c02.jpg scan_box=1080,616,1293,702 size=700x283
2026-12-01 15:22:09 UTC  CROP  P06 P06_c01.jpg scan_box=346,773,447,839 size=700x457
2026-12-01 15:22:09 UTC  CROP  P07 P07_c01.jpg scan_box=1278,681,1634,800 size=700x234
2026-12-01 15:22:09 UTC  CROP  P09 P09_c01.jpg scan_box=1065,783,1407,857 size=700x151
2026-12-01 15:22:09 UTC  CROP  P09 P09_c02.jpg scan_box=1432,772,1631,841 size=700x243
2026-12-01 15:22:09 UTC  CROP  P10 P10_c01.jpg scan_box=150,974,263,1053 size=700x489
2026-12-01 15:22:09 UTC  CROP  P11 P11_c01.jpg scan_box=1103,908,1393,987 size=700x191
2026-12-01 15:22:09 UTC  CROP  P12 P12_c01.jpg scan_box=537,1013,1037,1123 size=700x154
2026-12-01 15:22:09 UTC  CROP  P12 P12_c02.jpg scan_box=1241,1001,1580,1110 size=700x225
2026-12-01 15:22:09 UTC  CROP  P14 P14_c01.jpg scan_box=402,1228,696,1328 size=700x238
2026-12-01 15:22:09 UTC  CROP  P15 P15_c01.jpg scan_box=1439,1122,1595,1278 size=700x700
2026-12-01 15:22:09 UTC  CROP  P16 P16_c01.jpg scan_box=846,1306,993,1408 size=700x486
2026-12-01 15:22:09 UTC  CROP  P17 P17_c01.jpg scan_box=1232,1272,1557,1356 size=700x181
2026-12-01 15:22:09 UTC  CROP  P18 P18_c01.jpg scan_box=432,1400,887,1522 size=700x188
2026-12-01 15:22:10 UTC  CROP  P20 P20_c01.jpg scan_box=430,1709,817,1805 size=700x174
2026-12-01 15:22:10 UTC  CROP  P21 P21_c01.jpg scan_box=1424,1685,1617,1770 size=700x308
2026-12-01 15:22:10 UTC  CROP  P22 P22_c01.jpg scan_box=180,1817,285,1916 size=700x660
2026-12-01 15:22:10 UTC  CROP  P23 P23_c01.jpg scan_box=875,1791,1000,1873 size=700x459
2026-12-01 15:22:10 UTC  CROP  P24 P24_c01.jpg scan_box=1004,1774,1115,1865 size=700x574
2026-12-01 15:22:10 UTC  CROP  P25 P25_c01.jpg scan_box=461,1890,755,1981 size=700x217
2026-12-01 15:22:10 UTC  CROP  P27 P27_c01.jpg scan_box=1399,1977,1578,2085 size=700x422
2026-12-01 15:22:10 UTC  CROP  P28 P28_c01.jpg scan_box=185,2116,706,2211 size=700x128
2026-12-01 15:25:06 UTC  CROP  P28 P28_c02.jpg scan_box=600,2149,947,2257 size=700x218 on=page.jpg
2026-12-01 15:25:07 UTC  CROP  P28 P28_c03.jpg scan_box=159,2109,641,2221 size=700x163 on=page.jpg
2026-12-01 15:25:32 UTC  READINGS  places=23 letters=33 seen_sha256=ed87a4d14264ee622aa926372f9f4ff50f9ac86e5c64d1a9ef828f2e728f81e0
2026-12-01 15:26:07 UTC  CROP  P25 P25_c02.jpg scan_box=651,1912,750,1963 size=700x361
2026-12-01 15:26:07 UTC  CROP  P12 P12_c03.jpg scan_box=1246,1002,1348,1082 size=700x549
2026-12-01 15:26:07 UTC  CROP  P05 P05_c03.jpg scan_box=650,642,725,708 size=700x616
2026-12-01 15:27:28 UTC  APPLY  places=23 changed=6 page_sha256=cfe27ff05b396e6fb8f69829bcaa630aed4c99d6fabee6f6e7834df6a8c92ee5 answers_sha256=d1d43b9fed3d785bee9bc1dc779bd53e3fafaa563fcb0297a215d4e6b91e30ab unknown_commands=0
2026-12-01 15:27:53 UTC  DONE  all conditions hold
2026-12-01 15:44:44 UTC  DONE  all conditions hold
```
