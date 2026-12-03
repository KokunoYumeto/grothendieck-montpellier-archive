# How the run worked: Q157x1_40_157-1_202

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_40_157-1_202

Page: cote 157-1, scan 202. Written by tools/done.py from out/progress.log, 2026-12-03 16:47:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:22:39 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=23
2026-12-03 16:23:19 UTC  CROP  P01 P01_c01.jpg scan_box=1095,48,1372,133 size=700x215
2026-12-03 16:23:19 UTC  CROP  P03 P03_c01.jpg scan_box=1070,207,1312,296 size=700x257
2026-12-03 16:23:20 UTC  CROP  P04 P04_c01.jpg scan_box=1214,284,1408,378 size=700x339
2026-12-03 16:23:20 UTC  CROP  P04 P04_c02.jpg scan_box=1346,284,1568,378 size=700x296
2026-12-03 16:23:20 UTC  CROP  P05 P05_c01.jpg scan_box=412,426,558,524 size=700x470
2026-12-03 16:23:20 UTC  CROP  P08 P08_c01.jpg scan_box=1399,543,1619,655 size=700x356
2026-12-03 16:23:20 UTC  CROP  P11 P11_c01.jpg scan_box=1469,691,1650,757 size=700x255
2026-12-03 16:23:20 UTC  CROP  P15 P15_c01.jpg scan_box=928,1284,1194,1380 size=700x253
2026-12-03 16:23:21 UTC  CROP  P23 P23_c01.jpg scan_box=324,2264,733,2345 size=700x139
2026-12-03 16:23:21 UTC  CROP  X01 X01_c01.jpg scan_box=412,1206,629,1306 size=700x323 on=G03
2026-12-03 16:24:24 UTC  READINGS  places=8 letters=8 seen_sha256=3711eb3f5a92df1f6abd3da84652ec6acd9bd7664dfd46390387ada278852cb4
2026-12-03 16:25:58 UTC  CROP  P23 P23_c02.jpg scan_box=332,2300,410,2345 size=700x404
2026-12-03 16:25:58 UTC  CROP  P01 P01_c02.jpg scan_box=1112,52,1207,117 size=700x479
2026-12-03 16:27:20 UTC  APPLY  places=8 changed=7 page_sha256=e39586b4f5258c10504978b5c83adacfd9829d53dae3ec3b010dc7bbea9b483b answers_sha256=308b36c2823c1f26972165e2bdb1a2b8c1abcab528b167fe1c124c645207e20b unknown_commands=0
2026-12-03 16:27:20 UTC  DONE  all conditions hold
2026-12-03 16:47:21 UTC  APPLY  places=8 changed=7 page_sha256=88e48a60117415734ef439c894531591667600d2cb222ddb4b8375a33be9eed3 answers_sha256=3e67165856efa1b51fb6599da51313c21c851605868a42ca8362e1b9f7d3e160 unknown_commands=0
2026-12-03 16:47:22 UTC  DONE  all conditions hold
2026-12-03 16:47:49 UTC  DONE  all conditions hold
```
