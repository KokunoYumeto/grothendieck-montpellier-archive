# How the run worked: Q134x2_09_134-2_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_09_134-2_120

Page: cote 134-2, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 08:20:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 4 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:08:33 UTC  PLACES  places=4 pictures=6 his=0 placed_by_map=13
2026-12-03 08:09:10 UTC  CROP  P02 P02_c01.jpg scan_box=1127,862,1254,912 size=700x276
2026-12-03 08:09:10 UTC  CROP  P05 P05_c01.jpg scan_box=826,1258,889,1314 size=700x622
2026-12-03 08:09:10 UTC  CROP  P07 P07_c01.jpg scan_box=842,1328,905,1382 size=700x600
2026-12-03 08:09:10 UTC  CROP  P08 P08_c01.jpg scan_box=1428,1327,1490,1385 size=700x655
2026-12-03 08:09:49 UTC  READINGS  places=4 letters=8 seen_sha256=8c28718afdd448958500a6d39d292156ac1228675afc3f1e330ce86f6cc2d7f9
2026-12-03 08:10:14 UTC  CROP  X01 X01_c01.jpg scan_box=376,435,612,512 size=700x228 on=page.jpg
2026-12-03 08:10:14 UTC  CROP  X02 X02_c01.jpg scan_box=1092,435,1312,512 size=700x245 on=page.jpg
2026-12-03 08:10:51 UTC  APPLY  places=4 changed=3 page_sha256=98290820064e3e5e4de3ad718383e868d8338cdc5149028be44d1a828d26b33c answers_sha256=a64ad131a5908ac29e2e60cd1299ae3225617f86b490d9a622ab18cea3106c97 unknown_commands=0
2026-12-03 08:10:51 UTC  DONE  all conditions hold
2026-12-03 08:20:12 UTC  DONE  all conditions hold
```
