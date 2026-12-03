# How the run worked: Q157x1_49_157-1_246

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_49_157-1_246

Page: cote 157-1, scan 246. Written by tools/done.py from out/progress.log, 2026-12-03 21:12:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 1 |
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
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 21:06:16 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-03 21:07:59 UTC  CROP  P01 P01_c01.jpg scan_box=1298,2034,1496,2347 size=443x700
2026-12-03 21:07:59 UTC  CROP  P01 P01_c02.jpg scan_box=715,1346,1005,1522 size=700x425
2026-12-03 21:08:19 UTC  CROP  P02 P02_c01.jpg scan_box=1528,2240,1636,2348 size=700x700
2026-12-03 21:09:29 UTC  READINGS  places=2 letters=2 seen_sha256=a89110f51e0e1dd3fccc5b86b6723535df1446265f0dc52820cba7f40d40b349
2026-12-03 21:09:42 UTC  CROP  P02 P02_c02.jpg scan_box=11,1680,543,1997 size=700x417 on=G01
2026-12-03 21:12:06 UTC  APPLY-STOPPED  rows P01 and P02 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 21:12:44 UTC  APPLY  places=2 changed=2 page_sha256=c99eb0f5f7ec65ec46f8a5e2be2592255ed839cae57615c3a8dcacbdc4158e73 answers_sha256=9f63d883a1c750a12929261a8bfc02cc8533c1f240b2a3716b643aa850e12aed unknown_commands=0
2026-12-03 21:12:44 UTC  DONE  all conditions hold
```
