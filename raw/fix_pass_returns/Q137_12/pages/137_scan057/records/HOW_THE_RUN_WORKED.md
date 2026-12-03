# How the run worked: Q137_12_137_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_12_137_057

Page: cote 137, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 14:26:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:52 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=2
2026-12-03 14:25:15 UTC  CROP  P01 P01_c01.jpg scan_box=401,126,806,226 size=700x173 on=page.jpg
2026-12-03 14:25:15 UTC  CROP  P01 P01_c02.jpg scan_box=913,100,1155,222 size=700x353 on=page.jpg
2026-12-03 14:25:16 UTC  CROP  P01 P01_c03.jpg scan_box=1099,100,1289,222 size=700x449 on=page.jpg
2026-12-03 14:25:16 UTC  CROP  P02 P02_c01.jpg scan_box=397,207,765,300 size=700x177 on=page.jpg
2026-12-03 14:25:51 UTC  CROP  X01 X01_c01.jpg scan_box=222,51,1129,156 size=700x81 on=page.jpg
2026-12-03 14:25:51 UTC  READINGS  places=2 letters=4 seen_sha256=3acc7e69bb63ab6c80443a27f743a23888506a9ced7fe88322b97b378d3b274d
2026-12-03 14:26:30 UTC  APPLY  places=2 changed=2 page_sha256=63e12c4f51317fa4d0399cdd74cb2d00f9981d39ca4d26cba35da32832b69225 answers_sha256=181c5140d393244aef3a04a40c410f23a7e5fc3f0b6a9ae063ae5c2226114034 unknown_commands=0
2026-12-03 14:26:30 UTC  DONE  all conditions hold
```
