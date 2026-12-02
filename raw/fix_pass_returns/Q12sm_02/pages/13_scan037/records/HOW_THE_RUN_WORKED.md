# How the run worked: Q12sm_02_13_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12sm_02_13_037

Page: cote 13, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 16:34:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 8 |
| open | 25 |

| decided by | places |
|---|---|
| INK | 21 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 8 |
| medium | 17 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 17 |
| kept, without a close-up | 1 |

Changed without a close-up: P34 (none (G07 x0.85)).

## The log

```
2026-12-02 16:00:14 UTC  PLACES  places=34 pictures=7 his=0 placed_by_map=50
2026-12-02 16:03:28 UTC  CROP  P03 P03_c01.jpg scan_box=985,20,1067,91 size=700x606
2026-12-02 16:03:28 UTC  CROP  P05 P05_c01.jpg scan_box=30,159,252,321 size=700x511
2026-12-02 16:03:28 UTC  CROP  P05 P05_c02.jpg scan_box=343,163,746,266 size=700x179
2026-12-02 16:03:28 UTC  CROP  P06 P06_c01.jpg scan_box=142,443,430,538 size=700x231
2026-12-02 16:03:28 UTC  CROP  P07 P07_c01.jpg scan_box=138,547,487,650 size=700x207
2026-12-02 16:03:29 UTC  CROP  P08 P08_c01.jpg scan_box=274,616,505,711 size=700x288
2026-12-02 16:03:29 UTC  CROP  P11 P11_c01.jpg scan_box=1202,759,1438,855 size=700x285
2026-12-02 16:03:29 UTC  CROP  P15 P15_c01.jpg scan_box=461,1192,535,1259 size=700x634
2026-12-02 16:03:29 UTC  CROP  P15 P15_c02.jpg scan_box=911,1189,1002,1257 size=700x523
2026-12-02 16:03:29 UTC  CROP  P17 P17_c01.jpg scan_box=1206,1232,1662,1309 size=700x118
2026-12-02 16:03:29 UTC  CROP  P19 P19_c01.jpg scan_box=750,1308,1084,1377 size=700x145
2026-12-02 16:03:29 UTC  CROP  P20 P20_c01.jpg scan_box=477,1353,910,1455 size=700x165
2026-12-02 16:03:30 UTC  CROP  P21 P21_c01.jpg scan_box=1154,1347,1564,1513 size=700x283
2026-12-02 16:03:30 UTC  CROP  P22 P22_c01.jpg scan_box=193,1562,275,1612 size=700x427 on=G07
2026-12-02 16:03:30 UTC  CROP  P26 P26_c01.jpg scan_box=951,2034,1322,2136 size=700x192
2026-12-02 16:03:30 UTC  CROP  P27 P27_c01.jpg scan_box=128,1655,231,1741 size=700x584
2026-12-02 16:03:30 UTC  CROP  P28 P28_c01.jpg scan_box=1162,1613,1438,1691 size=700x198
2026-12-02 16:03:30 UTC  CROP  P31 P31_c01.jpg scan_box=446,1708,762,1779 size=700x157
2026-12-02 16:03:31 UTC  CROP  P33 P33_c01.jpg scan_box=1085,1753,1227,1836 size=700x409
2026-12-02 16:03:31 UTC  CROP  P35 P35_c01.jpg scan_box=140,1826,207,1889 size=700x658
2026-12-02 16:03:31 UTC  CROP  P38 P38_c01.jpg scan_box=129,1872,207,1933 size=700x547
2026-12-02 16:03:31 UTC  CROP  P39 P39_c01.jpg scan_box=713,1852,883,1919 size=700x276
2026-12-02 16:03:31 UTC  CROP  P40 P40_c01.jpg scan_box=1093,1840,1226,1919 size=700x416
2026-12-02 16:03:31 UTC  CROP  P42 P42_c01.jpg scan_box=1200,1878,1412,1949 size=700x234
2026-12-02 16:03:32 UTC  CROP  P44 P44_c01.jpg scan_box=488,1931,622,2009 size=700x407
2026-12-02 16:03:32 UTC  CROP  P45 P45_c01.jpg scan_box=647,1960,747,2041 size=700x567
2026-12-02 16:03:32 UTC  CROP  P46 P46_c01.jpg scan_box=735,1955,864,2028 size=700x396
2026-12-02 16:03:32 UTC  CROP  P48 P48_c01.jpg scan_box=228,2078,640,2143 size=700x110
2026-12-02 16:03:32 UTC  CROP  P50 P50_c01.jpg scan_box=802,826,1026,1030 size=700x638 on=G03
2026-12-02 16:04:24 UTC  CROP  X01 X01_c01.jpg scan_box=1431,895,1630,979 size=700x295 on=G04
2026-12-02 16:04:25 UTC  CROP  X02 X02_c01.jpg scan_box=737,1565,844,1628 size=700x412 on=G07
2026-12-02 16:04:25 UTC  CROP  P26 P26_c02.jpg scan_box=1330,2058,1649,2145 size=700x191
2026-12-02 16:04:25 UTC  CROP  P05 P05_c03.jpg scan_box=868,221,1450,391 size=700x204
2026-12-02 16:04:25 UTC  CROP  P23 P23_c01.jpg scan_box=624,1514,698,1597 size=624x700 on=G06
2026-12-02 16:23:31 UTC  READINGS  places=34 letters=35 seen_sha256=c339cef513cdcd2ca28fc7c31f4433764c8ecfb809baf9f742dfdaf7fa919886
2026-12-02 16:24:06 UTC  CROP  P03 P03_c02.jpg scan_box=48,45,93,100 size=573x700
2026-12-02 16:24:07 UTC  CROP  X01 X01_c02.jpg scan_box=330,898,456,967 size=700x383 on=G04
2026-12-02 16:24:07 UTC  CROP  P57 P57_c01.jpg scan_box=11,1726,178,1882 size=700x654 on=G07
2026-12-02 16:24:07 UTC  CROP  P51 P51_c01.jpg scan_box=482,275,788,486 size=700x483 on=G02
2026-12-02 16:24:07 UTC  CROP  P52 P52_c01.jpg scan_box=948,271,1227,377 size=700x266 on=G02
2026-12-02 16:24:07 UTC  CROP  P53 P53_c01.jpg scan_box=1289,267,1488,382 size=700x405 on=G02
2026-12-02 16:32:07 UTC  APPLY  places=34 changed=18 page_sha256=e8b7dce52a7b9b7459e5abdcd870062e07bea80060752f3484a2c2edc439ca2c answers_sha256=1c391781b80a3343ebadf1e6d906b91650cd64ee751518ebd557443fbfc8c7bb unknown_commands=1
2026-12-02 16:32:07 UTC  DONE  all conditions hold
2026-12-02 16:32:48 UTC  APPLY  places=34 changed=18 page_sha256=3b9bff28d0e5a17d8ab933f5ff406de133e9fe2c9d6570195550442ad9c1893c answers_sha256=1c391781b80a3343ebadf1e6d906b91650cd64ee751518ebd557443fbfc8c7bb unknown_commands=0
2026-12-02 16:32:48 UTC  DONE  all conditions hold
2026-12-02 16:34:27 UTC  DONE  all conditions hold
```
