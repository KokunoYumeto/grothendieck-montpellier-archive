# How the run worked: Q157x3_70_157-3_352

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_70_157-3_352

Page: cote 157-3, scan 352. Written by tools/done.py from out/progress.log, 2026-12-03 20:15:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:14:07 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=17
2026-12-03 20:14:16 UTC  CROP  P01 P01_c01.jpg scan_box=237,72,519,171 size=700x246
2026-12-03 20:14:16 UTC  CROP  P02 P02_c01.jpg scan_box=530,77,720,154 size=700x284
2026-12-03 20:14:16 UTC  CROP  P07 P07_c01.jpg scan_box=1406,380,1533,464 size=700x463 on=G01
2026-12-03 20:14:16 UTC  CROP  P08 P08_c01.jpg scan_box=1465,477,1567,560 size=700x570
2026-12-03 20:14:16 UTC  CROP  P11 P11_c01.jpg scan_box=1234,600,1336,693 size=700x638
2026-12-03 20:14:16 UTC  CROP  P12 P12_c01.jpg scan_box=1031,788,1303,894 size=700x273
2026-12-03 20:14:16 UTC  CROP  P14 P14_c01.jpg scan_box=404,1138,780,1379 size=700x449
2026-12-03 20:14:16 UTC  CROP  P14 P14_c02.jpg scan_box=739,1133,1215,1378 size=700x360
2026-12-03 20:14:16 UTC  CROP  P17 P17_c01.jpg scan_box=1213,1867,1403,2016 size=700x549
2026-12-03 20:14:17 UTC  CROP  X01 X01_c01.jpg scan_box=262,1025,530,1140 size=700x300 on=G03
2026-12-03 20:14:30 UTC  READINGS  places=8 letters=8 seen_sha256=881bf56337d1fed86e233a3f149e9ab9338e6eb447fd6105f1fa5efdd34d0fe1
2026-12-03 20:14:49 UTC  CROP-REFUSED  P14 used=10 cap=10
2026-12-03 20:15:22 UTC  APPLY  places=8 changed=5 page_sha256=0a7a01137bb967e8ce8a02946e88273bd1b79de94cdb27df42fe255a3d26e19e answers_sha256=b0c828431a4c8d9a4ff57d44f7f254964520cec02e1f1b13da626fc1f05d36bb unknown_commands=0
2026-12-03 20:15:22 UTC  DONE  all conditions hold
2026-12-03 20:15:28 UTC  DONE  all conditions hold
```
