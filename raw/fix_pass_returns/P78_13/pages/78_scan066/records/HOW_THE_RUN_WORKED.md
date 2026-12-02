# How the run worked: P78_13_78_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_13_78_066

Page: cote 78, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:04 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=23
2026-12-02 07:59:15 UTC  CROP  P01 P01_c01.jpg scan_box=1327,15,1598,115 size=700x258
2026-12-02 07:59:15 UTC  CROP  P03 P03_c01.jpg scan_box=692,125,826,208 size=700x434
2026-12-02 07:59:15 UTC  CROP  P05 P05_c01.jpg scan_box=707,330,885,443 size=700x444
2026-12-02 07:59:16 UTC  CROP  P07 P07_c01.jpg scan_box=212,459,374,571 size=700x484
2026-12-02 07:59:16 UTC  CROP  P08 P08_c01.jpg scan_box=923,446,1013,562 size=543x700
2026-12-02 07:59:16 UTC  CROP  P09 P09_c01.jpg scan_box=1094,436,1197,553 size=616x700
2026-12-02 07:59:16 UTC  CROP  P10 P10_c01.jpg scan_box=1200,426,1371,537 size=700x454
2026-12-02 07:59:16 UTC  CROP  P12 P12_c01.jpg scan_box=456,668,821,804 size=700x261
2026-12-02 07:59:16 UTC  CROP  P13 P13_c01.jpg scan_box=1353,645,1513,762 size=700x512
2026-12-02 07:59:16 UTC  CROP  P14 P14_c01.jpg scan_box=1419,763,1594,846 size=700x332
2026-12-02 07:59:17 UTC  CROP  P15 P15_c01.jpg scan_box=1459,966,1663,1075 size=700x374
2026-12-02 07:59:17 UTC  CROP  P17 P17_c01.jpg scan_box=1340,1060,1624,1174 size=700x281
2026-12-02 07:59:17 UTC  CROP  P19 P19_c01.jpg scan_box=1046,1292,1199,1385 size=700x425
2026-12-02 07:59:17 UTC  CROP  P20 P20_c01.jpg scan_box=466,1517,819,1601 size=700x167
2026-12-02 07:59:17 UTC  CROP  P20 P20_c02.jpg scan_box=872,1514,1205,1625 size=700x233
2026-12-02 07:59:17 UTC  CROP  P21 P21_c01.jpg scan_box=408,1723,625,1833 size=700x355
2026-12-02 07:59:17 UTC  CROP  P21 P21_c02.jpg scan_box=670,1775,862,1916 size=700x514
2026-12-02 07:59:18 UTC  CROP  P21 P21_c03.jpg scan_box=874,1726,1059,1846 size=700x454
2026-12-02 07:59:18 UTC  CROP  P22 P22_c01.jpg scan_box=1306,1887,1458,2004 size=700x539
2026-12-02 07:59:18 UTC  CROP  P22 P22_c02.jpg scan_box=936,1928,1017,2029 size=561x700
2026-12-02 07:59:51 UTC  CROP  P22 P22_c03.jpg scan_box=1499,1909,1625,2030 size=700x672
2026-12-02 07:59:51 UTC  CROP  P23 P23_c01.jpg scan_box=1496,2117,1591,2192 size=700x553
2026-12-02 07:59:51 UTC  CROP  P23 P23_c02.jpg scan_box=685,2157,797,2214 size=700x356
2026-12-02 08:01:29 UTC  READINGS  places=19 letters=38 seen_sha256=40de15eeae171b98eaeb9c480273cde0ba85fc9def27f23311a77a2378c32a68
2026-12-02 08:05:34 UTC  APPLY  places=19 changed=5 page_sha256=8c6e2c362b7d67a336854e9e6799a8e903fb93f539555e90bd9d25073961a9c3 answers_sha256=10d70c950c30d01f953aa520ace7c7f9ddb3288f852b5b0b1843e7ff9147c777 unknown_commands=0
2026-12-02 08:05:34 UTC  DONE  all conditions hold
2026-12-02 08:30:55 UTC  DONE  all conditions hold
2026-12-02 08:32:09 UTC  DONE  all conditions hold
```
