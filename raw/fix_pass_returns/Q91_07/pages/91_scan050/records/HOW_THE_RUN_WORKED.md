# How the run worked: Q91_07_91_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_07_91_050

Page: cote 91, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 09:58:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:34:55 UTC  PLACES  places=28 pictures=6 his=0 placed_by_map=39
2026-12-02 09:36:22 UTC  CROP  P04 P04_c01.jpg scan_box=875,406,1018,519 size=700x553 on=G01
2026-12-02 09:36:22 UTC  CROP  P04 P04_c02.jpg scan_box=1016,464,1360,691 size=700x462
2026-12-02 09:36:23 UTC  CROP  P05 P05_c01.jpg scan_box=366,592,684,688 size=700x211
2026-12-02 09:36:23 UTC  CROP  P07 P07_c01.jpg scan_box=574,736,843,837 size=700x263 on=G03
2026-12-02 09:36:23 UTC  CROP  P08 P08_c01.jpg scan_box=1033,731,1332,834 size=700x241
2026-12-02 09:36:23 UTC  CROP  P09 P09_c01.jpg scan_box=786,822,1073,922 size=700x244
2026-12-02 09:36:23 UTC  CROP  P12 P12_c01.jpg scan_box=426,1020,987,1125 size=700x131
2026-12-02 09:36:23 UTC  CROP  P13 P13_c01.jpg scan_box=980,1024,1589,1145 size=700x139
2026-12-02 09:36:24 UTC  CROP  P14 P14_c01.jpg scan_box=978,1018,1135,1075 size=700x254
2026-12-02 09:36:24 UTC  CROP  P15 P15_c01.jpg scan_box=901,1123,1025,1208 size=700x480
2026-12-02 09:36:24 UTC  CROP  P16 P16_c01.jpg scan_box=329,1161,750,1300 size=700x231
2026-12-02 09:36:24 UTC  CROP  P17 P17_c01.jpg scan_box=1035,1188,1237,1268 size=700x277
2026-12-02 09:36:24 UTC  CROP  P18 P18_c01.jpg scan_box=1495,1204,1570,1268 size=700x597
2026-12-02 09:36:25 UTC  CROP  P19 P19_c01.jpg scan_box=1586,1197,1667,1282 size=667x700
2026-12-02 09:36:25 UTC  CROP  P20 P20_c01.jpg scan_box=664,1247,839,1338 size=700x364
2026-12-02 09:36:25 UTC  CROP  P23 P23_c01.jpg scan_box=783,1422,906,1488 size=700x376
2026-12-02 09:36:25 UTC  CROP  P24 P24_c01.jpg scan_box=1320,1409,1506,1506 size=700x365
2026-12-02 09:36:25 UTC  CROP  P25 P25_c01.jpg scan_box=352,1523,592,1589 size=700x192
2026-12-02 09:36:26 UTC  CROP  P26 P26_c01.jpg scan_box=881,1513,959,1591 size=700x700
2026-12-02 09:36:26 UTC  CROP  P29 P29_c01.jpg scan_box=490,1866,597,1936 size=700x458
2026-12-02 09:36:26 UTC  CROP  P31 P31_c01.jpg scan_box=1031,1876,1266,1936 size=700x179
2026-12-02 09:36:26 UTC  CROP  P33 P33_c01.jpg scan_box=615,1958,772,2015 size=700x254
2026-12-02 09:36:26 UTC  CROP  P34 P34_c01.jpg scan_box=398,2012,645,2078 size=700x187
2026-12-02 09:36:27 UTC  CROP  P35 P35_c01.jpg scan_box=813,2018,975,2080 size=700x268
2026-12-02 09:36:27 UTC  CROP  P36 P36_c01.jpg scan_box=1029,2017,1115,2072 size=700x448
2026-12-02 09:36:27 UTC  CROP  P38 P38_c01.jpg scan_box=1285,2018,1397,2082 size=700x400
2026-12-02 09:36:27 UTC  CROP  P40 P40_c01.jpg scan_box=759,2071,1261,2153 size=700x114
2026-12-02 09:38:21 UTC  CROP  P40 P40_c02.jpg scan_box=406,2106,989,2155 size=700x59
2026-12-02 09:38:21 UTC  CROP  P33 P33_c02.jpg scan_box=758,1956,845,2017 size=700x491
2026-12-02 09:38:21 UTC  CROP  P08 P08_c02.jpg scan_box=1293,723,1519,803 size=700x248
2026-12-02 09:39:16 UTC  READINGS  places=28 letters=56 seen_sha256=f6de5a52e4e82c9cdd25924576fe2aa53e91e8c10e47e2364ff3a087b59e8b4a
2026-12-02 09:41:26 UTC  CROP  X01 X01_c01.jpg scan_box=1092,1599,1190,1667 size=700x486 on=G05
2026-12-02 09:41:26 UTC  CROP  X02 X02_c01.jpg scan_box=1188,2072,1270,2127 size=700x470 on=G06
2026-12-02 09:43:50 UTC  APPLY  places=28 changed=13 page_sha256=d0d711a72782e8818fd6bd440c8f625c8b6b91e358417e1c9890ce8c11266b6f answers_sha256=52d1bfd8cfa8ba6898d2d62afff5633c401335c1236ab8fab7bf676a17a30e7d unknown_commands=0
2026-12-02 09:43:50 UTC  DONE  all conditions hold
2026-12-02 09:56:38 UTC  DONE  all conditions hold
2026-12-02 09:58:02 UTC  DONE  all conditions hold
```
