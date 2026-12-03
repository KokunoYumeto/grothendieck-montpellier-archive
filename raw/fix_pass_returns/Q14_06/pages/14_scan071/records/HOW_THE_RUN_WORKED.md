# How the run worked: Q14_06_14_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_06_14_071

Page: cote 14, scan 71. Written by tools/done.py from out/progress.log, 2026-12-03 08:17:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:14:01 UTC  PLACES  places=5 pictures=1 his=0 placed_by_map=8
2026-12-03 08:14:33 UTC  CROP  P02 P02_c01.jpg scan_box=962,301,1140,373 size=700x283
2026-12-03 08:14:33 UTC  CROP  P03 P03_c01.jpg scan_box=1416,284,1574,361 size=700x341
2026-12-03 08:14:33 UTC  CROP  P04 P04_c01.jpg scan_box=227,376,517,465 size=700x215
2026-12-03 08:14:34 UTC  CROP  P06 P06_c01.jpg scan_box=325,553,517,640 size=700x317
2026-12-03 08:14:34 UTC  CROP  P08 P08_c01.jpg scan_box=1145,627,1246,732 size=673x700
2026-12-03 08:15:45 UTC  READINGS  places=5 letters=9 seen_sha256=2dfd71d1f0b8c6c7958cd9d2249307fb54a319d53dfbcbbc3e6f3765a2e682fb
2026-12-03 08:17:24 UTC  APPLY  places=5 changed=2 page_sha256=90fbc522d9b8ecd932edf8aec4aaee7c35f04f409ceaf9a81be855cca5a9aebd answers_sha256=4acf260862b18d095a54e7d65c5513ed867de1a3fd40fcd5bce0195ee1943361 unknown_commands=0
2026-12-03 08:17:24 UTC  DONE  all conditions hold
```
