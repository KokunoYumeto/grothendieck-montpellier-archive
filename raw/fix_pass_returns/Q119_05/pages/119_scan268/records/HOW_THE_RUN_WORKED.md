# How the run worked: Q119_05_119_268

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_05_119_268

Page: cote 119, scan 268. Written by tools/done.py from out/progress.log, 2026-12-03 08:20:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 5 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| changed, without a close-up | 5 |

Changed without a close-up: P02 (none (G01 x1.00)), P04 (none (G03 x1.00)), P09 (none (G04 x1.00)), P11 (none (G05 x1.00)), P12 (none (G05 x1.00)).

## The log

```
2026-12-03 08:16:43 UTC  PLACES  places=6 pictures=7 his=0 placed_by_map=17
2026-12-03 08:18:53 UTC  CROP  P01 P01_c01.jpg scan_box=336,433,398,475 size=700x474
2026-12-03 08:18:53 UTC  CROP  P06 P06_c01.jpg scan_box=765,878,1043,929 size=700x128
2026-12-03 08:18:53 UTC  CROP  P10 P10_c01.jpg scan_box=813,1258,887,1301 size=700x407
2026-12-03 08:18:53 UTC  CROP  P13 P13_c01.jpg scan_box=454,1406,582,1458 size=700x284
2026-12-03 08:18:54 UTC  CROP  X80 X80_c01.jpg scan_box=1311,530,1395,583 size=700x442 on=page.jpg
2026-12-03 08:19:16 UTC  READINGS  places=6 letters=11 seen_sha256=50ff94fc03b82af8b4178c857276fb4d064e3119f24b8101bf97b02386d371e5
2026-12-03 08:20:44 UTC  APPLY  places=6 changed=6 page_sha256=ee9f500eb78ff16b8d8456438a6022a978732388763d048648a6dd20eef6cfcb answers_sha256=a7f7b84c43465ad83eedc637ef402f1943411d83fb177b98c1ccd6688885208c unknown_commands=0
2026-12-03 08:20:44 UTC  DONE  all conditions hold
```
