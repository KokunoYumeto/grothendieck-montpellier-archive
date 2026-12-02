# How the run worked: Q49_01_49_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q49_01_49_007

Page: cote 49, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:09 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=26
2026-12-02 09:32:49 UTC  CROP  P01 P01_c01.jpg scan_box=434,95,563,168 size=700x396
2026-12-02 09:32:49 UTC  CROP  P02 P02_c01.jpg scan_box=806,207,1148,323 size=700x237
2026-12-02 09:32:49 UTC  CROP  P03 P03_c01.jpg scan_box=610,344,825,438 size=700x306
2026-12-02 09:32:50 UTC  CROP  P04 P04_c01.jpg scan_box=579,509,1135,644 size=700x170 on=page.jpg
2026-12-02 09:32:50 UTC  CROP  P06 P06_c01.jpg scan_box=420,838,473,898 size=618x700
2026-12-02 09:32:50 UTC  CROP  P07 P07_c01.jpg scan_box=829,948,1182,1014 size=700x131
2026-12-02 09:32:50 UTC  CROP  P08 P08_c01.jpg scan_box=1257,925,1379,1011 size=700x493
2026-12-02 09:32:50 UTC  CROP  P09 P09_c01.jpg scan_box=343,989,703,1046 size=700x111
2026-12-02 09:32:50 UTC  CROP  P10 P10_c01.jpg scan_box=1021,1000,1090,1062 size=700x629
2026-12-02 09:32:50 UTC  CROP  P12 P12_c01.jpg scan_box=243,1017,552,1078 size=700x138
2026-12-02 09:32:51 UTC  CROP  P13 P13_c01.jpg scan_box=781,1023,845,1076 size=700x580
2026-12-02 09:32:51 UTC  CROP  P14 P14_c01.jpg scan_box=837,1026,914,1074 size=700x436
2026-12-02 09:32:51 UTC  CROP  P15 P15_c01.jpg scan_box=783,1059,1006,1127 size=700x213
2026-12-02 09:32:51 UTC  CROP  P15 P15_c02.jpg scan_box=990,1059,1236,1130 size=700x202
2026-12-02 09:32:52 UTC  CROP  P16 P16_c01.jpg scan_box=1348,1044,1669,1109 size=700x142
2026-12-02 09:32:52 UTC  CROP  P17 P17_c01.jpg scan_box=1248,1094,1503,1143 size=700x135
2026-12-02 09:32:52 UTC  CROP  P18 P18_c01.jpg scan_box=333,1330,443,1413 size=700x528
2026-12-02 09:32:52 UTC  CROP  P18 P18_c02.jpg scan_box=561,1302,758,1433 size=700x465
2026-12-02 09:32:52 UTC  CROP  P18 P18_c03.jpg scan_box=893,1316,1253,1431 size=700x224
2026-12-02 09:32:52 UTC  CROP  P19 P19_c01.jpg scan_box=763,1649,881,1725 size=700x451
2026-12-02 09:32:53 UTC  CROP  P20 P20_c01.jpg scan_box=293,1741,385,1826 size=700x647
2026-12-02 09:32:53 UTC  CROP  P21 P21_c01.jpg scan_box=537,1738,1047,1837 size=700x136
2026-12-02 09:32:53 UTC  CROP  P22 P22_c01.jpg scan_box=321,1829,624,1920 size=700x210
2026-12-02 09:32:53 UTC  CROP  P23 P23_c01.jpg scan_box=682,1820,919,1920 size=700x295
2026-12-02 09:32:53 UTC  CROP  P24 P24_c01.jpg scan_box=937,1820,1120,1918 size=700x375
2026-12-02 09:32:53 UTC  CROP  P25 P25_c01.jpg scan_box=376,2023,550,2084 size=700x245
2026-12-02 09:32:53 UTC  CROP  P26 P26_c01.jpg scan_box=396,2070,737,2133 size=700x129
2026-12-02 09:32:54 UTC  CROP  P27 P27_c01.jpg scan_box=1029,281,1575,394 size=700x145 on=G01
2026-12-02 09:32:54 UTC  CROP  P28 P28_c01.jpg scan_box=19,1297,333,1528 size=700x515 on=G03
2026-12-02 09:35:07 UTC  CROP  P04 P04_c02.jpg scan_box=797,513,993,621 size=700x386 on=page.jpg
2026-12-02 09:35:07 UTC  CROP  P27 P27_c02.jpg scan_box=1449,296,1568,344 size=700x282 on=G01
2026-12-02 09:35:07 UTC  CROP  P26 P26_c02.jpg scan_box=394,2070,484,2132 size=700x482
2026-12-02 09:36:19 UTC  READINGS  places=26 letters=49 seen_sha256=68e42cbd11ecd186c0b9b5b87134438e99ebd6183a32eee27b0dbcc7f533115e
2026-12-02 09:40:54 UTC  APPLY  places=26 changed=9 page_sha256=7d6522aaefd4beec373fe0ac76afa9679ee738161d1dab518c9afb27d2b33c38 answers_sha256=d14b8817a3fd5efe2c61e71a799fe80dc425c804afb74721cd8442f28456accb unknown_commands=0
2026-12-02 09:40:54 UTC  DONE  all conditions hold
2026-12-02 09:45:20 UTC  DONE  all conditions hold
```
