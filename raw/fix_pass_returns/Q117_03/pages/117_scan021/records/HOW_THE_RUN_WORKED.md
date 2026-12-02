# How the run worked: Q117_03_117_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_03_117_021

Page: cote 117, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 19:50:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 44 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 24 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 24 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:41:29 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=38
2026-12-02 19:42:46 UTC  CROP  P01 P01_c01.jpg scan_box=841,169,1199,277 size=700x211
2026-12-02 19:42:46 UTC  CROP  P02 P02_c01.jpg scan_box=506,286,1763,413 size=700x71
2026-12-02 19:42:47 UTC  CROP  P02 P02_c02.jpg scan_box=313,508,1679,635 size=700x65
2026-12-02 19:42:47 UTC  CROP  P03 P03_c01.jpg scan_box=342,682,1163,807 size=700x107
2026-12-02 19:42:48 UTC  CROP  P04 P04_c01.jpg scan_box=513,706,1600,850 size=700x93
2026-12-02 19:42:48 UTC  CROP  P05 P05_c01.jpg scan_box=1282,785,1701,876 size=700x152
2026-12-02 19:42:48 UTC  CROP  P06 P06_c01.jpg scan_box=1246,849,1438,940 size=700x332
2026-12-02 19:42:49 UTC  CROP  P07 P07_c01.jpg scan_box=1144,1045,1514,1198 size=700x289
2026-12-02 19:42:50 UTC  CROP  P09 P09_c01.jpg scan_box=656,1458,1011,1797 size=700x668 on=G03
2026-12-02 19:42:50 UTC  CROP  P10 P10_c01.jpg scan_box=691,1726,1521,1859 size=700x112 on=G03
2026-12-02 19:42:51 UTC  CROP  P11 P11_c01.jpg scan_box=1544,1775,1738,1899 size=700x447 on=G03
2026-12-02 19:42:51 UTC  CROP  P12 P12_c01.jpg scan_box=278,1957,530,2064 size=700x297 on=G03
2026-12-02 19:42:52 UTC  CROP  P13 P13_c01.jpg scan_box=586,1961,1330,2109 size=700x139 on=G03
2026-12-02 19:42:52 UTC  CROP  P15 P15_c01.jpg scan_box=1483,2213,1810,2328 size=700x246 on=G03
2026-12-02 19:42:53 UTC  CROP  P17 P17_c01.jpg scan_box=891,2306,1647,2430 size=700x115 on=G03
2026-12-02 19:42:54 UTC  CROP  P19 P19_c01.jpg scan_box=1972,214,2477,339 size=700x173 on=G01
2026-12-02 19:42:55 UTC  CROP  P20 P20_c01.jpg scan_box=3064,195,3272,327 size=700x444 on=G01
2026-12-02 19:43:38 UTC  CROP  P22 P22_c01.jpg scan_box=2734,630,3265,773 size=700x189 on=G01
2026-12-02 19:43:39 UTC  CROP  P23 P23_c01.jpg scan_box=1799,817,2043,1054 size=700x680
2026-12-02 19:43:39 UTC  CROP  P24 P24_c01.jpg scan_box=2030,736,2440,1098 size=700x618
2026-12-02 19:43:40 UTC  CROP  P25 P25_c01.jpg scan_box=2526,756,2995,963 size=700x309
2026-12-02 19:43:40 UTC  CROP  P26 P26_c01.jpg scan_box=2575,929,3048,1110 size=700x268 on=G02
2026-12-02 19:43:41 UTC  CROP  P27 P27_c01.jpg scan_box=2384,1148,2590,1278 size=700x442 on=G02
2026-12-02 19:43:41 UTC  CROP  P28 P28_c01.jpg scan_box=2895,1115,3252,1263 size=700x290 on=G02
2026-12-02 19:43:42 UTC  CROP  P29 P29_c01.jpg scan_box=1838,1514,2118,1692 size=700x445
2026-12-02 19:43:42 UTC  CROP  P30 P30_c01.jpg scan_box=2197,1666,2894,1811 size=700x146
2026-12-02 19:43:43 UTC  CROP  P32 P32_c01.jpg scan_box=2467,1908,2803,2050 size=700x296
2026-12-02 19:43:43 UTC  CROP  P33 P33_c01.jpg scan_box=2842,1866,3244,2053 size=700x326
2026-12-02 19:43:44 UTC  CROP  P34 P34_c01.jpg scan_box=1845,2043,2162,2253 size=700x464
2026-12-02 19:43:44 UTC  CROP  P36 P36_c01.jpg scan_box=2245,2290,2484,2430 size=700x410
2026-12-02 19:43:45 UTC  CROP  P37 P37_c01.jpg scan_box=2977,2276,3167,2356 size=700x295
2026-12-02 19:43:45 UTC  CROP  P38 P38_c01.jpg scan_box=2490,2357,2989,2446 size=700x125
2026-12-02 19:43:45 UTC  CROP  P39 P39_c01.jpg scan_box=1318,23,2643,593 size=700x301 on=page.jpg
2026-12-02 19:43:46 UTC  CROP  P40 P40_c01.jpg scan_box=2347,689,3069,1034 size=700x334 on=G01
2026-12-02 19:43:46 UTC  CROP  P39 P39_c02.jpg scan_box=2853,458,3468,730 size=700x310 on=G01
2026-12-02 19:43:47 UTC  CROP  P02 P02_c03.jpg scan_box=1442,496,1691,616 size=700x337
2026-12-02 19:43:47 UTC  CROP  P03 P03_c02.jpg scan_box=1024,677,1424,792 size=700x201
2026-12-02 19:43:48 UTC  CROP  P13 P13_c02.jpg scan_box=912,1971,1628,2106 size=700x132 on=G03
2026-12-02 19:44:54 UTC  CROP  P02 P02_c04.jpg scan_box=1648,267,1768,384 size=700x682
2026-12-02 19:44:55 UTC  CROP  P13 P13_c03.jpg scan_box=309,2169,1025,2300 size=700x128 on=G03
2026-12-02 19:44:55 UTC  CROP  P25 P25_c02.jpg scan_box=2985,735,3463,945 size=700x308 on=G01
2026-12-02 19:44:56 UTC  CROP  P26 P26_c02.jpg scan_box=2997,938,3465,1155 size=700x325 on=G01
2026-12-02 19:44:56 UTC  CROP  P40 P40_c02.jpg scan_box=1185,1570,1689,1715 size=700x201 on=G03
2026-12-02 19:44:56 UTC  CROP  P38 P38_c02.jpg scan_box=2632,2346,2906,2439 size=700x238 on=G03
2026-12-02 19:45:59 UTC  READINGS  places=33 letters=63 seen_sha256=055ebe08ad6ed13200550d7b5875fe62fbbf76e8f1a8d8bb483ed95bab2dd72d
2026-12-02 19:47:32 UTC  CROP  P05 P05_c02.jpg scan_box=1309,728,1426,866 size=593x700
2026-12-02 19:47:33 UTC  CROP  P13 P13_c04.jpg scan_box=318,2178,512,2288 size=700x397 on=G03
2026-12-02 19:50:43 UTC  APPLY  places=33 changed=9 page_sha256=a7e477c97ff2902210481b78d97ba70021590b4202179a2923b7aec7e91c4523 answers_sha256=0ea0e55b93f507643d90d251e353dde1c114538f67eac98bac03af99f9c599c0 unknown_commands=0
2026-12-02 19:50:44 UTC  DONE  all conditions hold
```
