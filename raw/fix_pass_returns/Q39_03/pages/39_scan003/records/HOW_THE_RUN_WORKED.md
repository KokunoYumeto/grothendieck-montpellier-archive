# How the run worked: Q39_03_39_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_03_39_003

Page: cote 39, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 10 |
| PLAIN | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 22 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 15 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:44 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=49
2026-12-02 09:05:11 UTC  CROP  P01 P01_c01.jpg scan_box=242,26,789,101 size=700x96
2026-12-02 09:05:11 UTC  CROP  P03 P03_c01.jpg scan_box=110,175,337,247 size=700x222
2026-12-02 09:05:11 UTC  CROP  P04 P04_c01.jpg scan_box=733,192,1072,254 size=700x128
2026-12-02 09:05:11 UTC  CROP  P06 P06_c01.jpg scan_box=1000,266,1190,326 size=700x221
2026-12-02 09:05:12 UTC  CROP  P08 P08_c01.jpg scan_box=416,316,491,379 size=700x588
2026-12-02 09:05:12 UTC  CROP  P10 P10_c01.jpg scan_box=898,323,1008,389 size=700x420
2026-12-02 09:05:12 UTC  CROP  P14 P14_c01.jpg scan_box=1069,380,1444,473 size=700x174
2026-12-02 09:05:12 UTC  CROP  P15 P15_c01.jpg scan_box=1068,467,1600,536 size=700x91
2026-12-02 09:05:12 UTC  CROP  P20 P20_c01.jpg scan_box=798,553,1073,644 size=700x232
2026-12-02 09:05:12 UTC  CROP  P21 P21_c01.jpg scan_box=1408,568,1594,663 size=700x358
2026-12-02 09:05:13 UTC  CROP  P22 P22_c01.jpg scan_box=134,727,290,784 size=700x256
2026-12-02 09:05:13 UTC  CROP  P24 P24_c01.jpg scan_box=947,767,1215,868 size=700x264
2026-12-02 09:05:13 UTC  CROP  P25 P25_c01.jpg scan_box=483,930,727,1032 size=700x293
2026-12-02 09:05:13 UTC  CROP  P28 P28_c01.jpg scan_box=1503,913,1640,1033 size=700x613
2026-12-02 09:05:13 UTC  CROP  P29 P29_c01.jpg scan_box=350,1040,464,1114 size=700x454
2026-12-02 09:05:14 UTC  CROP  P31 P31_c01.jpg scan_box=531,1142,665,1226 size=700x439
2026-12-02 09:05:14 UTC  CROP  P34 P34_c01.jpg scan_box=427,1490,799,1580 size=700x169
2026-12-02 09:05:14 UTC  CROP  P35 P35_c01.jpg scan_box=637,1577,739,1654 size=700x528
2026-12-02 09:05:14 UTC  CROP  P36 P36_c01.jpg scan_box=1020,1569,1087,1636 size=700x700
2026-12-02 09:05:14 UTC  CROP  P37 P37_c01.jpg scan_box=1288,1559,1362,1630 size=700x672
2026-12-02 09:05:14 UTC  CROP  P38 P38_c01.jpg scan_box=947,1726,1395,1819 size=700x145
2026-12-02 09:05:15 UTC  CROP  P40 P40_c01.jpg scan_box=354,2012,529,2094 size=700x328
2026-12-02 09:05:15 UTC  CROP  P41 P41_c01.jpg scan_box=798,1971,1453,2080 size=700x116
2026-12-02 09:05:16 UTC  CROP  P43 P43_c01.jpg scan_box=581,2144,691,2217 size=700x465
2026-12-02 09:05:17 UTC  CROP  P45 P45_c01.jpg scan_box=1001,2213,1275,2298 size=700x217
2026-12-02 09:05:18 UTC  CROP  P46 P46_c01.jpg scan_box=1259,2177,1667,2288 size=700x190
2026-12-02 09:05:18 UTC  CROP  P47 P47_c01.jpg scan_box=222,2267,498,2344 size=700x195
2026-12-02 09:05:18 UTC  CROP  P48 P48_c01.jpg scan_box=567,2306,654,2351 size=700x362
2026-12-02 09:05:18 UTC  CROP  P50 P50_c01.jpg scan_box=951,106,1574,213 size=700x120 on=G01
2026-12-02 09:06:29 UTC  CROP  X01 X01_c01.jpg scan_box=680,941,904,1017 size=700x238 on=G04
2026-12-02 09:06:29 UTC  CROP  X02 X02_c01.jpg scan_box=1351,1881,1477,1967 size=700x478 on=G06
2026-12-02 09:06:29 UTC  CROP  P41 P41_c02.jpg scan_box=922,2012,1030,2078 size=700x428
2026-12-02 09:06:30 UTC  CROP  P41 P41_c03.jpg scan_box=1220,2009,1381,2092 size=700x361
2026-12-02 09:06:30 UTC  CROP  P48 P48_c02.jpg scan_box=652,2296,913,2355 size=700x158
2026-12-02 09:07:55 UTC  READINGS  places=33 letters=63 seen_sha256=73c7cd27289e5b2b9befdb7a28f571ca7f5117e3bb320344a3ac009755750902
2026-12-02 09:10:21 UTC  CROP  P38 P38_c02.jpg scan_box=737,1714,839,1800 size=700x590
2026-12-02 09:12:37 UTC  APPLY  places=33 changed=15 page_sha256=158cee512d67a54c9596ea9cae9353ecdc23013dfba48a6c08fc26455b1d70fa answers_sha256=75765dd1ea20cb003ad061068ffd1a4eda5e197fc0d15899e049541af656cf46 unknown_commands=0
2026-12-02 09:12:37 UTC  DONE  all conditions hold
2026-12-02 09:44:37 UTC  APPLY  places=33 changed=15 page_sha256=158cee512d67a54c9596ea9cae9353ecdc23013dfba48a6c08fc26455b1d70fa answers_sha256=365f6159ad0cfb97f1afeac881105ebe8c03363261325fca4238f5a08c4d6c21 unknown_commands=0
2026-12-02 09:44:37 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
