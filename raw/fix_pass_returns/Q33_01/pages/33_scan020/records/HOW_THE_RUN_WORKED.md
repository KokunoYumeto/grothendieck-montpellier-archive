# How the run worked: Q33_01_33_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_01_33_020

Page: cote 33, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: P11 (none (G01 x0.90)).

## The log

```
2026-12-02 11:34:37 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=26
2026-12-02 11:36:10 UTC  CROP  P01 P01_c01.jpg scan_box=364,99,521,168 size=700x308
2026-12-02 11:36:11 UTC  CROP  P02 P02_c01.jpg scan_box=712,83,1220,155 size=700x99
2026-12-02 11:36:11 UTC  CROP  P03 P03_c01.jpg scan_box=586,170,752,266 size=700x405
2026-12-02 11:36:11 UTC  CROP  P06 P06_c01.jpg scan_box=270,234,590,317 size=700x182
2026-12-02 11:36:11 UTC  CROP  P06 P06_c02.jpg scan_box=261,306,465,381 size=700x257
2026-12-02 11:36:11 UTC  CROP  P07 P07_c01.jpg scan_box=275,396,462,508 size=700x419
2026-12-02 11:36:12 UTC  CROP  P09 P09_c01.jpg scan_box=905,364,1628,468 size=700x101
2026-12-02 11:36:12 UTC  CROP  P10 P10_c01.jpg scan_box=781,471,971,548 size=700x284
2026-12-02 11:36:12 UTC  CROP  P12 P12_c01.jpg scan_box=1335,441,1532,522 size=700x288
2026-12-02 11:36:12 UTC  CROP  P13 P13_c01.jpg scan_box=1284,515,1377,616 size=645x700
2026-12-02 11:36:13 UTC  CROP  P15 P15_c01.jpg scan_box=479,609,930,736 size=700x197
2026-12-02 11:36:13 UTC  CROP  P17 P17_c01.jpg scan_box=894,776,1067,903 size=700x514
2026-12-02 11:36:13 UTC  CROP  P18 P18_c01.jpg scan_box=1309,790,1609,898 size=700x252
2026-12-02 11:36:13 UTC  CROP  P19 P19_c01.jpg scan_box=242,947,666,1017 size=700x116
2026-12-02 11:36:13 UTC  CROP  P20 P20_c01.jpg scan_box=422,1097,765,1210 size=700x231
2026-12-02 11:36:14 UTC  CROP  P23 P23_c01.jpg scan_box=1095,1180,1283,1280 size=700x372
2026-12-02 11:36:14 UTC  CROP  P24 P24_c01.jpg scan_box=593,1506,855,1631 size=700x334
2026-12-02 11:36:14 UTC  CROP  P24 P24_c02.jpg scan_box=960,1497,1336,1632 size=700x251
2026-12-02 11:36:14 UTC  CROP  P25 P25_c01.jpg scan_box=607,1689,881,1825 size=700x347
2026-12-02 11:36:15 UTC  CROP  P25 P25_c02.jpg scan_box=970,1689,1217,1811 size=700x346
2026-12-02 11:36:15 UTC  CROP  P27 P27_c01.jpg scan_box=65,842,280,966 size=700x404 on=G02
2026-12-02 11:37:50 UTC  READINGS  places=23 letters=45 seen_sha256=a7b716856a9b99a833637bda6eab4c371f8a1ffb23cabc8e9266fa1f6e471d6a
2026-12-02 11:40:19 UTC  CROP  P27 P27_c02.jpg scan_box=266,240,607,313 size=700x150 on=G01
2026-12-02 11:40:19 UTC  CROP  P27 P27_c03.jpg scan_box=1033,232,1225,303 size=700x259 on=G01
2026-12-02 11:40:19 UTC  CROP  X01 X01_c01.jpg scan_box=1212,271,1547,345 size=700x155 on=G01
2026-12-02 11:40:20 UTC  CROP  P09 P09_c02.jpg scan_box=1177,386,1285,445 size=700x382
2026-12-02 11:40:20 UTC  CROP  P21 P21_c01.jpg scan_box=445,1220,838,1298 size=700x139
2026-12-02 11:43:07 UTC  APPLY  places=23 changed=12 page_sha256=b2c349e7a8a3c939630182b163a86a5f57635c413e38b2eed48675e08759fb9e answers_sha256=f962b9bfcd1ee78d62fa69bebf532a82638c6abf708b18ced755bae1100fa01b unknown_commands=0
2026-12-02 11:43:07 UTC  DONE  all conditions hold
2026-12-02 12:05:38 UTC  DONE  all conditions hold
```
