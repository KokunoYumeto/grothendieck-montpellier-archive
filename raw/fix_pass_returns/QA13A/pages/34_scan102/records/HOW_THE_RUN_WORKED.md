# How the run worked: QA13A_34_102

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run QA13A_34_102

Page: cote 34, scan 102. Written by tools/done.py from out/progress.log, 2026-12-01 12:50:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 11 |
| SKELETON | 5 |
| STROKE | 21 |

| confidence | places |
|---|---|
| high | 24 |
| low | 1 |
| medium | 12 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 12:13:19 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=35
2026-12-01 12:13:43 UTC  CROP  P03 P03_c01.jpg scan_box=365,368,580,429 size=700x199
2026-12-01 12:13:44 UTC  CROP  P04 P04_c01.jpg scan_box=594,362,663,430 size=700x690
2026-12-01 12:13:44 UTC  CROP  P07 P07_c01.jpg scan_box=598,448,672,513 size=700x615
2026-12-01 12:13:44 UTC  CROP  P08 P08_c01.jpg scan_box=701,446,1003,518 size=700x167
2026-12-01 12:13:44 UTC  CROP  P09 P09_c01.jpg scan_box=243,599,425,687 size=700x338
2026-12-01 12:13:44 UTC  CROP  P12 P12_c01.jpg scan_box=1389,653,1598,720 size=700x224
2026-12-01 12:13:44 UTC  CROP  P13 P13_c01.jpg scan_box=607,751,901,826 size=700x179
2026-12-01 12:13:44 UTC  CROP  P14 P14_c01.jpg scan_box=1300,811,1485,881 size=700x265
2026-12-01 12:13:45 UTC  CROP  P15 P15_c01.jpg scan_box=636,974,919,1063 size=700x220
2026-12-01 12:13:45 UTC  CROP  P16 P16_c01.jpg scan_box=199,1067,682,1197 size=700x188
2026-12-01 12:13:45 UTC  CROP  P18 P18_c01.jpg scan_box=1092,1146,1214,1211 size=700x373
2026-12-01 12:13:56 UTC  CROP  P20 P20_c01.jpg scan_box=1379,1327,1581,1424 size=700x336
2026-12-01 12:13:56 UTC  CROP  P25 P25_c01.jpg scan_box=433,1642,509,1704 size=700x571
2026-12-01 12:13:57 UTC  CROP  P27 P27_c01.jpg scan_box=1585,1602,1658,1676 size=691x700
2026-12-01 12:13:57 UTC  CROP  P28 P28_c01.jpg scan_box=1401,1659,1633,1718 size=700x178
2026-12-01 12:13:57 UTC  CROP  P29 P29_c01.jpg scan_box=806,1803,908,1863 size=700x412
2026-12-01 12:13:57 UTC  CROP  P30 P30_c01.jpg scan_box=671,1859,1160,1934 size=700x107
2026-12-01 12:13:57 UTC  CROP  P31 P31_c01.jpg scan_box=676,1949,1068,2013 size=700x114
2026-12-01 12:13:57 UTC  CROP  P32 P32_c01.jpg scan_box=739,1994,1100,2060 size=700x128
2026-12-01 12:13:57 UTC  CROP  P33 P33_c01.jpg scan_box=930,2022,1104,2066 size=700x177
2026-12-01 12:13:58 UTC  CROP  P36 P36_c01.jpg scan_box=41,7,141,76 size=700x483 on=page.jpg
2026-12-01 12:13:58 UTC  CROP  P37 P37_c01.jpg scan_box=30,228,194,388 size=700x683 on=page.jpg
2026-12-01 12:14:17 UTC  CROP  P05 P05_c01.jpg scan_box=1037,365,1105,426 size=700x628
2026-12-01 12:14:17 UTC  CROP  P08 P08_c02.jpg scan_box=1433,521,1572,596 size=700x378
2026-12-01 12:14:17 UTC  CROP  P10 P10_c01.jpg scan_box=1304,577,1457,653 size=700x348
2026-12-01 12:14:17 UTC  CROP  P17 P17_c01.jpg scan_box=246,1097,597,1189 size=700x183
2026-12-01 12:14:17 UTC  CROP  P21 P21_c01.jpg scan_box=255,1501,401,1570 size=700x331
2026-12-01 12:14:17 UTC  CROP  P34 P34_c01.jpg scan_box=543,2062,665,2118 size=700x321
2026-12-01 12:14:51 UTC  READINGS  places=37 letters=61 seen_sha256=ad2a8296950c6ac3e51d5068291f0bc020395dbcdf09f393a45f3cf22834d3d2
2026-12-01 12:15:23 UTC  CROP  P30 P30_c02.jpg scan_box=741,1866,867,1931 size=700x361
2026-12-01 12:15:23 UTC  CROP  P32 P32_c02.jpg scan_box=739,1992,1092,2047 size=700x109
2026-12-01 12:15:23 UTC  CROP  P33 P33_c02.jpg scan_box=935,2024,1106,2066 size=700x172
2026-12-01 12:15:23 UTC  CROP  P08 P08_c03.jpg scan_box=877,455,1001,504 size=700x277
2026-12-01 12:15:24 UTC  CROP  P35 P35_c01.jpg scan_box=686,2069,937,2126 size=700x159
2026-12-01 12:16:16 UTC  APPLY  places=37 changed=15 page_sha256=94dc16dd79837c66e6bc8490a6cbb0020ec1904a6d7ba198cb419c015a4cd7cb answers_sha256=4094a80a613acd3bb36d230b8cdf5eca086c8449dfe085ab459385f9e15ebb54 unknown_commands=0
2026-12-01 12:16:33 UTC  DONE  all conditions hold
2026-12-01 12:44:41 UTC  DONE  all conditions hold
2026-12-01 12:49:53 UTC  APPLY  places=37 changed=16 page_sha256=b7bec3eef838374a336e7bf246de1a6439d2e597d9cad888d7022b093ac54d83 answers_sha256=2552c40727b13d5dc57b2756fab7dc707df56d40946f0a68fdd37eb98c854bea unknown_commands=0
2026-12-01 12:49:53 UTC  DONE  all conditions hold
2026-12-01 12:50:11 UTC  DONE  all conditions hold
```
