# How the run worked: Q157x5_93_157-5_465

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_93_157-5_465

Page: cote 157-5, scan 465. Written by tools/done.py from out/progress.log, 2026-12-03 16:58:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:55:11 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=11
2026-12-03 16:56:08 UTC  CROP  P01 P01_c01.jpg scan_box=1167,379,1512,521 size=700x288
2026-12-03 16:56:09 UTC  CROP  P02 P02_c01.jpg scan_box=825,514,1076,629 size=700x321
2026-12-03 16:56:09 UTC  CROP  P07 P07_c01.jpg scan_box=1437,1373,1683,1480 size=700x304
2026-12-03 16:56:09 UTC  CROP  P08 P08_c01.jpg scan_box=1158,1489,1350,1584 size=700x346
2026-12-03 16:56:09 UTC  CROP  P09 P09_c01.jpg scan_box=1502,1472,1659,1561 size=700x397
2026-12-03 16:56:10 UTC  CROP  P11 P11_c01.jpg scan_box=1001,1971,1132,2078 size=700x572
2026-12-03 16:57:14 UTC  READINGS  places=6 letters=6 seen_sha256=532921887763da6b4a8c1677598936c023386e15cc295ce8a1b790c263f7d22b
2026-12-03 16:58:37 UTC  APPLY  places=6 changed=4 page_sha256=4cda37d3fbb195c8c9324e76a78ce8fb3242dd32c98bfadf18dbc3988eb8da6a answers_sha256=7929122cdfd5633a50b2d6ddf1e83eb2d6b3827727916a17684d51bc07670e74 unknown_commands=0
2026-12-03 16:58:37 UTC  DONE  all conditions hold
```
