# How the run worked: P78_01_78_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_01_78_002

Page: cote 78, scan 2. Written by tools/done.py from out/progress.log, 2026-12-01 18:33:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:31:49 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-01 18:32:22 UTC  CROP  P01 P01_c01.jpg scan_box=1319,127,1404,207 size=700x659
2026-12-01 18:32:23 UTC  CROP  P02 P02_c01.jpg scan_box=807,118,981,233 size=700x463
2026-12-01 18:32:23 UTC  CROP  P02 P02_c02.jpg scan_box=194,2375,300,2486 size=668x700
2026-12-01 18:32:36 UTC  READINGS  places=2 letters=3 seen_sha256=0acfe756916c7c27835402131e9c6301f7dea56415d7a0e7138ee81c7884c020
2026-12-01 18:32:50 UTC  CROP  P02 P02_c03.jpg scan_box=883,139,956,199 size=700x575
2026-12-01 18:33:12 UTC  APPLY  places=2 changed=1 page_sha256=964118b569f8fb49c6ba342272239c523b87b938c3579b282cfe8e8745625f7c answers_sha256=b5e0d1f1a4ce3b890a529c8df740d7c20f5814186820fb73cb6330b8e0533543 unknown_commands=0
2026-12-01 18:33:12 UTC  DONE  all conditions hold
```
