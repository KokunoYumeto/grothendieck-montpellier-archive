# How the run worked: N34_20_34_206

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_20_34_206

Page: cote 34, scan 206. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 3 |

| decided by | places |
|---|---|
| SENSE | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:51:11 UTC  PLACES  places=3 pictures=2 his=0 placed_by_map=5
2026-12-01 17:51:31 UTC  CROP  P07 P07_c01.jpg scan_box=620,508,676,557 size=700x612
2026-12-01 17:51:31 UTC  CROP  P07 P07_c02.jpg scan_box=736,515,918,582 size=700x258
2026-12-01 17:51:31 UTC  CROP  P07 P07_c03.jpg scan_box=1049,514,1129,582 size=700x595
2026-12-01 17:51:32 UTC  CROP  P16 P16_c01.jpg scan_box=988,905,1160,966 size=700x248
2026-12-01 17:51:32 UTC  CROP  P16 P16_c02.jpg scan_box=1172,890,1320,979 size=700x421
2026-12-01 17:51:32 UTC  CROP  P17 P17_c01.jpg scan_box=328,983,403,1033 size=700x467
2026-12-01 17:52:03 UTC  READINGS  places=3 letters=3 seen_sha256=283d5dba39a57081c0f2792fec70a3c876e210b68f73a6ac3746541de2b78285
2026-12-01 17:52:20 UTC  CROP  P16 P16_c03.jpg scan_box=1171,853,1275,975 size=597x700
2026-12-01 17:52:41 UTC  APPLY  places=3 changed=3 page_sha256=35df954e6382bf4db2357c4fb277265b121147fc5a9cfcc0a009fec6422900b4 answers_sha256=7116dd8b41c87b671734e3e8d3d47aef869ab7004f793a62bdd9567987aff567 unknown_commands=0
2026-12-01 17:52:41 UTC  DONE  all conditions hold
2026-12-01 18:08:58 UTC  DONE  all conditions hold
```
