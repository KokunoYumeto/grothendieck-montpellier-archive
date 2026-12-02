# How the run worked: Q105_01_105_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_01_105_025

Page: cote 105, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:22:32 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=32
2026-12-02 11:23:47 UTC  CROP  P01 P01_c01.jpg scan_box=835,187,936,340 size=462x700
2026-12-02 11:23:47 UTC  CROP  P04 P04_c01.jpg scan_box=209,450,366,573 size=700x548
2026-12-02 11:23:47 UTC  CROP  P08 P08_c01.jpg scan_box=1376,531,1999,642 size=700x125
2026-12-02 11:23:47 UTC  CROP  P09 P09_c01.jpg scan_box=825,644,1037,742 size=700x324
2026-12-02 11:23:47 UTC  CROP  P10 P10_c01.jpg scan_box=1082,643,1304,745 size=700x322
2026-12-02 11:23:48 UTC  CROP  P11 P11_c01.jpg scan_box=1481,644,1657,745 size=700x402
2026-12-02 11:23:48 UTC  CROP  P14 P14_c01.jpg scan_box=282,1240,677,1338 size=700x174
2026-12-02 11:23:48 UTC  CROP  P15 P15_c01.jpg scan_box=276,1302,395,1439 size=608x700
2026-12-02 11:23:48 UTC  CROP  P16 P16_c01.jpg scan_box=1529,1287,2174,1427 size=700x152
2026-12-02 11:23:48 UTC  CROP  P19 P19_c01.jpg scan_box=1975,1570,2105,1642 size=700x388
2026-12-02 11:23:48 UTC  CROP  P20 P20_c01.jpg scan_box=263,1768,936,1880 size=700x116
2026-12-02 11:23:49 UTC  CROP  P21 P21_c01.jpg scan_box=959,1965,1097,2088 size=700x624
2026-12-02 11:23:49 UTC  CROP  P22 P22_c01.jpg scan_box=1002,2155,1113,2222 size=700x423
2026-12-02 11:23:49 UTC  CROP  P23 P23_c01.jpg scan_box=322,2218,546,2302 size=700x262
2026-12-02 11:23:49 UTC  CROP  P24 P24_c01.jpg scan_box=1161,2162,1236,2219 size=700x532
2026-12-02 11:23:49 UTC  CROP  P25 P25_c01.jpg scan_box=1267,2089,1490,2202 size=700x355
2026-12-02 11:23:49 UTC  CROP  P26 P26_c01.jpg scan_box=745,2941,1008,3014 size=700x194 on=G05
2026-12-02 11:23:50 UTC  CROP  P27 P27_c01.jpg scan_box=1758,2369,2078,2512 size=700x313
2026-12-02 11:23:50 UTC  CROP  P28 P28_c01.jpg scan_box=1319,2516,2090,2633 size=700x106
2026-12-02 11:23:50 UTC  CROP  P29 P29_c01.jpg scan_box=1153,2599,1251,2709 size=624x700
2026-12-02 11:23:50 UTC  CROP  P30 P30_c01.jpg scan_box=1907,2620,2074,2714 size=700x394
2026-12-02 11:23:50 UTC  CROP  P31 P31_c01.jpg scan_box=1893,2720,2111,2812 size=700x295
2026-12-02 11:23:51 UTC  CROP  P32 P32_c01.jpg scan_box=958,2803,1186,2863 size=700x184
2026-12-02 11:23:51 UTC  CROP  P33 P33_c01.jpg scan_box=15,483,354,1102 size=383x700 on=page.jpg
2026-12-02 11:23:51 UTC  CROP  P34 P34_c01.jpg scan_box=113,2351,412,2519 size=700x393 on=G04
2026-12-02 11:23:51 UTC  CROP  P36 P36_c01.jpg scan_box=279,2789,754,3000 size=700x311 on=G05
2026-12-02 11:25:02 UTC  CROP  P26 P26_c02.jpg scan_box=1841,2351,2077,2458 size=700x317 on=G04
2026-12-02 11:25:02 UTC  CROP  P27 P27_c02.jpg scan_box=1423,2401,1767,2497 size=700x195 on=G04
2026-12-02 11:25:03 UTC  CROP  P28 P28_c02.jpg scan_box=1315,2567,1555,2629 size=700x181 on=G05
2026-12-02 11:38:07 UTC  READINGS  places=26 letters=47 seen_sha256=1b15eeb44a1c7c97f1475fcfad7441fcfd8bdd9a498a82ca527cc36374ce2f38
2026-12-02 11:39:21 UTC  CROP  P34 P34_c02.jpg scan_box=1635,2169,2209,2313 size=700x176 on=G04
2026-12-02 11:39:21 UTC  CROP  X01 X01_c01.jpg scan_box=738,2285,1158,2560 size=700x458 on=G04
2026-12-02 11:39:22 UTC  CROP  P31 P31_c02.jpg scan_box=1738,2732,1849,2815 size=700x523 on=G05
2026-12-02 11:42:06 UTC  APPLY  places=26 changed=15 page_sha256=b7b0fe66a6b9d5e2a2d89ae2c83190776b5396904faa631ad79f46c3b5b16444 answers_sha256=67b0ed8e619fd45768b9911aa4e9ad7079e8a20b596745a88153ac8d795df809 unknown_commands=0
2026-12-02 11:42:06 UTC  DONE  all conditions hold
2026-12-02 12:13:11 UTC  APPLY  places=26 changed=15 page_sha256=53d4bcd636cfe1ed4b8153e22ea6d322e61ae6fe2eca4d6b38ab534383020180 answers_sha256=67b0ed8e619fd45768b9911aa4e9ad7079e8a20b596745a88153ac8d795df809 unknown_commands=0
2026-12-02 12:13:11 UTC  DONE  all conditions hold
2026-12-02 12:14:41 UTC  APPLY  places=26 changed=15 page_sha256=53d4bcd636cfe1ed4b8153e22ea6d322e61ae6fe2eca4d6b38ab534383020180 answers_sha256=9a2fac036fb94463e46aedaaae31c87dcc9efb2078d7716e031e69f56da507f5 unknown_commands=0
2026-12-02 12:14:41 UTC  DONE  all conditions hold
2026-12-02 12:15:36 UTC  DONE  all conditions hold
```
