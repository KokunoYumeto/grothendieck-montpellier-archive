# How the run worked: Q157x1_50_157-1_254

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_50_157-1_254

Page: cote 157-1, scan 254. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:54:45 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=19
2026-12-03 15:55:34 UTC  CROP  P01 P01_c01.jpg scan_box=432,151,714,275 size=700x308
2026-12-03 15:55:35 UTC  CROP  P01 P01_c02.jpg scan_box=865,146,1074,270 size=700x415
2026-12-03 15:55:35 UTC  CROP  P01 P01_c03.jpg scan_box=1408,156,1575,273 size=700x490
2026-12-03 15:55:35 UTC  CROP  P04 P04_c01.jpg scan_box=1097,654,1286,790 size=700x504
2026-12-03 15:55:35 UTC  CROP  P04 P04_c02.jpg scan_box=1414,640,1600,787 size=700x553
2026-12-03 15:55:36 UTC  CROP  P06 P06_c01.jpg scan_box=250,989,399,1072 size=700x390
2026-12-03 15:55:36 UTC  CROP  P08 P08_c01.jpg scan_box=736,1473,887,1563 size=700x417
2026-12-03 15:55:36 UTC  CROP  P08 P08_c02.jpg scan_box=872,1443,1257,1554 size=700x202
2026-12-03 15:55:36 UTC  CROP  P09 P09_c01.jpg scan_box=244,1817,399,1903 size=700x388
2026-12-03 15:55:36 UTC  CROP  P11 P11_c01.jpg scan_box=813,1744,1050,1833 size=700x263
2026-12-03 15:55:37 UTC  CROP  P12 P12_c01.jpg scan_box=1392,1726,1493,1805 size=700x548
2026-12-03 15:55:37 UTC  CROP  P13 P13_c01.jpg scan_box=652,1858,779,1947 size=700x491
2026-12-03 15:55:37 UTC  CROP  P14 P14_c01.jpg scan_box=868,1844,935,1922 size=601x700
2026-12-03 15:55:38 UTC  CROP  P19 P19_c01.jpg scan_box=1455,2176,1672,2296 size=700x387
2026-12-03 15:56:48 UTC  READINGS  places=10 letters=10 seen_sha256=366e828b14ff1aa2289d172f9a811a00220274cf6725e1fe7a0c3d9454ac5c53
2026-12-03 15:57:27 UTC  CROP  P04 P04_c03.jpg scan_box=250,744,336,815 size=700x578
2026-12-03 15:59:10 UTC  APPLY  places=10 changed=8 page_sha256=3e967634dc01796cb910489b55044c30a45dd7c0f1f61858759e73a96f3c5e4a answers_sha256=d40e1bead179875ded1ca8a97ea13738ad3278c716200c03c13ee2a2e43848a7 unknown_commands=0
2026-12-03 15:59:10 UTC  DONE  all conditions hold
```
