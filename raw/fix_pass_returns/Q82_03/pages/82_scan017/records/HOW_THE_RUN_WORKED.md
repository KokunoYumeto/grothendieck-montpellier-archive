# How the run worked: Q82_03_82_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_03_82_017

Page: cote 82, scan 17. Written by tools/done.py from out/progress.log, 2026-12-01 19:06:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:58:24 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=19
2026-12-01 18:59:38 UTC  CROP  P01 P01_c01.jpg scan_box=286,130,581,235 size=700x249
2026-12-01 18:59:38 UTC  CROP  P02 P02_c01.jpg scan_box=863,232,1306,346 size=700x180
2026-12-01 18:59:38 UTC  CROP  P03 P03_c01.jpg scan_box=287,327,663,433 size=700x197
2026-12-01 18:59:38 UTC  CROP  P05 P05_c01.jpg scan_box=486,402,625,534 size=700x665
2026-12-01 18:59:38 UTC  CROP  P06 P06_c01.jpg scan_box=294,524,445,621 size=700x450
2026-12-01 18:59:38 UTC  CROP  P09 P09_c01.jpg scan_box=682,940,990,1056 size=700x264
2026-12-01 18:59:38 UTC  CROP  P09 P09_c02.jpg scan_box=1188,933,1331,1035 size=700x499
2026-12-01 18:59:39 UTC  CROP  P09 P09_c03.jpg scan_box=298,1045,995,1244 size=700x200
2026-12-01 19:00:07 UTC  CROP  P12 P12_c01.jpg scan_box=457,1404,889,1526 size=700x198
2026-12-01 19:00:07 UTC  CROP  P13 P13_c01.jpg scan_box=426,1524,644,1638 size=700x366
2026-12-01 19:00:07 UTC  CROP  P13 P13_c02.jpg scan_box=807,1513,919,1616 size=700x644
2026-12-01 19:00:07 UTC  CROP  P15 P15_c01.jpg scan_box=676,1692,961,1793 size=700x248
2026-12-01 19:00:07 UTC  CROP  P16 P16_c01.jpg scan_box=506,1897,865,2007 size=700x214
2026-12-01 19:00:07 UTC  CROP  P18 P18_c01.jpg scan_box=322,2072,793,2213 size=700x210
2026-12-01 19:00:07 UTC  CROP  P19 P19_c01.jpg scan_box=494,2230,1142,2358 size=700x138
2026-12-01 19:00:08 UTC  CROP  P19 P19_c02.jpg scan_box=1341,2229,1684,2379 size=700x306
2026-12-01 19:01:05 UTC  CROP  P17 P17_c01.jpg scan_box=1340,1969,1535,2084 size=700x413
2026-12-01 19:01:56 UTC  READINGS  places=12 letters=23 seen_sha256=237fea43b220f1ca50a6c50b303667d648d2c077c4a4fe69ef282398f11ffa3c
2026-12-01 19:05:40 UTC  APPLY  places=12 changed=7 page_sha256=352e461468f1c172f88c8bc077239f7d89d364b5bb03f3ea407c9b4ef5668f8f answers_sha256=3ed280e6b185cbc246cfd7dd07b0b038d15dbc14a1b3427a544e15c2c29a0945 unknown_commands=0
2026-12-01 19:05:40 UTC  DONE  all conditions hold
2026-12-01 19:06:29 UTC  DONE  all conditions hold
```
