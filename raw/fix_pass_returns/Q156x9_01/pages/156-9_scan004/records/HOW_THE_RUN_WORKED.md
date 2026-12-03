# How the run worked: Q156x9_01_156-9_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_01_156-9_004

Page: cote 156-9, scan 4. Written by tools/done.py from out/progress.log, 2026-12-03 09:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 12 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SKELETON | 4 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 24 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 14 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:01:17 UTC  PLACES  places=33 pictures=5 his=0 placed_by_map=25
2026-12-03 09:02:28 UTC  CROP  P01 P01_c01.jpg scan_box=1915,158,2276,219 size=700x118
2026-12-03 09:02:28 UTC  CROP  P02 P02_c01.jpg scan_box=2303,318,2383,399 size=691x700
2026-12-03 09:02:28 UTC  CROP  P03 P03_c01.jpg scan_box=2365,449,2441,529 size=665x700
2026-12-03 09:02:28 UTC  CROP  P04 P04_c01.jpg scan_box=1948,564,2050,688 size=576x700
2026-12-03 09:02:28 UTC  CROP  P05 P05_c01.jpg scan_box=2054,558,2202,657 size=700x468
2026-12-03 09:02:29 UTC  CROP  P06 P06_c01.jpg scan_box=2200,370,2287,460 size=677x700
2026-12-03 09:02:29 UTC  CROP  P07 P07_c01.jpg scan_box=2289,872,2442,950 size=700x357 on=G02
2026-12-03 09:02:29 UTC  CROP  P08 P08_c01.jpg scan_box=2053,713,2179,802 size=700x494
2026-12-03 09:02:29 UTC  CROP  P10 P10_c01.jpg scan_box=2440,1122,2528,1192 size=700x557 on=G02
2026-12-03 09:02:29 UTC  CROP  P12 P12_c01.jpg scan_box=1931,1155,2047,1292 size=593x700 on=G03
2026-12-03 09:02:29 UTC  CROP  P14 P14_c01.jpg scan_box=2207,1134,2452,1256 size=700x349 on=G03
2026-12-03 09:02:29 UTC  CROP  P15 P15_c01.jpg scan_box=2143,2105,2273,2198 size=700x501 on=G05
2026-12-03 09:02:30 UTC  CROP  P18 P18_c01.jpg scan_box=3074,470,3310,558 size=700x261 on=G01
2026-12-03 09:02:30 UTC  CROP  P19 P19_c01.jpg scan_box=2673,550,3308,622 size=700x79 on=G01
2026-12-03 09:02:30 UTC  CROP  P20 P20_c01.jpg scan_box=3034,641,3305,712 size=700x183 on=G02
2026-12-03 09:02:30 UTC  CROP  P21 P21_c01.jpg scan_box=3152,724,3313,806 size=700x357 on=G02
2026-12-03 09:02:30 UTC  CROP  P23 P23_c01.jpg scan_box=2849,1024,3000,1101 size=700x357
2026-12-03 09:02:30 UTC  CROP  P24 P24_c01.jpg scan_box=3060,991,3277,1071 size=700x258
2026-12-03 09:02:30 UTC  CROP  P25 P25_c01.jpg scan_box=3012,1100,3281,1173 size=700x190
2026-12-03 09:02:31 UTC  CROP  P26 P26_c01.jpg scan_box=2410,1223,2566,1408 size=590x700
2026-12-03 09:02:31 UTC  CROP  P27 P27_c01.jpg scan_box=2443,1466,2645,1524 size=700x201
2026-12-03 09:02:31 UTC  CROP  P28 P28_c01.jpg scan_box=2446,1574,2735,1681 size=700x259
2026-12-03 09:02:31 UTC  CROP  P29 P29_c01.jpg scan_box=2762,1865,2984,1948 size=700x262
2026-12-03 09:02:31 UTC  CROP  P30 P30_c01.jpg scan_box=2665,1948,3188,2024 size=700x102
2026-12-03 09:02:31 UTC  CROP  P31 P31_c01.jpg scan_box=2442,2075,2829,2158 size=700x150
2026-12-03 09:02:31 UTC  CROP  P32 P32_c01.jpg scan_box=2438,2200,3068,2275 size=700x83
2026-12-03 09:02:32 UTC  CROP  P33 P33_c01.jpg scan_box=3108,2305,3306,2357 size=700x184
2026-12-03 09:03:49 UTC  READINGS  places=33 letters=65 seen_sha256=27e8b186123ef474eb14c69ffbbcde31faa33ebd7267d4cb54beed499f6edae2
2026-12-03 09:05:16 UTC  CROP  P15 P15_c02.jpg scan_box=2317,1885,2391,1944 size=700x558 on=G04
2026-12-03 09:05:16 UTC  CROP  P23 P23_c02.jpg scan_box=2743,1045,2848,1111 size=700x440 on=G02
2026-12-03 09:05:16 UTC  CROP  P31 P31_c02.jpg scan_box=2771,2064,3025,2115 size=700x141 on=G05
2026-12-03 09:05:16 UTC  CROP  P34 P34_c01.jpg scan_box=1675,1157,2096,1531 size=700x622 on=G03
2026-12-03 09:05:17 UTC  CROP  P35 P35_c01.jpg scan_box=1708,2169,2303,2293 size=700x146 on=G05
2026-12-03 09:05:17 UTC  CROP  P35 P35_c02.jpg scan_box=1726,2276,2420,2355 size=700x80 on=G05
2026-12-03 09:06:54 UTC  CROP  X01 X01_c01.jpg scan_box=3102,996,3304,1038 size=700x146 on=G02
2026-12-03 09:06:54 UTC  CROP  X02 X02_c01.jpg scan_box=1556,2257,1613,2328 size=562x700 on=G05
2026-12-03 09:06:54 UTC  CROP  X03 X03_c01.jpg scan_box=2693,354,3308,448 size=700x107 on=G01
2026-12-03 09:08:45 UTC  APPLY  places=33 changed=17 page_sha256=858337a62732468fe880d1a553a383cb51bd9272c80e4d31dc5f03b53d4073b2 answers_sha256=82d61f9bb35aa872df803ba23d7d31a46444922845003c5038a79ab96a9950da unknown_commands=0
2026-12-03 09:08:45 UTC  DONE  all conditions hold
```
