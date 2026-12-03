# How the run worked: Q157x2_23_157-2_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_23_157-2_113

Page: cote 157-2, scan 113. Written by tools/done.py from out/progress.log, 2026-12-03 15:30:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:25:09 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=14
2026-12-03 15:26:10 UTC  CROP  P01 P01_c01.jpg scan_box=205,52,284,136 size=658x700
2026-12-03 15:26:10 UTC  CROP  P02 P02_c01.jpg scan_box=519,211,746,277 size=700x204
2026-12-03 15:26:11 UTC  CROP  P03 P03_c01.jpg scan_box=563,283,785,350 size=700x211
2026-12-03 15:26:11 UTC  CROP  P04 P04_c01.jpg scan_box=379,506,710,618 size=700x237
2026-12-03 15:26:11 UTC  CROP  P05 P05_c01.jpg scan_box=1204,581,1381,668 size=700x344
2026-12-03 15:26:11 UTC  CROP  P08 P08_c01.jpg scan_box=889,1062,982,1145 size=700x625
2026-12-03 15:26:12 UTC  CROP  P10 P10_c01.jpg scan_box=947,1363,1057,1457 size=700x598
2026-12-03 15:26:12 UTC  CROP  P13 P13_c01.jpg scan_box=532,2170,833,2263 size=700x216
2026-12-03 15:26:12 UTC  CROP  P14 P14_c01.jpg scan_box=966,2240,1172,2321 size=700x275
2026-12-03 15:27:23 UTC  READINGS  places=9 letters=9 seen_sha256=4576acc61741acf922da3452f56bcbf4eb2ae223c93722fb39de858f5e11ce7b
2026-12-03 15:30:58 UTC  APPLY  places=9 changed=6 page_sha256=228bb58b5990fd8687b988d398d00ebfbe3d8b407fcb56cbb81c74bfbf0e883c answers_sha256=585b65e2d8e17590c8a18e7750fa9e4f77c1e53cc6c2b485954361d6a4408eec unknown_commands=0
2026-12-03 15:30:58 UTC  DONE  all conditions hold
```
