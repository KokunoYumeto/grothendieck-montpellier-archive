# How the run worked: Q1_42_1_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_42_1_036

Page: cote 1, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:14:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 31 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| HIS | 5 |
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 15 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 16 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:43:42 UTC  PLACES  places=27 pictures=4 his=8 placed_by_map=28
2026-12-02 08:45:23 UTC  CROP  P01 P01_c01.jpg scan_box=193,48,376,138 size=700x344
2026-12-02 08:45:23 UTC  CROP  P01 P01_c02.jpg scan_box=437,55,660,138 size=700x261
2026-12-02 08:45:24 UTC  CROP  P02 P02_c01.jpg scan_box=723,51,1069,130 size=700x160
2026-12-02 08:45:24 UTC  CROP  P03 P03_c01.jpg scan_box=898,55,1077,126 size=700x278
2026-12-02 08:45:24 UTC  CROP  P04 P04_c01.jpg scan_box=285,172,558,287 size=700x295
2026-12-02 08:45:24 UTC  CROP  P06 P06_c01.jpg scan_box=246,368,464,494 size=700x405
2026-12-02 08:45:24 UTC  CROP  P08 P08_c01.jpg scan_box=149,599,532,687 size=700x161
2026-12-02 08:45:24 UTC  CROP  P09 P09_c01.jpg scan_box=745,534,1174,643 size=700x178
2026-12-02 08:45:24 UTC  CROP  P09 P09_c02.jpg scan_box=799,648,1292,818 size=700x241
2026-12-02 08:45:25 UTC  CROP  P10 P10_c01.jpg scan_box=881,861,1281,938 size=700x135
2026-12-02 08:45:25 UTC  CROP  P10 P10_c02.jpg scan_box=880,934,1417,1017 size=700x108
2026-12-02 08:45:25 UTC  CROP  P11 P11_c01.jpg scan_box=469,1035,689,1102 size=700x213
2026-12-02 08:45:25 UTC  CROP  P12 P12_c01.jpg scan_box=477,1094,645,1145 size=700x213
2026-12-02 08:45:25 UTC  CROP  P13 P13_c01.jpg scan_box=1204,1006,1535,1102 size=700x203
2026-12-02 08:45:25 UTC  CROP  P13 P13_c02.jpg scan_box=1206,1091,1613,1160 size=700x119
2026-12-02 08:45:25 UTC  CROP  P14 P14_c01.jpg scan_box=555,1175,904,1259 size=700x168
2026-12-02 08:45:26 UTC  CROP  P14 P14_c02.jpg scan_box=1045,1163,1707,1260 size=700x103
2026-12-02 08:45:26 UTC  CROP  P15 P15_c01.jpg scan_box=1007,1263,1195,1338 size=700x279
2026-12-02 08:45:26 UTC  CROP  P16 P16_c01.jpg scan_box=1490,1262,1643,1339 size=700x352
2026-12-02 08:45:26 UTC  CROP  P17 P17_c01.jpg scan_box=1370,1337,1620,1417 size=700x224
2026-12-02 08:45:26 UTC  CROP  P18 P18_c01.jpg scan_box=576,1438,814,1512 size=700x218
2026-12-02 08:45:26 UTC  CROP  P20 P20_c01.jpg scan_box=340,1547,784,1631 size=700x132
2026-12-02 08:45:27 UTC  CROP  P21 P21_c01.jpg scan_box=851,1514,1285,1614 size=700x161
2026-12-02 08:45:27 UTC  CROP  P22 P22_c01.jpg scan_box=790,1610,1219,1755 size=700x237
2026-12-02 08:45:27 UTC  CROP  P22 P22_c02.jpg scan_box=1324,1648,1584,1732 size=700x226
2026-12-02 08:45:27 UTC  CROP  P23 P23_c01.jpg scan_box=344,1671,768,1815 size=700x238
2026-12-02 08:45:27 UTC  CROP  P24 P24_c01.jpg scan_box=487,1863,876,1961 size=700x176
2026-12-02 08:45:27 UTC  CROP  P26 P26_c01.jpg scan_box=1290,1970,1676,2045 size=700x136
2026-12-02 08:45:28 UTC  CROP  P27 P27_c01.jpg scan_box=670,2061,929,2142 size=700x219
2026-12-02 08:45:28 UTC  CROP  P28 P28_c01.jpg scan_box=1015,2032,1240,2127 size=700x296
2026-12-02 08:45:28 UTC  CROP  P32 P32_c01.jpg scan_box=1310,603,1668,816 size=700x416 on=G01
2026-12-02 08:47:23 UTC  READINGS  places=27 letters=53 seen_sha256=5417918f97761d1c06b86d52ac3356a1754851957c54dcb9e66804b632da4e53
2026-12-02 08:49:53 UTC  CROP  P32 P32_c02.jpg scan_box=358,1654,563,1694 size=700x137 on=G04
2026-12-02 08:49:54 UTC  CROP  P24 P24_c02.jpg scan_box=1166,1853,1324,1947 size=700x416
2026-12-02 08:49:54 UTC  CROP  P16 P16_c02.jpg scan_box=1186,1249,1641,1338 size=700x137
2026-12-02 08:49:54 UTC  CROP  X01 X01_c01.jpg scan_box=1133,785,1513,877 size=700x169 on=G02
2026-12-02 08:53:43 UTC  APPLY  places=27 changed=11 page_sha256=625eda2806d96ec5e43b682c6847f21e239abf4dd5252951e511c4011a386b7f answers_sha256=8ff002678ed7c419fdeab164fcd142e4ed26a9e4a63ed654083472f1a7f45eff unknown_commands=0
2026-12-02 08:53:43 UTC  DONE  all conditions hold
2026-12-02 09:14:12 UTC  DONE  all conditions hold
```
