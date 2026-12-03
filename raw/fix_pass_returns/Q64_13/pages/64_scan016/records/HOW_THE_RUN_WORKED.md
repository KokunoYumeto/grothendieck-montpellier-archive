# How the run worked: Q64_13_64_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_13_64_016

Page: cote 64, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:38:43 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=29
2026-12-03 14:40:14 UTC  CROP  P01 P01_c01.jpg scan_box=1256,135,1343,208 size=700x587
2026-12-03 14:40:14 UTC  CROP  P04 P04_c01.jpg scan_box=608,411,762,511 size=700x455
2026-12-03 14:40:14 UTC  CROP  P04 P04_c02.jpg scan_box=761,411,1194,509 size=700x158
2026-12-03 14:40:15 UTC  CROP  P05 P05_c01.jpg scan_box=298,529,430,595 size=700x350
2026-12-03 14:40:15 UTC  CROP  P06 P06_c01.jpg scan_box=324,575,670,667 size=700x186
2026-12-03 14:40:15 UTC  CROP  P06 P06_c02.jpg scan_box=670,572,1010,649 size=700x159
2026-12-03 14:40:15 UTC  CROP  P11 P11_c01.jpg scan_box=501,1199,646,1269 size=700x338
2026-12-03 14:40:15 UTC  CROP  P15 P15_c01.jpg scan_box=265,1486,371,1575 size=700x588
2026-12-03 14:40:15 UTC  CROP  P16 P16_c01.jpg scan_box=1360,1409,1551,1525 size=700x425
2026-12-03 14:40:16 UTC  CROP  P17 P17_c01.jpg scan_box=536,1569,845,1640 size=700x161
2026-12-03 14:40:16 UTC  CROP  P18 P18_c01.jpg scan_box=962,1541,1084,1592 size=700x293
2026-12-03 14:40:16 UTC  CROP  P19 P19_c01.jpg scan_box=1520,1540,1641,1589 size=700x283
2026-12-03 14:40:16 UTC  CROP  P20 P20_c01.jpg scan_box=980,1571,1590,1703 size=700x151
2026-12-03 14:40:16 UTC  CROP  P25 P25_c01.jpg scan_box=399,2005,722,2114 size=700x236
2026-12-03 14:40:16 UTC  CROP  P26 P26_c01.jpg scan_box=982,1965,1280,2047 size=700x193 on=G05
2026-12-03 14:40:17 UTC  CROP  P27 P27_c01.jpg scan_box=538,2126,905,2226 size=700x191
2026-12-03 14:40:17 UTC  CROP  P27 P27_c02.jpg scan_box=1108,2100,1465,2187 size=700x171
2026-12-03 14:40:17 UTC  CROP  P28 P28_c01.jpg scan_box=677,2230,777,2296 size=700x462
2026-12-03 14:40:17 UTC  CROP  P29 P29_c01.jpg scan_box=1028,2175,1256,2245 size=700x215
2026-12-03 14:42:09 UTC  CROP  P20 P20_c02.jpg scan_box=983,1549,1537,1620 size=700x90
2026-12-03 14:42:10 UTC  CROP  P14 P14_c01.jpg scan_box=1377,1216,1585,1374 size=700x532 on=G03
2026-12-03 14:42:10 UTC  CROP  P21 P21_c01.jpg scan_box=900,1700,1132,1777 size=700x232 on=G04
2026-12-03 14:43:01 UTC  READINGS  places=18 letters=35 seen_sha256=f007eb948ce11bde404439f59635b5487a62ace12945cf22d1fdf55f4ca53aec
2026-12-03 14:44:24 UTC  CROP  X01 X01_c01.jpg scan_box=634,723,867,841 size=700x355 on=G02
2026-12-03 14:44:24 UTC  CROP  X02 X02_c01.jpg scan_box=815,730,1089,856 size=700x322 on=G02
2026-12-03 14:44:25 UTC  CROP  X03 X03_c01.jpg scan_box=802,740,1077,863 size=700x313 on=G02
2026-12-03 14:44:25 UTC  CROP  X04 X04_c01.jpg scan_box=274,1209,384,1284 size=700x477 on=G03
2026-12-03 14:44:25 UTC  CROP  X05 X05_c01.jpg scan_box=936,1810,1225,1895 size=700x206 on=G04
2026-12-03 14:44:25 UTC  CROP  X06 X06_c01.jpg scan_box=279,1965,371,2036 size=700x540 on=G05
2026-12-03 14:47:08 UTC  APPLY  places=18 changed=15 page_sha256=f0993fa6bbf9e2478e7d3beb3516213d9d124222a1d0a92d8999e2b502ceb7c4 answers_sha256=21e8651e6c7bc39cf5725d0cbb3825ed4d72a62b0833702819282451fe54fbdc unknown_commands=0
2026-12-03 14:47:08 UTC  DONE  all conditions hold
2026-12-03 14:50:17 UTC  DONE  all conditions hold
```
