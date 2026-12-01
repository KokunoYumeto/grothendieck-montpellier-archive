# How the run worked: FIXS17_34_151

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_151

Page: cote 34, scan 151. Written by tools/done.py from out/progress.log, 2026-12-01 15:14:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:12:38 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=7
2026-12-01 15:13:05 UTC  CROP  P01 P01_c01.jpg scan_box=62,29,217,92 size=700x285
2026-12-01 15:13:05 UTC  CROP  P01 P01_c02.jpg scan_box=255,56,465,136 size=700x267
2026-12-01 15:13:05 UTC  CROP  P01 P01_c03.jpg scan_box=349,17,711,75 size=700x112
2026-12-01 15:13:05 UTC  CROP  P07 P07_c01.jpg scan_box=302,238,439,324 size=700x439
2026-12-01 15:13:05 UTC  CROP  P10 P10_c01.jpg scan_box=846,518,1007,603 size=700x370
2026-12-01 15:13:05 UTC  CROP  P19 P19_c01.jpg scan_box=1338,1420,1671,1574 size=700x324
2026-12-01 15:13:05 UTC  CROP  P21 P21_c01.jpg scan_box=288,1734,772,1802 size=700x98
2026-12-01 15:13:05 UTC  CROP  P23 P23_c01.jpg scan_box=1265,1739,1542,1842 size=700x260
2026-12-01 15:13:05 UTC  CROP  P29 P29_c01.jpg scan_box=1499,2078,1654,2150 size=700x325
2026-12-01 15:13:21 UTC  READINGS  places=7 letters=12 seen_sha256=a236179270af511e4262cb9e419c333b9b599bb6d86dbb5ffc43a250e7f95c21
2026-12-01 15:13:38 UTC  CROP  P23 P23_c02.jpg scan_box=293,1904,512,1984 size=700x256
2026-12-01 15:14:10 UTC  APPLY  places=7 changed=4 page_sha256=6c86c5a121e69224a08edd45c21595972da603a9ee7adb8fd619ad41272edfb9 answers_sha256=5a7e7c8d96986ca98aad38cc70367cac66342a6a2950ef317520c023cfdf8e24 unknown_commands=0
2026-12-01 15:14:15 UTC  DONE  all conditions hold
```
