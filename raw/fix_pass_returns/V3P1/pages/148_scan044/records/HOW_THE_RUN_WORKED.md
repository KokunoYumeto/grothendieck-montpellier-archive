# How the run worked: V3P1_148_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run V3P1_148_044

Page: cote 148, scan 44. Written by tools/done.py from out/progress.log, 2026-12-01 17:28:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:03:51 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=13
2026-12-01 17:04:45 UTC  CROP  P01 P01_c01.jpg scan_box=685,431,865,552 size=700x471
2026-12-01 17:04:45 UTC  CROP  P01 P01_c02.jpg scan_box=976,429,1127,547 size=700x547
2026-12-01 17:04:46 UTC  CROP  P03 P03_c01.jpg scan_box=669,923,877,1043 size=700x404
2026-12-01 17:04:46 UTC  CROP  P02 P02_c01.jpg scan_box=330,734,501,821 size=700x356
2026-12-01 17:04:47 UTC  CROP  P04 P04_c01.jpg scan_box=249,1063,366,1139 size=700x455
2026-12-01 17:04:47 UTC  CROP  P06 P06_c01.jpg scan_box=807,1133,921,1205 size=700x442
2026-12-01 17:04:48 UTC  CROP  P07 P07_c01.jpg scan_box=941,1127,1076,1203 size=700x394
2026-12-01 17:04:48 UTC  CROP  P08 P08_c01.jpg scan_box=649,1609,844,1748 size=700x499
2026-12-01 17:04:48 UTC  CROP  P08 P08_c02.jpg scan_box=827,1605,1172,1718 size=700x229
2026-12-01 17:04:49 UTC  CROP  P10 P10_c01.jpg scan_box=1229,1699,1549,1808 size=700x238
2026-12-01 17:04:49 UTC  CROP  P11 P11_c01.jpg scan_box=608,1991,902,2109 size=700x281
2026-12-01 17:04:50 UTC  CROP  P11 P11_c02.jpg scan_box=1079,1976,1357,2105 size=700x325
2026-12-01 17:04:50 UTC  CROP  P13 P13_c01.jpg scan_box=995,2084,1638,2210 size=700x137
2026-12-01 17:04:50 UTC  CROP  P14 P14_c01.jpg scan_box=1218,87,1669,470 size=700x594 on=page.jpg
2026-12-01 17:04:51 UTC  CROP  P14 P14_c02.jpg scan_box=1214,418,1673,808 size=700x595 on=page.jpg
2026-12-01 17:04:51 UTC  CROP  P15 P15_c01.jpg scan_box=17,1664,286,1962 size=632x700
2026-12-01 17:05:06 UTC  CROP  P04 P04_c02.jpg scan_box=171,250,307,334 size=700x432 on=page.jpg
2026-12-01 17:05:07 UTC  CROP  P14 P14_c03.jpg scan_box=1218,242,1669,625 size=700x594 on=page.jpg
2026-12-01 17:05:07 UTC  CROP  P08 P08_c03.jpg scan_box=318,1293,932,1425 size=700x150 on=page.jpg
2026-12-01 17:05:07 UTC  CROP  P08 P08_c04.jpg scan_box=912,1297,1609,1429 size=700x133 on=page.jpg
2026-12-01 17:05:08 UTC  CROP  P06 P06_c02.jpg scan_box=373,1606,521,1676 size=700x331 on=G04
2026-12-01 17:05:08 UTC  CROP  P04 P04_c03.jpg scan_box=199,95,948,215 size=700x112 on=page.jpg
2026-12-01 17:05:57 UTC  CROP  P14 P14_c04.jpg scan_box=1338,621,1601,772 size=700x402 on=page.jpg
2026-12-01 17:06:24 UTC  READINGS  places=10 letters=16 seen_sha256=e3135e34c093a6d93158fc5faa6f3441801ff01e5add726515483735dd4c6736
2026-12-01 17:08:18 UTC  APPLY  places=10 changed=8 page_sha256=3dd7ac60c310ecb7650c4395762209a42b8ff40771feda72a79645cc79ef0eb4 answers_sha256=966a79ed182e39b9eb028e6a210877fd4cb65568b3264d1900a39bf017ac6cdc unknown_commands=0
2026-12-01 17:08:22 UTC  DONE  all conditions hold
2026-12-01 17:28:24 UTC  DONE  all conditions hold
```
