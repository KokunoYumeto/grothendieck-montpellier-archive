# How the run worked: FIXA87_77_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_134

Page: cote 77, scan 134. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 20 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 10:39:51 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=0
2026-12-01 10:40:35 UTC  CROP  P01 P01_c01.jpg scan_box=978,72,1130,159 size=700x401
2026-12-01 10:40:35 UTC  CROP  P02 P02_c01.jpg scan_box=162,279,448,418 size=700x340
2026-12-01 10:40:35 UTC  CROP  P03 P03_c01.jpg scan_box=791,319,1203,420 size=700x172
2026-12-01 10:40:35 UTC  CROP  P03 P03_c02.jpg scan_box=1346,340,1631,406 size=700x162
2026-12-01 10:40:35 UTC  CROP  P04 P04_c01.jpg scan_box=294,467,429,547 size=700x415
2026-12-01 10:40:36 UTC  CROP  P04 P04_c02.jpg scan_box=610,536,960,608 size=700x144
2026-12-01 10:40:36 UTC  CROP  P04 P04_c03.jpg scan_box=1233,538,1620,632 size=700x170
2026-12-01 10:40:36 UTC  CROP  P05 P05_c01.jpg scan_box=277,732,403,817 size=700x472
2026-12-01 10:40:36 UTC  CROP  P05 P05_c02.jpg scan_box=1089,719,1522,811 size=700x149
2026-12-01 10:40:36 UTC  CROP  P07 P07_c01.jpg scan_box=646,892,746,969 size=700x539
2026-12-01 10:40:36 UTC  CROP  P07 P07_c02.jpg scan_box=966,882,1128,986 size=700x449
2026-12-01 10:40:36 UTC  CROP  P09 P09_c01.jpg scan_box=309,1097,443,1169 size=700x376
2026-12-01 10:40:36 UTC  CROP  P10 P10_c01.jpg scan_box=414,1225,538,1305 size=700x452
2026-12-01 10:40:36 UTC  CROP  P12 P12_c01.jpg scan_box=314,1443,490,1513 size=700x278
2026-12-01 10:40:36 UTC  CROP  P13 P13_c01.jpg scan_box=869,1443,1004,1507 size=700x332
2026-12-01 10:40:36 UTC  CROP  P14 P14_c01.jpg scan_box=1355,1432,1459,1513 size=700x545
2026-12-01 10:40:37 UTC  CROP  P16 P16_c01.jpg scan_box=988,1768,1108,1863 size=700x554
2026-12-01 10:40:37 UTC  CROP  P16 P16_c02.jpg scan_box=1224,1780,1467,1873 size=700x268
2026-12-01 10:40:37 UTC  CROP  P18 P18_c01.jpg scan_box=1427,1904,1599,1975 size=700x289
2026-12-01 10:40:37 UTC  CROP  P22 P22_c01.jpg scan_box=1327,2172,1481,2285 size=700x514
2026-12-01 10:40:37 UTC  CROP  P23 P23_c01.jpg scan_box=697,2258,834,2333 size=700x383
2026-12-01 10:43:26 UTC  CROP  P20 P20_c01.jpg scan_box=948,1947,1111,2020 size=700x313
2026-12-01 10:43:26 UTC  CROP  P24 P24_c01.jpg scan_box=822,2266,1238,2333 size=700x113
2026-12-01 10:43:44 UTC  CROP  P25 P25_c01.jpg scan_box=113,2061,248,2148 size=700x451
2026-12-01 10:43:44 UTC  CROP  P25 P25_c02.jpg scan_box=238,1936,336,2008 size=700x514
2026-12-01 10:43:44 UTC  CROP  P25 P25_c03.jpg scan_box=153,1377,260,1452 size=700x491
2026-12-01 10:44:13 UTC  READINGS  places=25 letters=42 seen_sha256=8ce8b3ecbc30840ae2163cee5da2e48e70ae3d2bec775f4d1af7f21b3033e549
2026-12-01 10:44:25 UTC  CROP  P19 P19_c01.jpg scan_box=347,1997,1033,2063 size=700x67
2026-12-01 10:44:25 UTC  CROP  P17 P17_c01.jpg scan_box=331,1876,565,1942 size=700x197
2026-12-01 10:44:25 UTC  CROP  P25 P25_c04.jpg scan_box=308,1839,427,1976 size=608x700
2026-12-01 10:44:25 UTC  CROP  P04 P04_c04.jpg scan_box=809,632,1314,685 size=700x73 on=G03
2026-12-01 10:44:25 UTC  CROP  P03 P03_c03.jpg scan_box=1345,344,1433,407 size=700x501
2026-12-01 10:45:05 UTC  APPLY  places=25 changed=7 page_sha256=3a5dcca2d69a8e93d9999442f8f7fbc835672a39af9c36f02358f14b88fbd137 answers_sha256=691cbff1aeaa1aff70c1c792a7e6652b661950bb53ad96b0eaad6009fc7f705a unknown_commands=0
2026-12-01 10:45:19 UTC  DONE  all conditions hold
2026-12-01 11:19:24 UTC  DONE  all conditions hold
```
