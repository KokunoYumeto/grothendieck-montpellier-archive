# How the run worked: Q1_46_1_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_46_1_059

Page: cote 1, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 08:47:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 22 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 14 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:35 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=40
2026-12-02 08:23:28 UTC  CROP  P03 P03_c01.jpg scan_box=1224,228,1377,344 size=700x531
2026-12-02 08:23:28 UTC  CROP  P04 P04_c01.jpg scan_box=529,450,861,529 size=700x167
2026-12-02 08:23:28 UTC  CROP  P05 P05_c01.jpg scan_box=845,637,952,702 size=700x425
2026-12-02 08:23:29 UTC  CROP  P06 P06_c01.jpg scan_box=1448,616,1654,709 size=700x316
2026-12-02 08:23:29 UTC  CROP  P07 P07_c01.jpg scan_box=300,715,1025,854 size=700x134
2026-12-02 08:23:29 UTC  CROP  P08 P08_c01.jpg scan_box=327,827,494,975 size=700x620
2026-12-02 08:23:29 UTC  CROP  P09 P09_c01.jpg scan_box=750,849,915,941 size=700x390
2026-12-02 08:23:29 UTC  CROP  P10 P10_c01.jpg scan_box=934,884,1145,950 size=700x219
2026-12-02 08:23:29 UTC  CROP  P12 P12_c01.jpg scan_box=520,964,966,1036 size=700x113
2026-12-02 08:23:29 UTC  CROP  P14 P14_c01.jpg scan_box=1317,957,1432,1028 size=700x432
2026-12-02 08:23:30 UTC  CROP  P17 P17_c01.jpg scan_box=1547,1046,1632,1115 size=700x568
2026-12-02 08:23:30 UTC  CROP  P19 P19_c01.jpg scan_box=692,1221,911,1334 size=700x361
2026-12-02 08:23:30 UTC  CROP  P22 P22_c01.jpg scan_box=1204,1359,1645,1445 size=700x137
2026-12-02 08:23:30 UTC  CROP  P23 P23_c01.jpg scan_box=271,1426,798,1531 size=700x139
2026-12-02 08:23:30 UTC  CROP  P24 P24_c01.jpg scan_box=649,1466,798,1529 size=700x296
2026-12-02 08:23:30 UTC  CROP  P25 P25_c01.jpg scan_box=1032,1456,1208,1525 size=700x274
2026-12-02 08:23:30 UTC  CROP  P27 P27_c01.jpg scan_box=1004,1560,1107,1629 size=700x469
2026-12-02 08:23:31 UTC  CROP  P28 P28_c01.jpg scan_box=1183,1560,1248,1632 size=632x700
2026-12-02 08:23:31 UTC  CROP  P32 P32_c01.jpg scan_box=305,1703,466,1816 size=700x491
2026-12-02 08:23:31 UTC  CROP  P33 P33_c01.jpg scan_box=733,1700,883,1783 size=700x387
2026-12-02 08:23:31 UTC  CROP  P36 P36_c01.jpg scan_box=935,1939,1240,2014 size=700x172
2026-12-02 08:23:31 UTC  CROP  P40 P40_c01.jpg scan_box=981,2083,1635,2140 size=700x61
2026-12-02 08:23:31 UTC  CROP  P41 P41_c01.jpg scan_box=7,26,331,587 size=404x700 on=page.jpg
2026-12-02 08:23:32 UTC  CROP  P41 P41_c02.jpg scan_box=15,548,331,1108 size=395x700 on=page.jpg
2026-12-02 08:23:32 UTC  CROP  P41 P41_c03.jpg scan_box=15,1078,335,1630 size=406x700 on=page.jpg
2026-12-02 08:23:32 UTC  CROP  P41 P41_c04.jpg scan_box=15,1592,335,2141 size=408x700 on=page.jpg
2026-12-02 08:25:09 UTC  READINGS  places=29 letters=58 seen_sha256=c9d5d5582b4d2317ac4be02e4fd441c936133d508a8fda32f7382e37c9df9bcb
2026-12-02 08:26:59 UTC  CROP  P07 P07_c02.jpg scan_box=781,764,1595,824 size=700x52
2026-12-02 08:26:59 UTC  CROP  P35 P35_c01.jpg scan_box=459,1829,757,1913 size=700x197
2026-12-02 08:27:00 UTC  CROP  P41 P41_c05.jpg scan_box=171,380,335,937 size=206x700 on=page.jpg
2026-12-02 08:27:00 UTC  CROP  P41 P41_c06.jpg scan_box=160,1611,339,2129 size=242x700 on=page.jpg
2026-12-02 08:29:06 UTC  APPLY  places=29 changed=10 page_sha256=1e2a6296a440f17b22d5c81afc516cae441e26d127e8b3c288e0acb42d35c673 answers_sha256=f4a5ba3c649a54a9492b44bffc2906ac9abc9a27ad4d26bf3cd70fe59905a02e unknown_commands=0
2026-12-02 08:29:06 UTC  DONE  all conditions hold
2026-12-02 08:44:45 UTC  APPLY  places=29 changed=10 page_sha256=1e2a6296a440f17b22d5c81afc516cae441e26d127e8b3c288e0acb42d35c673 answers_sha256=9f1d0700c92cc48c2b44da6de177da08425c56e8e92ea8571eda1591fb18d7fd unknown_commands=0
2026-12-02 08:44:45 UTC  DONE  all conditions hold
2026-12-02 08:47:21 UTC  DONE  all conditions hold
```
