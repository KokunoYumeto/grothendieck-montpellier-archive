# How the run worked: Q161x2_03_161-2_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_03_161-2_066

Page: cote 161-2, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 08:50:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| SKELETON | 7 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 20 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 21 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:27:04 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=47
2026-12-02 08:28:22 UTC  CROP  P01 P01_c01.jpg scan_box=435,178,535,250 size=700x504
2026-12-02 08:28:22 UTC  CROP  P02 P02_c01.jpg scan_box=537,190,600,239 size=700x544
2026-12-02 08:28:23 UTC  CROP  P03 P03_c01.jpg scan_box=859,115,1232,237 size=700x229
2026-12-02 08:28:23 UTC  CROP  P04 P04_c01.jpg scan_box=1219,167,1519,241 size=700x173
2026-12-02 08:28:23 UTC  CROP  P05 P05_c01.jpg scan_box=616,246,831,310 size=700x208
2026-12-02 08:28:23 UTC  CROP  P06 P06_c01.jpg scan_box=498,319,659,381 size=700x270
2026-12-02 08:28:23 UTC  CROP  P07 P07_c01.jpg scan_box=1111,314,1273,371 size=700x246
2026-12-02 08:28:23 UTC  CROP  P09 P09_c01.jpg scan_box=1492,380,1684,445 size=700x237
2026-12-02 08:28:23 UTC  CROP  P14 P14_c01.jpg scan_box=220,656,503,737 size=700x200
2026-12-02 08:28:24 UTC  CROP  P15 P15_c01.jpg scan_box=761,633,1021,712 size=700x213
2026-12-02 08:28:24 UTC  CROP  P16 P16_c01.jpg scan_box=1450,658,1545,728 size=700x516
2026-12-02 08:28:24 UTC  CROP  P17 P17_c01.jpg scan_box=1087,788,1178,849 size=700x469
2026-12-02 08:28:24 UTC  CROP  P20 P20_c01.jpg scan_box=883,869,948,920 size=700x549
2026-12-02 08:28:24 UTC  CROP  P23 P23_c01.jpg scan_box=327,937,433,997 size=700x396
2026-12-02 08:28:24 UTC  CROP  P25 P25_c01.jpg scan_box=357,1004,426,1056 size=700x528
2026-12-02 08:28:25 UTC  CROP  P26 P26_c01.jpg scan_box=337,1131,495,1196 size=700x288
2026-12-02 08:28:25 UTC  CROP  P27 P27_c01.jpg scan_box=667,1128,861,1205 size=700x278
2026-12-02 08:28:25 UTC  CROP  P28 P28_c01.jpg scan_box=866,1124,971,1187 size=700x420
2026-12-02 08:28:25 UTC  CROP  P29 P29_c01.jpg scan_box=1049,1123,1128,1195 size=700x638
2026-12-02 08:28:25 UTC  CROP  P30 P30_c01.jpg scan_box=338,1201,728,1275 size=700x133
2026-12-02 08:28:25 UTC  CROP  P30 P30_c02.jpg scan_box=1052,1192,1164,1267 size=700x469
2026-12-02 08:28:25 UTC  CROP  P33 P33_c01.jpg scan_box=632,1533,726,1599 size=700x491
2026-12-02 08:28:26 UTC  CROP  P34 P34_c01.jpg scan_box=1466,1529,1568,1597 size=700x467
2026-12-02 08:28:26 UTC  CROP  P36 P36_c01.jpg scan_box=522,1622,798,1710 size=700x223
2026-12-02 08:28:26 UTC  CROP  P36 P36_c02.jpg scan_box=901,1627,1169,1703 size=700x199
2026-12-02 08:28:26 UTC  CROP  P41 P41_c01.jpg scan_box=280,1884,434,1945 size=700x277
2026-12-02 08:28:26 UTC  CROP  P43 P43_c01.jpg scan_box=1023,1885,1117,1947 size=700x462
2026-12-02 08:28:26 UTC  CROP  P45 P45_c01.jpg scan_box=364,1971,570,2034 size=700x214
2026-12-02 08:28:26 UTC  CROP  P46 P46_c01.jpg scan_box=1099,1961,1245,2017 size=700x268
2026-12-02 08:28:27 UTC  CROP  P47 P47_c01.jpg scan_box=585,2026,1069,2223 size=700x285 on=page.jpg
2026-12-02 08:29:48 UTC  CROP  X01 X01_c01.jpg scan_box=211,589,414,663 size=700x255 on=G02
2026-12-02 08:29:49 UTC  CROP  X02 X02_c01.jpg scan_box=494,595,706,665 size=700x231 on=G02
2026-12-02 08:29:49 UTC  CROP  P01 P01_c02.jpg scan_box=45,42,360,238 size=700x436
2026-12-02 08:29:49 UTC  CROP  P09 P09_c02.jpg scan_box=597,450,905,519 size=700x157
2026-12-02 08:30:19 UTC  READINGS  places=28 letters=53 seen_sha256=8b8c9f7cf7657302f95e389128342858f9887705d6a4d690035464f55e597727
2026-12-02 08:32:28 UTC  APPLY  places=28 changed=9 page_sha256=ce6ec9421123656eeeb7783822e3ed92a1df9f790a01dec3064d43797dca0723 answers_sha256=c1575c311a78ec4761e8c939f1f186d47bc1a97595792762f65e608582e0decc unknown_commands=0
2026-12-02 08:32:28 UTC  DONE  all conditions hold
2026-12-02 08:50:15 UTC  DONE  all conditions hold
```
