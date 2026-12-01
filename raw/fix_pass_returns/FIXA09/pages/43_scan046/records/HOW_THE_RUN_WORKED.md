# How the run worked: FIXA09_43_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA09_43_046

Page: cote 43, scan 46. Written by tools/done.py from out/progress.log, 2026-12-01 10:44:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:16:54 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=0
2026-12-01 10:17:22 UTC  CROP  P01 P01_c01.jpg scan_box=286,26,420,141 size=700x601 on=page
2026-12-01 10:17:22 UTC  CROP  P01 P01_c02.jpg scan_box=419,34,588,168 size=700x555 on=page
2026-12-01 10:17:22 UTC  CROP  P01 P01_c03.jpg scan_box=572,30,725,168 size=700x631 on=page
2026-12-01 10:17:22 UTC  CROP  P02 P02_c01.jpg scan_box=297,181,432,273 size=700x477
2026-12-01 10:17:22 UTC  CROP  P02 P02_c02.jpg scan_box=453,187,552,293 size=654x700
2026-12-01 10:17:22 UTC  CROP  P02 P02_c03.jpg scan_box=571,179,741,274 size=700x391
2026-12-01 10:17:35 UTC  READINGS  places=2 letters=4 seen_sha256=d0f1bab54ec25cde9c435ddeb55d1525576d6fb31e371811b971c1df6f1f96d5
2026-12-01 10:17:50 UTC  APPLY  places=2 changed=2 page_sha256=f8dee43b85347243e5060cf2705a30c6afae75707aac0611c4427ca2cfa5098c answers_sha256=4ca0fab45f86be69fa442d91d0da20d1096df0249f7292bb48c017740e39d262 unknown_commands=0
2026-12-01 10:17:52 UTC  DONE  all conditions hold
2026-12-01 10:44:09 UTC  DONE  all conditions hold
```
