# How the run worked: FIXA116_69_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA116_69_018

Page: cote 69, scan 18. Written by tools/done.py from out/progress.log, 2026-12-01 15:46:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 15:15:38 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=28
2026-12-01 15:16:18 UTC  CROP  P01 P01_c01.jpg scan_box=405,27,928,111 size=700x112
2026-12-01 15:16:18 UTC  CROP  P02 P02_c01.jpg scan_box=939,56,1004,97 size=700x442
2026-12-01 15:16:18 UTC  CROP  P03 P03_c01.jpg scan_box=992,109,1056,173 size=700x700
2026-12-01 15:16:18 UTC  CROP  P04 P04_c01.jpg scan_box=1618,118,1670,174 size=650x700
2026-12-01 15:16:19 UTC  CROP  P05 P05_c01.jpg scan_box=777,181,887,243 size=700x395
2026-12-01 15:16:19 UTC  CROP  P06 P06_c01.jpg scan_box=451,313,704,421 size=700x299
2026-12-01 15:16:19 UTC  CROP  P06 P06_c02.jpg scan_box=828,289,1126,456 size=700x392
2026-12-01 15:16:19 UTC  CROP  P08 P08_c01.jpg scan_box=1149,440,1439,528 size=700x212
2026-12-01 15:16:19 UTC  CROP  P09 P09_c01.jpg scan_box=435,516,719,595 size=700x195
2026-12-01 15:16:19 UTC  CROP  P10 P10_c01.jpg scan_box=723,501,859,571 size=700x360
2026-12-01 15:16:20 UTC  CROP  P11 P11_c01.jpg scan_box=269,596,489,675 size=700x251
2026-12-01 15:16:20 UTC  CROP  P12 P12_c01.jpg scan_box=530,602,705,677 size=700x300
2026-12-01 15:16:20 UTC  CROP  P13 P13_c01.jpg scan_box=276,669,724,781 size=700x175
2026-12-01 15:16:20 UTC  CROP  P13 P13_c02.jpg scan_box=696,673,1059,774 size=700x195
2026-12-01 15:16:20 UTC  CROP  P15 P15_c01.jpg scan_box=196,890,640,994 size=700x164 on=page.jpg
2026-12-01 15:16:21 UTC  CROP  P17 P17_c01.jpg scan_box=415,1262,481,1336 size=624x700
2026-12-01 15:16:21 UTC  CROP  P18 P18_c01.jpg scan_box=933,1241,1222,1325 size=700x203
2026-12-01 15:16:21 UTC  CROP  P19 P19_c01.jpg scan_box=940,1362,1006,1426 size=700x679
2026-12-01 15:16:21 UTC  CROP  P20 P20_c01.jpg scan_box=258,1456,342,1531 size=700x625
2026-12-01 15:16:21 UTC  CROP  P21 P21_c01.jpg scan_box=1140,1436,1250,1538 size=700x649
2026-12-01 15:16:21 UTC  CROP  P22 P22_c01.jpg scan_box=1259,1649,1347,1710 size=700x485
2026-12-01 15:16:22 UTC  CROP  P23 P23_c01.jpg scan_box=368,1729,602,1798 size=700x206
2026-12-01 15:16:22 UTC  CROP  P24 P24_c01.jpg scan_box=1011,1723,1214,1803 size=700x276
2026-12-01 15:16:22 UTC  CROP  P25 P25_c01.jpg scan_box=1311,1690,1488,1809 size=700x471
2026-12-01 15:16:22 UTC  CROP  P26 P26_c01.jpg scan_box=240,1829,421,1884 size=700x213
2026-12-01 15:16:22 UTC  CROP  P27 P27_c01.jpg scan_box=474,1981,635,2053 size=700x313
2026-12-01 15:16:22 UTC  CROP  P28 P28_c01.jpg scan_box=365,2126,453,2217 size=677x700
2026-12-01 15:16:22 UTC  CROP  P29 P29_c01.jpg scan_box=1069,2145,1295,2235 size=700x279
2026-12-01 15:16:22 UTC  CROP  P30 P30_c01.jpg scan_box=1302,2147,1625,2260 size=700x245
2026-12-01 15:16:23 UTC  CROP  P31 P31_c01.jpg scan_box=941,2254,1229,2326 size=700x175
2026-12-01 15:16:37 UTC  CROP  P01 P01_c02.jpg scan_box=473,16,545,85 size=700x671
2026-12-01 15:16:37 UTC  CROP  P05 P05_c02.jpg scan_box=822,178,873,241 size=567x700
2026-12-01 15:16:37 UTC  CROP  P15 P15_c02.jpg scan_box=1422,877,1674,964 size=700x242
2026-12-01 15:16:37 UTC  CROP  P15 P15_c03.jpg scan_box=257,970,558,1062 size=700x214
2026-12-01 15:16:37 UTC  CROP  P06 P06_c03.jpg scan_box=845,377,1138,457 size=700x191
2026-12-01 15:16:37 UTC  CROP  P31 P31_c02.jpg scan_box=890,2245,1239,2345 size=700x201
2026-12-01 15:17:31 UTC  READINGS  places=28 letters=50 seen_sha256=76e37691c66ff49e46c2b9293bc9c97676a29fd9f412a68ecc314fc3ccad8360
2026-12-01 15:17:54 UTC  CROP  P06 P06_c04.jpg scan_box=678,317,844,397 size=700x337
2026-12-01 15:17:54 UTC  CROP  P06 P06_c05.jpg scan_box=574,313,649,414 size=520x700
2026-12-01 15:17:54 UTC  CROP  P12 P12_c02.jpg scan_box=583,605,675,680 size=700x571
2026-12-01 15:17:54 UTC  CROP  P13 P13_c03.jpg scan_box=395,671,525,779 size=700x582
2026-12-01 15:17:54 UTC  CROP  P17 P17_c02.jpg scan_box=281,1250,485,1338 size=700x302
2026-12-01 15:17:54 UTC  CROP  P25 P25_c02.jpg scan_box=1378,1694,1489,1801 size=700x675
2026-12-01 15:17:54 UTC  CROP  P22 P22_c02.jpg scan_box=1260,1647,1595,1705 size=700x121
2026-12-01 15:19:08 UTC  APPLY  places=28 changed=11 page_sha256=98a708fbda9eb312545c82527783cb74d244ae7df09c8f6a85e19e1092046480 answers_sha256=bb0036ac6213c795494316005c5058564b424ac3e1cfe10d76f224c69dd6475e unknown_commands=0
2026-12-01 15:19:22 UTC  DONE  all conditions hold
2026-12-01 15:46:47 UTC  DONE  all conditions hold
```
