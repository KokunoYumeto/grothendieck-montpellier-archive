# How the run worked: Q157x1_09_157-1_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_09_157-1_046

Page: cote 157-1, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 20:35:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:30:57 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=9
2026-12-03 20:31:33 UTC  CROP  P06 P06_c01.jpg scan_box=709,361,845,420 size=700x304
2026-12-03 20:31:33 UTC  CROP  P09 P09_c01.jpg scan_box=1346,645,1603,748 size=700x281
2026-12-03 20:31:34 UTC  CROP  P09 P09_c02.jpg scan_box=739,899,1376,1046 size=700x162
2026-12-03 20:31:34 UTC  CROP  P09 P09_c03.jpg scan_box=964,1653,1613,1916 size=700x284
2026-12-03 20:32:06 UTC  READINGS  places=2 letters=2 seen_sha256=05a3d52208a788b2563cdf40ca334a7e95bafb1242af8f219fc00932c16d967e
2026-12-03 20:35:00 UTC  APPLY  places=2 changed=1 page_sha256=f77f4c861a6a04c49482adb173b538c9342dc4ffe894b5909aaa4b863c486ce9 answers_sha256=b808e65aba3122e70d93db6b02ff361f72ca35c8e835ed6fbd1caeff701e0e1d unknown_commands=0
2026-12-03 20:35:00 UTC  DONE  all conditions hold
2026-12-03 20:35:21 UTC  DONE  all conditions hold
```
