# How the run worked: Q21_02_21_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_02_21_010

Page: cote 21, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| PLAIN | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 26 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:19 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=43
2026-12-02 09:02:39 UTC  CROP  P01 P01_c01.jpg scan_box=611,245,672,297 size=700x597
2026-12-02 09:02:39 UTC  CROP  P06 P06_c01.jpg scan_box=556,498,666,564 size=700x420
2026-12-02 09:02:39 UTC  CROP  P06 P06_c02.jpg scan_box=868,498,979,562 size=700x404
2026-12-02 09:02:39 UTC  CROP  P07 P07_c01.jpg scan_box=322,606,449,655 size=700x270
2026-12-02 09:02:40 UTC  CROP  P08 P08_c01.jpg scan_box=1042,611,1126,664 size=700x442
2026-12-02 09:02:41 UTC  CROP  P09 P09_c01.jpg scan_box=765,660,948,728 size=700x260
2026-12-02 09:02:41 UTC  CROP  P09 P09_c02.jpg scan_box=1338,660,1520,727 size=700x258
2026-12-02 09:02:41 UTC  CROP  P13 P13_c01.jpg scan_box=216,925,786,976 size=700x63
2026-12-02 09:02:41 UTC  CROP  P15 P15_c01.jpg scan_box=514,980,786,1033 size=700x136
2026-12-02 09:02:41 UTC  CROP  P18 P18_c01.jpg scan_box=225,1005,371,1075 size=700x336
2026-12-02 09:02:41 UTC  CROP  P21 P21_c01.jpg scan_box=923,1142,1108,1205 size=700x238
2026-12-02 09:02:42 UTC  CROP  P22 P22_c01.jpg scan_box=431,1318,546,1365 size=700x286
2026-12-02 09:02:42 UTC  CROP  P23 P23_c01.jpg scan_box=439,1453,525,1503 size=700x407
2026-12-02 09:02:42 UTC  CROP  P26 P26_c01.jpg scan_box=593,1505,729,1552 size=700x242
2026-12-02 09:02:42 UTC  CROP  P27 P27_c01.jpg scan_box=1101,1510,1155,1559 size=700x635
2026-12-02 09:02:42 UTC  CROP  P28 P28_c01.jpg scan_box=538,1560,619,1611 size=700x441
2026-12-02 09:02:43 UTC  CROP  P29 P29_c01.jpg scan_box=217,1665,505,1726 size=700x148
2026-12-02 09:02:43 UTC  CROP  P30 P30_c01.jpg scan_box=1453,1665,1676,1742 size=700x242
2026-12-02 09:02:43 UTC  CROP  P31 P31_c01.jpg scan_box=372,1719,532,1783 size=700x280
2026-12-02 09:02:43 UTC  CROP  P32 P32_c01.jpg scan_box=633,1716,957,1782 size=700x143
2026-12-02 09:02:43 UTC  CROP  P33 P33_c01.jpg scan_box=398,1790,499,1841 size=700x353
2026-12-02 09:02:43 UTC  CROP  P34 P34_c01.jpg scan_box=526,1846,586,1896 size=700x583
2026-12-02 09:02:44 UTC  CROP  P35 P35_c01.jpg scan_box=1412,1836,1651,1914 size=700x228
2026-12-02 09:02:44 UTC  CROP  P36 P36_c01.jpg scan_box=1070,1901,1133,1948 size=700x522
2026-12-02 09:02:44 UTC  CROP  P37 P37_c01.jpg scan_box=1316,1900,1410,1964 size=700x477
2026-12-02 09:02:44 UTC  CROP  P38 P38_c01.jpg scan_box=1495,1885,1603,1957 size=700x467
2026-12-02 09:02:44 UTC  CROP  P39 P39_c01.jpg scan_box=1252,1943,1325,2000 size=700x547
2026-12-02 09:02:45 UTC  CROP  P40 P40_c01.jpg scan_box=1454,1959,1516,2012 size=700x598
2026-12-02 09:02:45 UTC  CROP  P41 P41_c01.jpg scan_box=429,1996,529,2051 size=700x385
2026-12-02 09:02:45 UTC  CROP  P42 P42_c01.jpg scan_box=867,2008,920,2065 size=651x700
2026-12-02 09:02:45 UTC  CROP  P43 P43_c01.jpg scan_box=918,2008,999,2064 size=700x484
2026-12-02 09:03:37 UTC  CROP  P30 P30_c02.jpg scan_box=1596,1653,1701,1743 size=700x600 on=page.jpg
2026-12-02 09:04:17 UTC  READINGS  places=29 letters=57 seen_sha256=8a5c249eec90d482f8461f67d7310005a90487f9f7d673ff3672ec21506cfe5a
2026-12-02 09:06:36 UTC  CROP  P09 P09_c03.jpg scan_box=655,665,764,710 size=700x289
2026-12-02 09:08:11 UTC  APPLY  places=29 changed=5 page_sha256=e39d410084a3cd278cc303b629c9acb0fef1bb3983be122ae237e1ea8f559ef5 answers_sha256=09c104532fb8168bcfc990ac1c4881ce397b081f74a69ae97a4da8292435be68 unknown_commands=0
2026-12-02 09:08:11 UTC  DONE  all conditions hold
2026-12-02 09:40:30 UTC  DONE  all conditions hold
```
