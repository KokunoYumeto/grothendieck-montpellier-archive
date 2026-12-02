# How the run worked: Q134x2_13_134-2_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_13_134-2_047

Page: cote 134-2, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 26 |
| low | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 13 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:24 UTC  PLACES  places=27 pictures=10 his=5 placed_by_map=28
2026-12-02 08:31:21 UTC  CROP  P01 P01_c01.jpg scan_box=327,150,463,205 size=700x283
2026-12-02 08:31:21 UTC  CROP  P04 P04_c01.jpg scan_box=1345,523,1428,604 size=700x683
2026-12-02 08:31:21 UTC  CROP  P06 P06_c01.jpg scan_box=1341,746,1434,815 size=700x519
2026-12-02 08:31:22 UTC  CROP  P07 P07_c01.jpg scan_box=1428,744,1508,799 size=700x481
2026-12-02 08:31:22 UTC  CROP  P08 P08_c01.jpg scan_box=1527,745,1589,798 size=700x598
2026-12-02 08:31:22 UTC  CROP  P09 P09_c01.jpg scan_box=840,802,905,861 size=700x635
2026-12-02 08:31:22 UTC  CROP  P10 P10_c01.jpg scan_box=972,850,1074,910 size=700x412
2026-12-02 08:31:22 UTC  CROP  P12 P12_c01.jpg scan_box=645,1010,717,1070 size=700x583
2026-12-02 08:31:22 UTC  CROP  P13 P13_c01.jpg scan_box=355,1068,421,1129 size=700x647
2026-12-02 08:31:22 UTC  CROP  P14 P14_c01.jpg scan_box=767,1057,824,1120 size=633x700
2026-12-02 08:31:23 UTC  CROP  P16 P16_c01.jpg scan_box=159,1176,325,1230 size=700x228
2026-12-02 08:31:23 UTC  CROP  P19 P19_c01.jpg scan_box=186,1377,288,1439 size=700x425
2026-12-02 08:31:23 UTC  CROP  P20 P20_c01.jpg scan_box=15,1445,351,1590 size=700x302
2026-12-02 08:31:23 UTC  CROP  P21 P21_c01.jpg scan_box=548,1511,724,1558 size=700x187
2026-12-02 08:31:23 UTC  CROP  P23 P23_c01.jpg scan_box=717,1725,968,1782 size=700x159
2026-12-02 08:31:23 UTC  CROP  P24 P24_c01.jpg scan_box=1455,1826,1546,1888 size=700x477
2026-12-02 08:31:24 UTC  CROP  P25 P25_c01.jpg scan_box=1579,1827,1641,1886 size=700x666
2026-12-02 08:31:24 UTC  CROP  P26 P26_c01.jpg scan_box=1500,1887,1661,1950 size=700x274
2026-12-02 08:31:24 UTC  CROP  P28 P28_c01.jpg scan_box=181,2184,309,2249 size=700x355
2026-12-02 08:31:24 UTC  CROP  P29 P29_c01.jpg scan_box=794,3,906,96 size=700x581 on=page.jpg
2026-12-02 08:31:24 UTC  CROP  P32 P32_c01.jpg scan_box=149,1498,257,1574 size=700x493 on=G08
2026-12-02 08:32:59 UTC  READINGS  places=27 letters=52 seen_sha256=a81d594037689e8b92aada2140d1f2cdc85111ec9758998fc9ae30ca348e43df
2026-12-02 08:34:01 UTC  CROP  P29 P29_c02.jpg scan_box=1456,1428,1562,1491 size=700x416 on=G08
2026-12-02 08:34:01 UTC  CROP  X01 X01_c01.jpg scan_box=1335,1377,1429,1442 size=700x484 on=G07
2026-12-02 08:34:01 UTC  CROP  X02 X02_c01.jpg scan_box=1550,202,1671,239 size=700x214 on=G01
2026-12-02 08:35:33 UTC  CROP  X03 X03_c01.jpg scan_box=14,1435,292,1679 size=700x614 on=G08
2026-12-02 08:36:49 UTC  APPLY  places=27 changed=11 page_sha256=1484f4248dff29aab52b4e60134f8d4fb431a09a0b13165bc566d04774a05ed3 answers_sha256=aa372db0662e78cb090ffdfb45a3d224995506fb858fe2db62d76c90955259c1 unknown_commands=0
2026-12-02 08:36:49 UTC  DONE  all conditions hold
2026-12-02 08:53:27 UTC  DONE  all conditions hold
```
