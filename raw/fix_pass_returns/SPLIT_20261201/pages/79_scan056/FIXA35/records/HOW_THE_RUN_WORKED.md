# How the run worked: FIXA35_79_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA35_79_056

Page: cote 79, scan 56. Written by tools/done.py from out/progress.log, 2026-12-01 15:36:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:09:51 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=17
2026-12-01 15:10:09 UTC  CROP  P01 P01_c01.jpg scan_box=1019,61,1123,144 size=700x559
2026-12-01 15:10:09 UTC  CROP  P02 P02_c01.jpg scan_box=687,167,879,249 size=700x299
2026-12-01 15:10:09 UTC  CROP  P03 P03_c01.jpg scan_box=410,274,699,365 size=700x220
2026-12-01 15:10:09 UTC  CROP  P03 P03_c02.jpg scan_box=873,252,1223,348 size=700x192
2026-12-01 15:10:09 UTC  CROP  P04 P04_c01.jpg scan_box=548,502,701,587 size=700x389
2026-12-01 15:10:09 UTC  CROP  P05 P05_c01.jpg scan_box=429,590,746,682 size=700x203
2026-12-01 15:10:09 UTC  CROP  P05 P05_c02.jpg scan_box=995,568,1441,717 size=700x234
2026-12-01 15:10:09 UTC  CROP  P06 P06_c01.jpg scan_box=409,839,579,919 size=700x329
2026-12-01 15:10:10 UTC  CROP  P08 P08_c01.jpg scan_box=571,917,706,1046 size=700x669
2026-12-01 15:10:10 UTC  CROP  P08 P08_c02.jpg scan_box=734,917,1194,1111 size=700x295
2026-12-01 15:10:10 UTC  CROP  P09 P09_c01.jpg scan_box=258,1288,605,1392 size=700x210
2026-12-01 15:10:10 UTC  CROP  P10 P10_c01.jpg scan_box=662,1260,1022,1367 size=700x208
2026-12-01 15:10:10 UTC  CROP  P11 P11_c01.jpg scan_box=945,1292,1329,1395 size=700x188
2026-12-01 15:10:10 UTC  CROP  P11 P11_c02.jpg scan_box=1306,1292,1665,1415 size=700x240
2026-12-01 15:10:10 UTC  CROP  P12 P12_c01.jpg scan_box=1059,1366,1279,1422 size=700x178
2026-12-01 15:10:10 UTC  CROP  P13 P13_c01.jpg scan_box=841,1412,1237,1502 size=700x159
2026-12-01 15:10:10 UTC  CROP  P13 P13_c02.jpg scan_box=1246,1380,1657,1476 size=700x164
2026-12-01 15:10:10 UTC  CROP  P14 P14_c01.jpg scan_box=788,1642,1072,1752 size=700x271
2026-12-01 15:10:10 UTC  CROP  P17 P17_c01.jpg scan_box=687,1875,776,1959 size=700x661
2026-12-01 15:10:10 UTC  CROP  P18 P18_c01.jpg scan_box=400,1977,746,2091 size=700x231
2026-12-01 15:10:10 UTC  CROP  P18 P18_c02.jpg scan_box=776,1949,1020,2038 size=700x255
2026-12-01 15:10:10 UTC  CROP  P18 P18_c03.jpg scan_box=428,2060,620,2148 size=700x321
2026-12-01 15:10:10 UTC  CROP  P19 P19_c01.jpg scan_box=630,2020,902,2128 size=700x278
2026-12-01 15:10:10 UTC  CROP  P19 P19_c02.jpg scan_box=1146,1985,1477,2086 size=700x214
2026-12-01 15:10:10 UTC  CROP  P20 P20_c01.jpg scan_box=704,2253,949,2352 size=700x283
2026-12-01 15:10:10 UTC  CROP  P21 P21_c01.jpg scan_box=25,2017,307,2308 size=678x700
2026-12-01 15:10:24 UTC  CROP  P11 P11_c03.jpg scan_box=964,1283,1637,1384 size=700x105
2026-12-01 15:10:24 UTC  CROP  P05 P05_c03.jpg scan_box=1205,567,1292,643 size=700x611
2026-12-01 15:10:24 UTC  CROP  P21 P21_c02.jpg scan_box=8,1815,231,2119 size=513x700
2026-12-01 15:10:25 UTC  CROP  P10 P10_c02.jpg scan_box=669,1262,839,1348 size=700x354
2026-12-01 15:10:50 UTC  READINGS  places=18 letters=29 seen_sha256=136faa15d7715d5c1a51bf33c3ad1dd23dfad59c6473b7e72fd2c2e3b0a38d84
2026-12-01 15:12:03 UTC  APPLY  places=18 changed=5 page_sha256=a45237c31050f79f5786391edc3fa2b693adf1fdb2b76dcd3f71b1750bb92aa0 answers_sha256=5d42780fe86c16fc7892cf8c6dbe214f3a40f6229771047d21e240b21394c12a unknown_commands=0
2026-12-01 15:12:04 UTC  DONE  all conditions hold
2026-12-01 15:36:59 UTC  DONE  all conditions hold
```
