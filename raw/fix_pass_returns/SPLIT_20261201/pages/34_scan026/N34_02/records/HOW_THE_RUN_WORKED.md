# How the run worked: N34_02_34_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_02_34_026

Page: cote 34, scan 26. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:44:56 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=10
2026-12-01 17:45:43 UTC  CROP  P02 P02_c01.jpg scan_box=317,633,478,727 size=700x409
2026-12-01 17:45:43 UTC  CROP  P02 P02_c02.jpg scan_box=573,633,925,705 size=700x143
2026-12-01 17:45:44 UTC  CROP  P02 P02_c03.jpg scan_box=963,623,1568,704 size=700x94
2026-12-01 17:45:44 UTC  CROP  P07 P07_c01.jpg scan_box=1397,1326,1656,1469 size=700x386
2026-12-01 17:45:45 UTC  CROP  P07 P07_c02.jpg scan_box=58,1488,313,1579 size=700x250
2026-12-01 17:45:45 UTC  CROP  P09 P09_c01.jpg scan_box=335,1495,524,1596 size=700x374
2026-12-01 17:45:45 UTC  CROP  P09 P09_c02.jpg scan_box=534,1487,935,1588 size=700x176
2026-12-01 17:45:46 UTC  CROP  P10 P10_c01.jpg scan_box=971,1491,1304,1574 size=700x174
2026-12-01 17:45:46 UTC  CROP  P17 P17_c01.jpg scan_box=890,1840,979,1904 size=700x503
2026-12-01 17:45:46 UTC  CROP  P20 P20_c01.jpg scan_box=1058,1991,1234,2068 size=700x306
2026-12-01 17:45:47 UTC  CROP  P21 P21_c01.jpg scan_box=947,2059,1182,2127 size=700x203
2026-12-01 17:45:47 UTC  CROP  P22 P22_c01.jpg scan_box=99,1567,363,1734 size=700x443 on=G02
2026-12-01 17:46:21 UTC  READINGS  places=8 letters=16 seen_sha256=a8700deb6032559d1bff60ddf0c15a5f59ccf34275c93dc6e8566937dfd8624a
2026-12-01 17:46:55 UTC  CROP  P22 P22_c02.jpg scan_box=219,1495,310,1575 size=700x615 on=G02
2026-12-01 17:47:50 UTC  APPLY  places=8 changed=1 page_sha256=2ecdd7610dc552dc8556ae58692e1a389b2f1ecd82c5fc3b945a4ec18e2b1bbd answers_sha256=61d2dd22e1736759c29f222a92183d8560a4fcd50590a79a17c87b5e24355cde unknown_commands=0
2026-12-01 17:47:50 UTC  DONE  all conditions hold
2026-12-01 18:05:25 UTC  DONE  all conditions hold
```
