# How the run worked: FIXB01_70_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB01_70_011

Page: cote 70, scan 11. Written by tools/done.py from out/progress.log, 2026-12-01 11:36:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:23:44 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=0
2026-12-01 11:24:09 UTC  CROP  P01 P01_c01.jpg scan_box=222,150,460,230 size=700x235
2026-12-01 11:24:09 UTC  CROP  P02 P02_c01.jpg scan_box=203,232,369,326 size=700x396
2026-12-01 11:24:10 UTC  CROP  P03 P03_c01.jpg scan_box=194,330,523,393 size=700x134
2026-12-01 11:24:10 UTC  CROP  P04 P04_c01.jpg scan_box=550,307,1628,415 size=700x70 on=page.jpg
2026-12-01 11:24:11 UTC  CROP  P04 P04_c02.jpg scan_box=546,402,1656,503 size=700x64 on=page.jpg
2026-12-01 11:24:11 UTC  CROP  P04 P04_c03.jpg scan_box=550,494,1660,622 size=700x81 on=page.jpg
2026-12-01 11:24:12 UTC  CROP  P04 P04_c04.jpg scan_box=1372,638,1676,734 size=700x221 on=page.jpg
2026-12-01 11:24:22 UTC  CROP  P03 P03_c02.jpg scan_box=183,315,531,419 size=700x209 on=page.jpg
2026-12-01 11:24:23 UTC  CROP  P04 P04_c05.jpg scan_box=1133,498,1512,614 size=700x214 on=page.jpg
2026-12-01 11:24:23 UTC  CROP  P04 P04_c06.jpg scan_box=1484,387,1676,499 size=700x408 on=page.jpg
2026-12-01 11:24:24 UTC  CROP  P05 P05_c01.jpg scan_box=560,738,767,816 size=700x264
2026-12-01 11:24:24 UTC  CROP  P06 P06_c01.jpg scan_box=852,737,1117,833 size=700x254
2026-12-01 11:24:25 UTC  CROP  P07 P07_c01.jpg scan_box=462,801,1457,1133 size=700x234 on=page.jpg
2026-12-01 11:24:25 UTC  CROP  P08 P08_c01.jpg scan_box=933,1339,1236,1434 size=700x219
2026-12-01 11:24:35 UTC  CROP  P07 P07_c02.jpg scan_box=502,945,1065,1065 size=700x149 on=page.jpg
2026-12-01 11:24:36 UTC  CROP  P07 P07_c03.jpg scan_box=762,1033,1397,1117 size=700x93 on=page.jpg
2026-12-01 11:24:36 UTC  CROP  P09 P09_c01.jpg scan_box=399,1444,998,1572 size=700x150 on=page.jpg
2026-12-01 11:24:37 UTC  CROP  P09 P09_c02.jpg scan_box=929,1432,1608,1568 size=700x140 on=page.jpg
2026-12-01 11:24:37 UTC  CROP  P09 P09_c03.jpg scan_box=379,1544,822,1648 size=700x164 on=page.jpg
2026-12-01 11:24:38 UTC  CROP  P09 P09_c04.jpg scan_box=554,1615,1197,1819 size=700x222 on=page.jpg
2026-12-01 11:24:38 UTC  CROP  P09 P09_c05.jpg scan_box=1141,1691,1672,1799 size=700x142 on=page.jpg
2026-12-01 11:24:48 UTC  CROP  P09 P09_c06.jpg scan_box=546,1815,1417,1947 size=700x106 on=page.jpg
2026-12-01 11:24:48 UTC  CROP  P09 P09_c07.jpg scan_box=865,1444,1153,1564 size=700x292 on=page.jpg
2026-12-01 11:24:49 UTC  CROP  P09 P09_c08.jpg scan_box=1157,1707,1544,1791 size=700x152 on=page.jpg
2026-12-01 11:24:49 UTC  CROP  P10 P10_c01.jpg scan_box=235,1967,1050,2067 size=700x86 on=page.jpg
2026-12-01 11:24:50 UTC  CROP  P10 P10_c02.jpg scan_box=415,2050,1465,2214 size=700x109 on=page.jpg
2026-12-01 11:24:50 UTC  CROP  P10 P10_c03.jpg scan_box=466,2202,818,2306 size=700x207 on=page.jpg
2026-12-01 11:24:51 UTC  CROP  P04 P04_c07.jpg scan_box=574,510,902,610 size=700x213 on=page.jpg
2026-12-01 11:24:51 UTC  CROP  P07 P07_c04.jpg scan_box=989,1001,1173,1109 size=700x411 on=page.jpg
2026-12-01 11:25:11 UTC  CROP  P09 P09_c09.jpg scan_box=690,1444,898,1576 size=700x444 on=page.jpg
2026-12-01 11:25:37 UTC  READINGS  places=10 letters=18 seen_sha256=b7bf81dc6b890b3c2eb6927ea1e209cb2a530692927f803db843ed868ce79c1a
2026-12-01 11:26:44 UTC  APPLY  places=10 changed=5 page_sha256=fda77a430fad38fa93c845545958ba9cde6f95068d2454879c0a59b76fc2535c answers_sha256=0321a718fc3977667919f2a97dbcb704f1b853736a14faba734979bab926fd8b unknown_commands=0
2026-12-01 11:27:06 UTC  DONE  all conditions hold
2026-12-01 11:36:39 UTC  DONE  all conditions hold
```
