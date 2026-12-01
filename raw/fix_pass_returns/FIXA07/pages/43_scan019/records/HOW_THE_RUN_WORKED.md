# How the run worked: FIXA07_43_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA07_43_019

Page: cote 43, scan 19. Written by tools/done.py from out/progress.log, 2026-12-01 10:58:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:19:08 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=0
2026-12-01 10:19:26 UTC  CROP  P01 P01_c01.jpg scan_box=304,76,587,198 size=700x302 on=page.jpg
2026-12-01 10:19:27 UTC  CROP  P01 P01_c02.jpg scan_box=1059,606,1254,701 size=700x341 on=page.jpg
2026-12-01 10:19:28 UTC  CROP  P01 P01_c03.jpg scan_box=1368,609,1586,705 size=700x308 on=page.jpg
2026-12-01 10:19:29 UTC  CROP  P02 P02_c01.jpg scan_box=362,457,610,530 size=700x206 on=page.jpg
2026-12-01 10:19:30 UTC  CROP  P03 P03_c01.jpg scan_box=373,499,709,572 size=700x152 on=page.jpg
2026-12-01 10:19:31 UTC  CROP  P05 P05_c01.jpg scan_box=412,614,658,672 size=700x165
2026-12-01 10:19:32 UTC  CROP  P06 P06_c01.jpg scan_box=430,674,896,719 size=700x68
2026-12-01 10:19:50 UTC  CROP  P07 P07_c01.jpg scan_box=362,1075,515,1182 size=700x490 on=page.jpg
2026-12-01 10:19:51 UTC  CROP  P07 P07_c02.jpg scan_box=190,1166,652,1315 size=700x226 on=page.jpg
2026-12-01 10:19:52 UTC  CROP  P07 P07_c03.jpg scan_box=171,1311,610,1456 size=700x231 on=page.jpg
2026-12-01 10:19:53 UTC  CROP  P07 P07_c04.jpg scan_box=598,1307,923,1453 size=700x314 on=page.jpg
2026-12-01 10:19:54 UTC  CROP  P08 P08_c01.jpg scan_box=541,1463,846,1590 size=700x291 on=page.jpg
2026-12-01 10:19:55 UTC  CROP  P08 P08_c02.jpg scan_box=1136,1444,1662,1578 size=700x178 on=page.jpg
2026-12-01 10:19:56 UTC  CROP  P09 P09_c01.jpg scan_box=1315,1524,1662,1708 size=700x371 on=page.jpg
2026-12-01 10:20:05 UTC  CROP  P10 P10_c01.jpg scan_box=671,1738,828,1845 size=700x477
2026-12-01 10:20:06 UTC  CROP  P09 P09_c02.jpg scan_box=522,1611,941,1723 size=700x187
2026-12-01 10:20:07 UTC  CROP  P04 P04_c01.jpg scan_box=476,564,671,612 size=700x172
2026-12-01 10:20:08 UTC  CROP  P01 P01_c04.jpg scan_box=453,320,570,412 size=700x550 on=G01
2026-12-01 10:20:33 UTC  READINGS  places=10 letters=20 seen_sha256=8ea078b621b192fcf467fc09e601542d91a954d7bfa1b38973bf52ad2c209356
2026-12-01 10:20:46 UTC  CROP  P08 P08_c03.jpg scan_box=812,1476,1011,1570 size=700x331
2026-12-01 10:20:47 UTC  CROP  P08 P08_c04.jpg scan_box=1157,1484,1360,1578 size=700x324
2026-12-01 10:20:48 UTC  CROP  P04 P04_c02.jpg scan_box=471,564,641,615 size=700x210
2026-12-01 10:21:04 UTC  CROP  P10 P10_c02.jpg scan_box=633,1929,898,2008 size=700x209
2026-12-01 10:21:34 UTC  APPLY  places=10 changed=9 page_sha256=7e64a20f94b0483e50abdfd24003be88325c71de6237ee3a45a3f1ce0739c3dd answers_sha256=33d43887346bfd27ef43cfd951b0bb336c19c69eec2870d7f90598c0f2a60635 unknown_commands=0
2026-12-01 10:21:48 UTC  DONE  all conditions hold
2026-12-01 10:56:56 UTC  DONE  all conditions hold
2026-12-01 10:58:15 UTC  DONE  all conditions hold
```
