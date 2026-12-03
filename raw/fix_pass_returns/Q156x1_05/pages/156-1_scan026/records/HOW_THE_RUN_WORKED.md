# How the run worked: Q156x1_05_156-1_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_05_156-1_026

Page: cote 156-1, scan 26. Written by tools/done.py from out/progress.log, 2026-12-03 19:58:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:48:39 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=21
2026-12-03 19:50:54 UTC  CROP  P01 P01_c01.jpg scan_box=1018,131,1335,217 size=700x190
2026-12-03 19:50:54 UTC  CROP  P02 P02_c01.jpg scan_box=447,235,853,350 size=700x198
2026-12-03 19:50:55 UTC  CROP  P03 P03_c01.jpg scan_box=880,208,1225,467 size=700x526
2026-12-03 19:50:55 UTC  CROP  P05 P05_c01.jpg scan_box=821,572,1122,755 size=700x426
2026-12-03 19:50:55 UTC  CROP  P05 P05_c02.jpg scan_box=1142,571,1346,710 size=700x477
2026-12-03 19:50:55 UTC  CROP  P06 P06_c01.jpg scan_box=539,715,921,946 size=700x423
2026-12-03 19:50:55 UTC  CROP  P07 P07_c01.jpg scan_box=539,721,923,1022 size=700x549
2026-12-03 19:50:56 UTC  CROP  P09 P09_c01.jpg scan_box=676,928,821,1018 size=700x434
2026-12-03 19:50:56 UTC  CROP  P12 P12_c01.jpg scan_box=584,1280,944,1613 size=700x648
2026-12-03 19:50:56 UTC  CROP  P13 P13_c01.jpg scan_box=691,1279,828,1386 size=700x547
2026-12-03 19:50:56 UTC  CROP  P14 P14_c01.jpg scan_box=686,1506,814,1620 size=700x623
2026-12-03 19:50:56 UTC  CROP  P15 P15_c01.jpg scan_box=300,1588,554,1682 size=700x259
2026-12-03 19:50:56 UTC  CROP  P15 P15_c02.jpg scan_box=630,1590,827,1685 size=700x338
2026-12-03 19:50:57 UTC  CROP  P17 P17_c01.jpg scan_box=256,1890,457,1983 size=700x324
2026-12-03 19:50:57 UTC  CROP  P18 P18_c01.jpg scan_box=824,1856,1026,1948 size=700x319
2026-12-03 19:50:57 UTC  CROP  P22 P22_c01.jpg scan_box=1170,2043,1613,2137 size=700x149
2026-12-03 19:50:57 UTC  CROP  P23 P23_c01.jpg scan_box=985,2144,1138,2234 size=700x412
2026-12-03 19:50:57 UTC  CROP  P25 P25_c01.jpg scan_box=256,2267,754,2347 size=700x112
2026-12-03 19:50:57 UTC  CROP  P29 P29_c01.jpg scan_box=1202,736,1660,1040 size=700x465 on=G02
2026-12-03 19:50:58 UTC  CROP  P29 P29_c02.jpg scan_box=1406,927,1600,1037 size=700x397 on=G02
2026-12-03 19:50:58 UTC  CROP  P30 P30_c01.jpg scan_box=1077,1369,1423,1486 size=700x237 on=G03
2026-12-03 19:50:58 UTC  CROP  P30 P30_c02.jpg scan_box=1108,1457,1674,1601 size=700x178 on=page.jpg
2026-12-03 19:52:47 UTC  READINGS  places=18 letters=36 seen_sha256=7a6e968e442bc1b01772bd1cc3cd990eabd3fb0105073bf2a01e7f70ad6669fc
2026-12-03 19:55:05 UTC  CROP  X01 X01_c01.jpg scan_box=1268,1928,1595,2023 size=700x203 on=G04
2026-12-03 19:57:36 UTC  APPLY  places=18 changed=6 page_sha256=9f87d63ae8f6e317807b42f415a73e9cb30b2ba5fc78f07e273ebf995e72f723 answers_sha256=edcf5c9f6f079c1dab61707a3ea747b7c8c5812481e9fbcd4de67f05c64ea867 unknown_commands=0
2026-12-03 19:57:36 UTC  DONE  all conditions hold
2026-12-03 19:58:28 UTC  DONE  all conditions hold
```
