# How the run worked: Q158_12_158_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_12_158_073

Page: cote 158, scan 73. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 4 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 16 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:59 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=17
2026-12-02 09:26:37 UTC  CROP  P01 P01_c01.jpg scan_box=1160,134,1322,205 size=700x307
2026-12-02 09:26:37 UTC  CROP  P03 P03_c01.jpg scan_box=482,287,754,390 size=700x265
2026-12-02 09:26:37 UTC  CROP  P06 P06_c01.jpg scan_box=193,379,560,518 size=700x265
2026-12-02 09:26:37 UTC  CROP  P09 P09_c01.jpg scan_box=715,394,923,479 size=700x286
2026-12-02 09:26:38 UTC  CROP  P10 P10_c01.jpg scan_box=749,430,926,575 size=700x573
2026-12-02 09:26:38 UTC  CROP  P11 P11_c01.jpg scan_box=1054,413,1203,482 size=700x324
2026-12-02 09:26:38 UTC  CROP  P13 P13_c01.jpg scan_box=1086,569,1254,654 size=700x354
2026-12-02 09:26:38 UTC  CROP  P16 P16_c01.jpg scan_box=824,726,1065,849 size=700x357
2026-12-02 09:26:38 UTC  CROP  P17 P17_c01.jpg scan_box=679,722,887,834 size=700x377
2026-12-02 09:26:38 UTC  CROP  P18 P18_c01.jpg scan_box=694,791,890,932 size=700x504
2026-12-02 09:26:39 UTC  CROP  P19 P19_c01.jpg scan_box=830,794,1073,923 size=700x372
2026-12-02 09:26:39 UTC  CROP  P20 P20_c01.jpg scan_box=213,1019,357,1084 size=700x316
2026-12-02 09:26:39 UTC  CROP  P22 P22_c01.jpg scan_box=1210,1046,1617,1209 size=700x280
2026-12-02 09:26:39 UTC  CROP  P23 P23_c01.jpg scan_box=176,1175,829,1337 size=700x174
2026-12-02 09:26:39 UTC  CROP  P24 P24_c01.jpg scan_box=818,1170,1449,1282 size=700x124
2026-12-02 09:26:39 UTC  CROP  P25 P25_c01.jpg scan_box=1150,1240,1455,1319 size=700x181
2026-12-02 09:26:39 UTC  CROP  P26 P26_c01.jpg scan_box=667,1388,1152,1673 size=700x411
2026-12-02 09:26:40 UTC  CROP  P26 P26_c02.jpg scan_box=701,1670,1136,1932 size=700x422
2026-12-02 09:26:40 UTC  CROP  P27 P27_c01.jpg scan_box=793,2095,1238,2233 size=700x217
2026-12-02 09:26:40 UTC  CROP  P27 P27_c02.jpg scan_box=791,2228,1231,2337 size=700x173
2026-12-02 09:26:40 UTC  CROP  P28 P28_c01.jpg scan_box=30,1360,555,1883 size=700x697 on=G03
2026-12-02 09:28:33 UTC  READINGS  places=23 letters=45 seen_sha256=404557a52d4c444dd2c7037fd678878a2627c85e7df29ecdc9d34677ee1e4c6c
2026-12-02 09:30:34 UTC  CROP  P06 P06_c02.jpg scan_box=236,443,337,506 size=700x437
2026-12-02 09:30:34 UTC  CROP  P06 P06_c03.jpg scan_box=452,376,549,490 size=596x700
2026-12-02 09:30:34 UTC  CROP  P26 P26_c03.jpg scan_box=759,1419,845,1499 size=700x651
2026-12-02 09:30:34 UTC  CROP  P26 P26_c04.jpg scan_box=843,1394,943,1657 size=266x700
2026-12-02 09:34:38 UTC  APPLY  places=23 changed=3 page_sha256=380f296937c3863a94505d4a5d813f2b1b6c96fb5245b1ae55aebe1ff72fa2c5 answers_sha256=b2ebeea8ea751afd0a76c5be053f48f1c9563e3c56fe9417878f43287d6d98de unknown_commands=0
2026-12-02 09:34:38 UTC  DONE  all conditions hold
2026-12-02 09:35:46 UTC  DONE  all conditions hold
```
