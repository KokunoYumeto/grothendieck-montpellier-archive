# How the run worked: FIXA118_69_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_035

Page: cote 69, scan 35. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 26 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 20 |

| confidence | places |
|---|---|
| high | 22 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:05:22 UTC  PLACES  places=31 pictures=9 his=0 placed_by_map=0
2026-12-01 11:05:57 UTC  CROP  P01 P01_c01.jpg scan_box=155,61,238,121 size=700x506
2026-12-01 11:05:57 UTC  CROP  P05 P05_c01.jpg scan_box=545,243,595,299 size=625x700
2026-12-01 11:05:57 UTC  CROP  P06 P06_c01.jpg scan_box=1315,428,1436,515 size=700x503
2026-12-01 11:05:57 UTC  CROP  P07 P07_c01.jpg scan_box=229,671,289,737 size=636x700 on=G03
2026-12-01 11:05:57 UTC  CROP  P08 P08_c01.jpg scan_box=414,664,485,736 size=690x700 on=G03
2026-12-01 11:05:57 UTC  CROP  P09 P09_c01.jpg scan_box=349,595,416,647 size=700x543 on=G03
2026-12-01 11:06:07 UTC  CROP  P06 P06_c02.jpg scan_box=1047,558,1134,609 size=700x410 on=G03
2026-12-01 11:06:07 UTC  CROP  P10 P10_c01.jpg scan_box=1270,575,1399,633 size=700x315 on=G03
2026-12-01 11:06:07 UTC  CROP  P12 P12_c01.jpg scan_box=1141,757,1504,844 size=700x168 on=G04
2026-12-01 11:06:07 UTC  CROP  P14 P14_c01.jpg scan_box=255,904,315,945 size=700x478 on=G05
2026-12-01 11:06:08 UTC  CROP  P15 P15_c01.jpg scan_box=441,925,506,973 size=700x517 on=G05
2026-12-01 11:06:08 UTC  CROP  P16 P16_c01.jpg scan_box=347,873,416,913 size=700x406 on=G05
2026-12-01 11:06:21 UTC  CROP  P10 P10_c02.jpg scan_box=1045,542,1305,639 size=700x261 on=page.jpg
2026-12-01 11:06:21 UTC  CROP  P17 P17_c01.jpg scan_box=195,856,266,931 size=663x700 on=page.jpg
2026-12-01 11:06:21 UTC  CROP  P18 P18_c01.jpg scan_box=450,867,524,909 size=700x397 on=G05
2026-12-01 11:06:21 UTC  CROP  P19 P19_c01.jpg scan_box=362,768,451,857 size=700x700 on=page.jpg
2026-12-01 11:06:21 UTC  CROP  P20 P20_c01.jpg scan_box=938,1116,1244,1211 size=700x217 on=G06
2026-12-01 11:06:21 UTC  CROP  P21 P21_c01.jpg scan_box=1402,1188,1494,1250 size=700x472 on=G06
2026-12-01 11:06:38 UTC  CROP  P10 P10_c03.jpg scan_box=1212,550,1397,628 size=700x295 on=page.jpg
2026-12-01 11:06:38 UTC  CROP  P22 P22_c01.jpg scan_box=531,1318,582,1373 size=649x700 on=G07
2026-12-01 11:06:38 UTC  CROP  P23 P23_c01.jpg scan_box=1116,1263,1211,1318 size=700x405 on=G07
2026-12-01 11:06:38 UTC  CROP  P24 P24_c01.jpg scan_box=749,1335,971,1401 size=700x208 on=G07
2026-12-01 11:06:38 UTC  CROP  P25 P25_c01.jpg scan_box=1137,1457,1325,1537 size=700x298 on=G07
2026-12-01 11:06:38 UTC  CROP  P26 P26_c01.jpg scan_box=310,1602,449,1688 size=700x433 on=G07
2026-12-01 11:06:38 UTC  CROP  P26 P26_c02.jpg scan_box=451,1599,741,1668 size=700x167 on=G07
2026-12-01 11:06:53 UTC  CROP  P29 P29_c01.jpg scan_box=317,2061,504,2139 size=700x292 on=G09
2026-12-01 11:06:53 UTC  CROP  P30 P30_c01.jpg scan_box=897,2038,1019,2102 size=700x367 on=G09
2026-12-01 11:06:53 UTC  CROP  P31 P31_c01.jpg scan_box=310,2125,642,2204 size=700x167 on=G09
2026-12-01 11:07:27 UTC  READINGS  places=31 letters=57 seen_sha256=462c78d81c50737e28d7dbc4b84c492e2e84a68a8cf334af0fc41d48a3989e25
2026-12-01 11:07:54 UTC  CROP  P06 P06_c03.jpg scan_box=178,515,254,589 size=700x682 on=G03
2026-12-01 11:07:54 UTC  CROP  P20 P20_c02.jpg scan_box=258,1243,371,1322 size=700x489 on=G06
2026-12-01 11:07:54 UTC  CROP  P24 P24_c02.jpg scan_box=805,1350,918,1394 size=700x273 on=G07
2026-12-01 11:07:55 UTC  CROP  P25 P25_c02.jpg scan_box=1143,1450,1438,1529 size=700x187 on=G07
2026-12-01 11:08:44 UTC  APPLY  places=31 changed=7 page_sha256=b8a657f9d3d3c3f4876707a2a470e5f7ce2b9ef506b618083655cb7c091fcb65 answers_sha256=153399e099c4f10dd935139bbf3251fedc846f1c65ffa978024db17356d6ea90 unknown_commands=0
2026-12-01 11:08:56 UTC  DONE  all conditions hold
2026-12-01 11:50:16 UTC  APPLY  places=31 changed=7 page_sha256=b8a657f9d3d3c3f4876707a2a470e5f7ce2b9ef506b618083655cb7c091fcb65 answers_sha256=218933c3c865326d4d53b24b5a411d9682b40e78c3da31f27089d2f57e4ed1c2 unknown_commands=0
2026-12-01 11:50:16 UTC  DONE  all conditions hold
2026-12-01 11:50:22 UTC  DONE  all conditions hold
```
