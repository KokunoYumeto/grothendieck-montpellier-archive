# How the run worked: FIXA06_43_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA06_43_007

Page: cote 43, scan 7. Written by tools/done.py from out/progress.log, 2026-12-01 10:39:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:12:52 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=0
2026-12-01 10:13:08 UTC  CROP  P01 P01_c01.jpg scan_box=771,19,1183,90 size=700x121
2026-12-01 10:13:09 UTC  CROP  P02 P02_c01.jpg scan_box=710,162,1343,256 size=700x104 on=G01
2026-12-01 10:13:09 UTC  CROP  P03 P03_c01.jpg scan_box=307,275,779,332 size=700x85
2026-12-01 10:13:09 UTC  CROP  P04 P04_c01.jpg scan_box=306,365,714,503 size=700x237
2026-12-01 10:13:09 UTC  CROP  P06 P06_c01.jpg scan_box=803,537,1377,637 size=700x122 on=page.jpg
2026-12-01 10:13:09 UTC  CROP  P07 P07_c01.jpg scan_box=948,671,1111,751 size=700x344
2026-12-01 10:13:09 UTC  CROP  P08 P08_c01.jpg scan_box=1432,673,1520,733 size=700x477
2026-12-01 10:13:19 UTC  CROP  P09 P09_c01.jpg scan_box=441,778,673,845 size=700x202
2026-12-01 10:13:19 UTC  CROP  P12 P12_c01.jpg scan_box=521,938,719,1007 size=700x244
2026-12-01 10:13:20 UTC  CROP  P12 P12_c02.jpg scan_box=803,901,1037,1000 size=700x296
2026-12-01 10:13:20 UTC  CROP  P13 P13_c01.jpg scan_box=678,1257,842,1337 size=700x341
2026-12-01 10:13:20 UTC  CROP  P13 P13_c02.jpg scan_box=1015,1154,1435,1234 size=700x133
2026-12-01 10:13:20 UTC  CROP  P14 P14_c01.jpg scan_box=1053,1373,1219,1427 size=700x228
2026-12-01 10:13:20 UTC  CROP  P15 P15_c01.jpg scan_box=1297,1374,1404,1428 size=700x353
2026-12-01 10:14:28 UTC  CROP  P18 P18_c01.jpg scan_box=747,1469,954,1527 size=700x196
2026-12-01 10:14:28 UTC  CROP  P19 P19_c01.jpg scan_box=1262,1455,1459,1523 size=700x242
2026-12-01 10:14:28 UTC  CROP  P20 P20_c01.jpg scan_box=351,1551,866,1632 size=700x110
2026-12-01 10:14:29 UTC  CROP  P21 P21_c01.jpg scan_box=924,1555,1458,1639 size=700x110
2026-12-01 10:14:29 UTC  CROP  P22 P22_c01.jpg scan_box=1567,1566,1728,1634 size=700x296
2026-12-01 10:14:29 UTC  CROP  P23 P23_c01.jpg scan_box=578,1904,754,1980 size=700x302
2026-12-01 10:14:29 UTC  CROP  P24 P24_c01.jpg scan_box=1176,1906,1385,1971 size=700x218
2026-12-01 10:14:47 UTC  CROP  P25 P25_c01.jpg scan_box=1146,1981,1372,2078 size=700x300
2026-12-01 10:14:48 UTC  CROP  P27 P27_c01.jpg scan_box=565,2089,822,2150 size=700x166
2026-12-01 10:14:48 UTC  CROP  P30 P30_c01.jpg scan_box=1445,2166,1643,2219 size=700x187
2026-12-01 10:14:48 UTC  CROP  P28 P28_c01.jpg scan_box=1599,2118,1738,2164 size=700x232
2026-12-01 10:14:48 UTC  CROP  P29 P29_c01.jpg scan_box=505,2166,626,2220 size=700x312
2026-12-01 10:15:21 UTC  READINGS  places=31 letters=50 seen_sha256=7472a7fb0017a5599dc18ba4dd685c93209bf2e5e3294482711130f319cfd049
2026-12-01 10:15:32 UTC  CROP  P13 P13_c03.jpg scan_box=1374,1276,1722,1342 size=700x133 on=G05
2026-12-01 10:15:32 UTC  CROP  P13 P13_c04.jpg scan_box=952,1276,1288,1342 size=700x138 on=G05
2026-12-01 10:15:32 UTC  CROP  P30 P30_c02.jpg scan_box=1588,2164,1649,2222 size=700x666
2026-12-01 10:15:32 UTC  CROP  P05 P05_c01.jpg scan_box=445,580,537,620 size=700x304
2026-12-01 10:15:32 UTC  CROP  P13 P13_c05.jpg scan_box=1186,1185,1435,1229 size=700x124 on=G04
2026-12-01 10:16:20 UTC  APPLY  places=31 changed=11 page_sha256=e6fa0545bc1f3bf51844f7880f0870de6d0910e3c4c221f2670abd0038c2d81e answers_sha256=f2e600112515492045da961ef078f628d5e9e2ba733fe04ba8d6713034c35693 unknown_commands=0
2026-12-01 10:16:36 UTC  DONE  all conditions hold
2026-12-01 10:39:50 UTC  DONE  all conditions hold
```
