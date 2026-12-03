# How the run worked: Q14_06_14_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_06_14_074

Page: cote 14, scan 74. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:25:12 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=12
2026-12-03 08:26:21 UTC  CROP  P03 P03_c01.jpg scan_box=891,102,989,171 size=700x493
2026-12-03 08:26:21 UTC  CROP  P06 P06_c01.jpg scan_box=448,310,550,402 size=700x631
2026-12-03 08:26:21 UTC  CROP  P06 P06_c02.jpg scan_box=683,270,764,387 size=485x700
2026-12-03 08:26:22 UTC  CROP  P06 P06_c03.jpg scan_box=749,245,961,313 size=700x225
2026-12-03 08:26:22 UTC  CROP  P07 P07_c01.jpg scan_box=1344,482,1671,569 size=700x186
2026-12-03 08:26:22 UTC  CROP  P08 P08_c01.jpg scan_box=1585,554,1674,653 size=629x700
2026-12-03 08:26:22 UTC  CROP  P09 P09_c01.jpg scan_box=462,681,665,790 size=700x376
2026-12-03 08:26:22 UTC  CROP  P09 P09_c02.jpg scan_box=1182,672,1432,781 size=700x305
2026-12-03 08:26:22 UTC  CROP  P10 P10_c01.jpg scan_box=305,887,462,976 size=700x397
2026-12-03 08:26:22 UTC  CROP  P12 P12_c01.jpg scan_box=650,1071,972,1139 size=700x148
2026-12-03 08:28:03 UTC  READINGS  places=7 letters=14 seen_sha256=66e9bf17d4839c61c2a0d442d37780e2e90a707447d26eb83b81f5782a5feea8
2026-12-03 08:29:56 UTC  APPLY  places=7 changed=2 page_sha256=03f3c703c3e364189e9b2d9e5dafcf7f995efe644cce36eed1a43d1311ddd2d8 answers_sha256=30e1566800f452fbc6f3b50383a645cd487d2f7ab6825b09a2f360bd6f27367e unknown_commands=0
2026-12-03 08:29:56 UTC  DONE  all conditions hold
2026-12-03 08:51:27 UTC  DONE  all conditions hold
```
