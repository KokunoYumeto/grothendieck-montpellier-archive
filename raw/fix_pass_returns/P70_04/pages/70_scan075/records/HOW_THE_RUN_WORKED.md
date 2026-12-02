# How the run worked: P70_04_70_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_04_70_075

Page: cote 70, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 08:38:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 49 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 59 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

49 places listed.

| by choice | places |
|---|---|
| a letter | 36 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| PLAIN | 3 |
| SENSE | 2 |
| STROKE | 33 |

| confidence | places |
|---|---|
| high | 38 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 31 |
| kept, without a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:41:10 UTC  PLACES  places=49 pictures=5 his=0 placed_by_map=14
2026-12-01 18:42:16 UTC  CROP  P09 P09_c01.jpg scan_box=240,287,312,357 size=700x681
2026-12-01 18:42:17 UTC  CROP  P10 P10_c01.jpg scan_box=424,269,483,334 size=635x700
2026-12-01 18:42:17 UTC  CROP  P11 P11_c01.jpg scan_box=305,141,380,204 size=700x588
2026-12-01 18:42:18 UTC  CROP  P12 P12_c01.jpg scan_box=346,403,411,477 size=615x700
2026-12-01 18:42:18 UTC  CROP  P13 P13_c01.jpg scan_box=176,178,238,238 size=700x677
2026-12-01 18:42:18 UTC  CROP  P14 P14_c01.jpg scan_box=467,161,532,232 size=641x700
2026-12-01 18:42:19 UTC  CROP  P15 P15_c01.jpg scan_box=70,126,166,193 size=700x489
2026-12-01 18:42:19 UTC  CROP  P16 P16_c01.jpg scan_box=556,128,652,195 size=700x489
2026-12-01 18:42:20 UTC  CROP  P17 P17_c01.jpg scan_box=337,504,442,563 size=700x393
2026-12-01 18:42:21 UTC  CROP  P18 P18_c01.jpg scan_box=295,36,382,102 size=700x531
2026-12-01 18:42:21 UTC  CROP  P19 P19_c01.jpg scan_box=512,318,601,382 size=700x503
2026-12-01 18:42:22 UTC  CROP  P21 P21_c01.jpg scan_box=150,354,229,430 size=700x673
2026-12-01 18:42:22 UTC  CROP  P22 P22_c01.jpg scan_box=318,245,365,303 size=567x700
2026-12-01 18:42:22 UTC  CROP  P23 P23_c01.jpg scan_box=359,252,414,305 size=700x675
2026-12-01 18:42:23 UTC  CROP  P24 P24_c01.jpg scan_box=315,306,374,349 size=700x510
2026-12-01 18:42:24 UTC  CROP  P25 P25_c01.jpg scan_box=801,25,978,219 size=639x700
2026-12-01 18:42:24 UTC  CROP  P25 P25_c02.jpg scan_box=1030,69,1391,220 size=700x293
2026-12-01 18:42:25 UTC  CROP  P26 P26_c01.jpg scan_box=1007,239,1313,383 size=700x329
2026-12-01 18:42:26 UTC  CROP  P27 P27_c01.jpg scan_box=810,385,1408,458 size=700x85
2026-12-01 18:42:27 UTC  CROP  P28 P28_c01.jpg scan_box=52,502,119,580 size=601x700 on=G01
2026-12-01 18:42:28 UTC  CROP  P29 P29_c01.jpg scan_box=585,556,659,619 size=700x596
2026-12-01 18:42:28 UTC  CROP  P30 P30_c01.jpg scan_box=295,878,416,938 size=700x347
2026-12-01 18:42:29 UTC  CROP  P31 P31_c01.jpg scan_box=295,592,354,640 size=700x569
2026-12-01 18:42:29 UTC  CROP  P32 P32_c01.jpg scan_box=253,630,309,680 size=700x625
2026-12-01 18:42:29 UTC  CROP  P33 P33_c01.jpg scan_box=362,626,417,684 size=664x700
2026-12-01 18:42:30 UTC  CROP  P34 P34_c01.jpg scan_box=236,733,300,787 size=700x591
2026-12-01 18:42:30 UTC  CROP  P35 P35_c01.jpg scan_box=406,692,474,746 size=700x556
2026-12-01 18:42:45 UTC  CROP  P36 P36_c01.jpg scan_box=274,707,326,747 size=700x538
2026-12-01 18:42:45 UTC  CROP  P37 P37_c01.jpg scan_box=331,696,376,743 size=670x700
2026-12-01 18:42:46 UTC  CROP  P38 P38_c01.jpg scan_box=302,666,362,711 size=700x525
2026-12-01 18:42:46 UTC  CROP  P39 P39_c01.jpg scan_box=323,734,363,784 size=560x700
2026-12-01 18:42:47 UTC  CROP  P40 P40_c01.jpg scan_box=838,468,1060,656 size=700x593
2026-12-01 18:42:47 UTC  CROP  P40 P40_c02.jpg scan_box=1010,590,1393,665 size=700x137
2026-12-01 18:42:48 UTC  CROP  P40 P40_c03.jpg scan_box=1409,477,1687,712 size=700x592
2026-12-01 18:42:48 UTC  CROP  P41 P41_c01.jpg scan_box=997,680,1319,852 size=700x374
2026-12-01 18:42:49 UTC  CROP  P41 P41_c02.jpg scan_box=854,838,1524,918 size=700x84
2026-12-01 18:42:49 UTC  CROP  P42 P42_c01.jpg scan_box=119,922,417,1150 size=700x536
2026-12-01 18:42:49 UTC  CROP  P42 P42_c02.jpg scan_box=515,917,695,1099 size=692x700
2026-12-01 18:42:50 UTC  CROP  P43 P43_c01.jpg scan_box=808,953,1189,1123 size=700x312
2026-12-01 18:42:50 UTC  CROP  P43 P43_c02.jpg scan_box=1182,986,1658,1084 size=700x144
2026-12-01 18:42:51 UTC  CROP  P44 P44_c01.jpg scan_box=183,1219,666,1357 size=700x200
2026-12-01 18:42:52 UTC  CROP  P44 P44_c02.jpg scan_box=1275,1240,1640,1462 size=700x426
2026-12-01 18:42:53 UTC  CROP  P46 P46_c01.jpg scan_box=203,1568,738,1711 size=700x187
2026-12-01 18:42:56 UTC  CROP  P46 P46_c02.jpg scan_box=853,1570,1470,1643 size=700x83
2026-12-01 18:42:57 UTC  CROP  P46 P46_c03.jpg scan_box=557,1704,822,1771 size=700x177
2026-12-01 18:43:00 UTC  CROP  P46 P46_c04.jpg scan_box=541,1772,1334,1870 size=700x87
2026-12-01 18:43:01 UTC  CROP  P47 P47_c01.jpg scan_box=877,1847,1580,1943 size=700x96
2026-12-01 18:43:03 UTC  CROP  P48 P48_c01.jpg scan_box=460,1954,835,2029 size=700x140
2026-12-01 18:43:05 UTC  CROP  P48 P48_c02.jpg scan_box=831,1961,1020,2037 size=700x281
2026-12-01 18:43:07 UTC  CROP  P49 P49_c01.jpg scan_box=566,2084,946,2156 size=700x133
2026-12-01 18:43:08 UTC  CROP  P49 P49_c02.jpg scan_box=1029,2079,1537,2161 size=700x113
2026-12-01 18:43:09 UTC  CROP  P50 P50_c01.jpg scan_box=631,2169,1228,2251 size=700x96
2026-12-02 07:57:42 UTC  CROP  P25 P25_c03.jpg scan_box=812,62,954,124 size=700x306
2026-12-02 07:57:43 UTC  CROP  P37 P37_c02.jpg scan_box=336,699,397,755 size=700x643
2026-12-02 07:57:43 UTC  CROP  P38 P38_c02.jpg scan_box=317,655,377,716 size=689x700
2026-12-02 07:57:43 UTC  CROP  P46 P46_c05.jpg scan_box=886,1790,1209,1856 size=700x143
2026-12-02 07:57:43 UTC  CROP  P49 P49_c03.jpg scan_box=1110,2077,1266,2156 size=700x354
2026-12-02 07:57:43 UTC  CROP  P50 P50_c02.jpg scan_box=921,2168,1059,2251 size=700x421
2026-12-02 07:57:43 UTC  CROP  P50 P50_c03.jpg scan_box=1034,2163,1204,2252 size=700x366
2026-12-02 07:59:35 UTC  READINGS  places=49 letters=97 seen_sha256=7898364acdaf4ffa040114a7bcf4fd4f010352d65a2b6cc8e9ee746bc7e72748
2026-12-02 08:03:58 UTC  APPLY  places=49 changed=9 page_sha256=4b57d8a7272b722162066d937e44be4d577f31c56560819b2a0b7b0a2e18f76e answers_sha256=58e378ac03df670f3d72a9b8718823163d4b28afe0ad9eb8a58b211a6d8823de unknown_commands=0
2026-12-02 08:03:58 UTC  DONE  all conditions hold
2026-12-02 08:38:08 UTC  APPLY  places=49 changed=9 page_sha256=4b57d8a7272b722162066d937e44be4d577f31c56560819b2a0b7b0a2e18f76e answers_sha256=58e378ac03df670f3d72a9b8718823163d4b28afe0ad9eb8a58b211a6d8823de unknown_commands=0
2026-12-02 08:38:08 UTC  DONE  all conditions hold
2026-12-02 08:38:35 UTC  DONE  all conditions hold
```
