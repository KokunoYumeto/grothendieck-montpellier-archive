# How the run worked: P84_01_84_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_01_84_002

Page: cote 84, scan 2. Written by tools/done.py from out/progress.log, 2026-12-01 18:42:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 49 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 3 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 19 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 14 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 18:36:14 UTC  PLACES  places=34 pictures=7 his=0 placed_by_map=35
2026-12-01 18:37:37 UTC  CROP  P01 P01_c01.jpg scan_box=397,17,680,179 size=700x401
2026-12-01 18:37:37 UTC  CROP  P02 P02_c01.jpg scan_box=757,40,1192,95 size=700x89
2026-12-01 18:37:38 UTC  CROP  P04 P04_c01.jpg scan_box=1527,98,1994,216 size=700x177
2026-12-01 18:37:39 UTC  CROP  P04 P04_c02.jpg scan_box=2195,216,2742,294 size=700x100
2026-12-01 18:37:40 UTC  CROP  P05 P05_c01.jpg scan_box=402,308,735,410 size=700x214
2026-12-01 18:37:41 UTC  CROP  P06 P06_c01.jpg scan_box=996,277,1766,358 size=700x74
2026-12-01 18:37:41 UTC  CROP  P08 P08_c01.jpg scan_box=960,529,1471,619 size=700x123
2026-12-01 18:37:42 UTC  CROP  P09 P09_c01.jpg scan_box=1122,771,1526,864 size=700x161
2026-12-01 18:37:42 UTC  CROP  P10 P10_c01.jpg scan_box=1077,1061,1333,1201 size=700x383
2026-12-01 18:37:43 UTC  CROP  P11 P11_c01.jpg scan_box=638,1552,1283,1670 size=700x128
2026-12-01 18:37:43 UTC  CROP  P12 P12_c01.jpg scan_box=1170,1730,1775,1860 size=700x150
2026-12-01 18:37:44 UTC  CROP  P13 P13_c01.jpg scan_box=1184,2023,1689,2109 size=700x119
2026-12-01 18:37:44 UTC  CROP  P14 P14_c01.jpg scan_box=1773,2009,2189,2099 size=700x151
2026-12-01 18:37:45 UTC  CROP  P15 P15_c01.jpg scan_box=2499,2056,2694,2144 size=700x316
2026-12-01 18:37:46 UTC  CROP  P17 P17_c01.jpg scan_box=803,2143,1410,2339 size=700x226
2026-12-01 18:37:47 UTC  CROP  P18 P18_c01.jpg scan_box=707,2353,1346,2449 size=700x105
2026-12-01 18:37:48 UTC  CROP  P19 P19_c01.jpg scan_box=385,2538,963,2783 size=700x297
2026-12-01 18:37:48 UTC  CROP  P19 P19_c02.jpg scan_box=944,2552,1360,2771 size=700x369
2026-12-01 18:37:49 UTC  CROP  P20 P20_c01.jpg scan_box=1660,2117,2309,2205 size=700x95
2026-12-01 18:37:49 UTC  CROP  P21 P21_c01.jpg scan_box=1703,2179,2321,2362 size=700x207
2026-12-01 18:37:50 UTC  CROP  P21 P21_c02.jpg scan_box=2264,2174,2793,2313 size=700x184
2026-12-01 18:37:50 UTC  CROP  P22 P22_c01.jpg scan_box=1907,2555,2394,2649 size=700x135
2026-12-01 18:38:06 UTC  CROP  P23 P23_c01.jpg scan_box=1919,2626,2333,2877 size=700x424
2026-12-01 18:38:07 UTC  CROP  P23 P23_c02.jpg scan_box=2344,2750,2779,2986 size=700x380
2026-12-01 18:38:08 UTC  CROP  P24 P24_c01.jpg scan_box=2223,3156,2612,3280 size=700x223
2026-12-01 18:38:09 UTC  CROP  P25 P25_c01.jpg scan_box=2696,3136,2789,3229 size=700x700
2026-12-01 18:38:11 UTC  CROP  P26 P26_c01.jpg scan_box=2218,3241,2588,3321 size=700x151
2026-12-01 18:38:12 UTC  CROP  P27 P27_c01.jpg scan_box=414,3170,888,3309 size=700x205
2026-12-01 18:38:13 UTC  CROP  P27 P27_c02.jpg scan_box=1388,3238,1849,3423 size=700x281
2026-12-01 18:38:14 UTC  CROP  P28 P28_c01.jpg scan_box=1050,3389,1359,3632 size=700x550
2026-12-01 18:38:14 UTC  CROP  P28 P28_c02.jpg scan_box=1490,3398,1910,3516 size=700x197
2026-12-01 18:38:15 UTC  CROP  P29 P29_c01.jpg scan_box=1026,3761,1322,3873 size=700x265
2026-12-01 18:38:16 UTC  CROP  P30 P30_c01.jpg scan_box=1044,3881,1327,3950 size=700x171
2026-12-01 18:38:17 UTC  CROP  P31 P31_c01.jpg scan_box=623,4149,754,4233 size=700x449 on=G07
2026-12-01 18:38:18 UTC  CROP  P32 P32_c01.jpg scan_box=1288,4034,1435,4153 size=700x567 on=G07
2026-12-01 18:38:19 UTC  CROP  P32 P32_c02.jpg scan_box=1484,3990,1802,4079 size=700x196 on=G07
2026-12-01 18:38:19 UTC  CROP  P33 P33_c01.jpg scan_box=1809,4117,1893,4190 size=700x608 on=G07
2026-12-01 18:38:20 UTC  CROP  P34 P34_c01.jpg scan_box=2207,3969,2553,4100 size=700x265
2026-12-01 18:38:20 UTC  CROP  P34 P34_c02.jpg scan_box=2227,4091,2456,4203 size=700x342
2026-12-01 18:38:21 UTC  CROP  P35 P35_c01.jpg scan_box=767,4377,931,4450 size=700x312
2026-12-01 18:38:22 UTC  CROP  P37 P37_c01.jpg scan_box=2203,1965,2810,2106 size=700x163 on=G04
2026-12-01 18:38:23 UTC  CROP  P39 P39_c01.jpg scan_box=1714,3616,2168,3793 size=700x273 on=G06
2026-12-01 18:38:24 UTC  CROP  P06 P06_c02.jpg scan_box=996,286,1221,339 size=700x165
2026-12-01 18:38:53 UTC  CROP  P04 P04_c03.jpg scan_box=1091,199,1758,276 size=700x81
2026-12-01 18:38:53 UTC  CROP  P17 P17_c02.jpg scan_box=380,2143,1022,2337 size=700x212
2026-12-01 18:38:53 UTC  CROP  P23 P23_c03.jpg scan_box=1915,2872,2389,3122 size=700x369
2026-12-01 18:38:54 UTC  CROP  P26 P26_c02.jpg scan_box=2060,3236,2422,3346 size=700x213
2026-12-01 18:38:54 UTC  CROP  P37 P37_c02.jpg scan_box=1963,1878,2568,2003 size=700x145 on=G04
2026-12-01 18:38:54 UTC  CROP  P39 P39_c02.jpg scan_box=1872,3616,2538,3800 size=700x193 on=G06
2026-12-01 18:39:59 UTC  READINGS  places=34 letters=67 seen_sha256=3f1b769c04d06561a748f10a30bdacc86835d57b9d45018ac80a0663013c96f3
2026-12-01 18:40:17 UTC  CROP  P04 P04_c04.jpg scan_box=2019,116,2301,219 size=700x256
2026-12-01 18:42:27 UTC  APPLY  places=34 changed=4 page_sha256=6585ff81704df4b1aded9fe957a908bf5d7471b842a811f67d4adeabc79b020b answers_sha256=2a10df3bc1869084dac74851e8fbcc108000eb550c50abf4dacd5035c1203a7c unknown_commands=0
2026-12-01 18:42:27 UTC  DONE  all conditions hold
```
