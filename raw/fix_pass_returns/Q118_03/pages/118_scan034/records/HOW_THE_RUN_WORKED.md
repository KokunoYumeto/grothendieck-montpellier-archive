# How the run worked: Q118_03_118_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_03_118_034

Page: cote 118, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:46:21 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=23
2026-12-02 11:47:15 UTC  CROP  P01 P01_c01.jpg scan_box=773,219,1213,386 size=700x266
2026-12-02 11:47:15 UTC  CROP  P01 P01_c02.jpg scan_box=770,362,1255,537 size=700x253
2026-12-02 11:47:15 UTC  CROP  P02 P02_c01.jpg scan_box=507,548,771,672 size=700x329
2026-12-02 11:47:15 UTC  CROP  P03 P03_c01.jpg scan_box=1015,525,1251,645 size=700x356
2026-12-02 11:47:16 UTC  CROP  P08 P08_c01.jpg scan_box=1278,1232,1425,1382 size=686x700
2026-12-02 11:47:16 UTC  CROP  P09 P09_c01.jpg scan_box=337,1260,449,1422 size=484x700
2026-12-02 11:47:16 UTC  CROP  P10 P10_c01.jpg scan_box=302,1463,819,1541 size=700x106
2026-12-02 11:47:16 UTC  CROP  P13 P13_c01.jpg scan_box=496,1598,680,1702 size=700x396
2026-12-02 11:47:16 UTC  CROP  P15 P15_c01.jpg scan_box=1047,1769,1617,1861 size=700x113
2026-12-02 11:47:17 UTC  CROP  P15 P15_c02.jpg scan_box=1097,1869,1351,2043 size=700x480
2026-12-02 11:47:17 UTC  CROP  P16 P16_c01.jpg scan_box=1528,1939,1740,2071 size=700x436
2026-12-02 11:47:17 UTC  CROP  P16 P16_c02.jpg scan_box=690,2113,824,2211 size=700x512
2026-12-02 11:47:17 UTC  CROP  P18 P18_c01.jpg scan_box=498,2199,606,2288 size=700x577
2026-12-02 11:47:17 UTC  CROP  P19 P19_c01.jpg scan_box=595,2215,702,2280 size=700x425
2026-12-02 11:47:18 UTC  CROP  P20 P20_c01.jpg scan_box=1098,2170,1315,2256 size=700x277
2026-12-02 11:47:18 UTC  CROP  P21 P21_c01.jpg scan_box=523,2263,1062,2333 size=700x91
2026-12-02 11:47:18 UTC  CROP  P22 P22_c01.jpg scan_box=1054,2314,1198,2376 size=700x301
2026-12-02 11:47:18 UTC  CROP  P23 P23_c01.jpg scan_box=1338,2357,1640,2431 size=700x172
2026-12-02 11:47:18 UTC  CROP  P23 P23_c02.jpg scan_box=633,2397,1236,2441 size=700x51
2026-12-02 11:47:18 UTC  CROP  P24 P24_c01.jpg scan_box=4,1225,346,1784 size=428x700 on=page.jpg
2026-12-02 11:48:21 UTC  CROP  P21 P21_c02.jpg scan_box=260,2307,481,2384 size=700x244
2026-12-02 11:48:21 UTC  CROP  P23 P23_c03.jpg scan_box=377,2408,651,2447 size=700x100
2026-12-02 11:48:47 UTC  READINGS  places=16 letters=31 seen_sha256=98d65443ec679215277ffdf2f9e2dc71990fe28d8aefd937d9d78b3eb6455c03
2026-12-02 11:50:16 UTC  CROP  X01 X01_c01.jpg scan_box=516,1515,800,1609 size=700x232 on=G03
2026-12-02 11:52:25 UTC  APPLY  places=16 changed=11 page_sha256=3bd0a85cfdb91d679522f22920f077e847dbcc3dc80c79445fec1c37c8afb5f2 answers_sha256=acde5d38cd09941baccd9a192083c68c97f9e7925ee5757d9181cde656628483 unknown_commands=0
2026-12-02 11:52:25 UTC  DONE  all conditions hold
2026-12-02 12:01:09 UTC  DONE  all conditions hold
2026-12-02 12:01:40 UTC  DONE  all conditions hold
```
