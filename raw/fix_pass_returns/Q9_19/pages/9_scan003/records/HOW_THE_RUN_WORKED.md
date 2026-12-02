# How the run worked: Q9_19_9_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_19_9_003

Page: cote 9, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 14 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:14:15 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=27
2026-12-02 12:15:57 UTC  CROP  P01 P01_c01.jpg scan_box=260,256,349,323 size=700x527
2026-12-02 12:15:57 UTC  CROP  P04 P04_c01.jpg scan_box=988,144,1069,225 size=700x700
2026-12-02 12:15:57 UTC  CROP  P05 P05_c01.jpg scan_box=1183,171,1465,242 size=700x176
2026-12-02 12:15:57 UTC  CROP  P06 P06_c01.jpg scan_box=1003,227,1161,304 size=700x341
2026-12-02 12:15:58 UTC  CROP  P07 P07_c01.jpg scan_box=465,549,755,657 size=700x261
2026-12-02 12:15:58 UTC  CROP  P07 P07_c02.jpg scan_box=225,438,376,573 size=700x626
2026-12-02 12:15:58 UTC  CROP  P08 P08_c01.jpg scan_box=1086,554,1453,680 size=700x240
2026-12-02 12:15:59 UTC  CROP  P08 P08_c02.jpg scan_box=1211,391,1362,549 size=669x700
2026-12-02 12:15:59 UTC  CROP  P09 P09_c01.jpg scan_box=641,831,811,949 size=700x486
2026-12-02 12:15:59 UTC  CROP  P10 P10_c01.jpg scan_box=268,995,504,1061 size=700x196
2026-12-02 12:15:59 UTC  CROP  P13 P13_c01.jpg scan_box=1288,918,1437,1000 size=700x385
2026-12-02 12:16:00 UTC  CROP  P14 P14_c01.jpg scan_box=1284,929,1468,1027 size=700x373
2026-12-02 12:16:00 UTC  CROP  P15 P15_c01.jpg scan_box=1421,922,1588,1024 size=700x428
2026-12-02 12:16:00 UTC  CROP  P18 P18_c01.jpg scan_box=297,1213,494,1294 size=700x288
2026-12-02 12:16:00 UTC  CROP  P19 P19_c01.jpg scan_box=1032,1151,1192,1216 size=700x284
2026-12-02 12:16:01 UTC  CROP  P20 P20_c01.jpg scan_box=1025,1167,1391,1288 size=700x231
2026-12-02 12:16:01 UTC  CROP  P20 P20_c02.jpg scan_box=1332,1224,1800,1324 size=700x150
2026-12-02 12:16:01 UTC  CROP  P22 P22_c01.jpg scan_box=330,1384,421,1477 size=685x700
2026-12-02 12:16:01 UTC  CROP  P23 P23_c01.jpg scan_box=483,1361,574,1459 size=650x700
2026-12-02 12:16:02 UTC  CROP  P24 P24_c01.jpg scan_box=607,1355,780,1445 size=700x364
2026-12-02 12:16:02 UTC  CROP  P25 P25_c01.jpg scan_box=588,1457,896,1544 size=700x198
2026-12-02 12:16:02 UTC  CROP  P26 P26_c01.jpg scan_box=645,1494,841,1594 size=700x357
2026-12-02 12:16:02 UTC  CROP  P27 P27_c01.jpg scan_box=329,1574,807,1659 size=700x124
2026-12-02 12:16:03 UTC  CROP  P28 P28_c01.jpg scan_box=559,1620,940,1807 size=700x344
2026-12-02 12:16:03 UTC  CROP  P28 P28_c02.jpg scan_box=1222,1503,1798,1672 size=700x205
2026-12-02 12:16:03 UTC  CROP  P30 P30_c01.jpg scan_box=57,1463,181,1563 size=700x565
2026-12-02 12:16:03 UTC  CROP  P31 P31_c01.jpg scan_box=1392,1439,1801,1553 size=700x195 on=G04
2026-12-02 12:17:20 UTC  READINGS  places=24 letters=47 seen_sha256=d1a58825a409eae73839e754cff235949edc767b3a6624110d14c283aa4bda3e
2026-12-02 12:18:17 UTC  CROP  P30 P30_c02.jpg scan_box=1124,1430,1801,1564 size=700x139 on=G04
2026-12-02 12:18:17 UTC  CROP  P31 P31_c02.jpg scan_box=868,356,950,420 size=700x546 on=G03
2026-12-02 12:18:17 UTC  CROP  P26 P26_c02.jpg scan_box=821,1497,1079,1576 size=700x214
2026-12-02 12:18:17 UTC  CROP  P20 P20_c03.jpg scan_box=993,1267,1349,1358 size=700x179
2026-12-02 12:18:18 UTC  CROP  P10 P10_c02.jpg scan_box=496,1195,784,1260 size=700x158 on=G04
2026-12-02 12:21:54 UTC  APPLY  places=24 changed=9 page_sha256=8616dbb65932a885c08d2828e0d9cd75e8c507021ac6926f653bb1730b2cbded answers_sha256=fe97cc27cdf2df9b6b558d2368353b9acd03ce6b46f802cfa865f7154e6db7cf unknown_commands=0
2026-12-02 12:21:54 UTC  DONE  all conditions hold
2026-12-02 12:59:09 UTC  DONE  all conditions hold
```
