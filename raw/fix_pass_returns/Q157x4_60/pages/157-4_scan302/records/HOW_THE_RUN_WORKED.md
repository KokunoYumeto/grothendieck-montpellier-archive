# How the run worked: Q157x4_60_157-4_302

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_60_157-4_302

Page: cote 157-4, scan 302. Written by tools/done.py from out/progress.log, 2026-12-03 17:33:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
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
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:14:35 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 17:15:46 UTC  CROP  P01 P01_c01.jpg scan_box=379,61,705,182 size=700x260
2026-12-03 17:15:46 UTC  CROP  P02 P02_c01.jpg scan_box=575,144,803,238 size=700x289
2026-12-03 17:15:46 UTC  CROP  P04 P04_c01.jpg scan_box=267,441,707,550 size=700x173
2026-12-03 17:15:46 UTC  CROP  P05 P05_c01.jpg scan_box=1051,434,1193,526 size=700x454
2026-12-03 17:15:47 UTC  CROP  P06 P06_c01.jpg scan_box=788,537,876,636 size=622x700
2026-12-03 17:15:47 UTC  CROP  P07 P07_c01.jpg scan_box=1372,1018,1627,1135 size=700x321
2026-12-03 17:15:47 UTC  CROP  P10 P10_c01.jpg scan_box=1400,1511,1598,1622 size=700x392
2026-12-03 17:15:47 UTC  CROP  P16 P16_c01.jpg scan_box=606,2141,825,2246 size=700x336
2026-12-03 17:15:47 UTC  CROP  P16 P16_c02.jpg scan_box=619,2235,822,2319 size=700x290
2026-12-03 17:15:48 UTC  CROP  P17 P17_c01.jpg scan_box=231,561,662,1000 size=687x700 on=page.jpg
2026-12-03 17:15:48 UTC  CROP  P17 P17_c02.jpg scan_box=11,872,427,1458 size=497x700 on=page.jpg
2026-12-03 17:17:27 UTC  READINGS  places=9 letters=9 seen_sha256=5a3bce65ec8fc5e46277ed24dde145ef1a81448fbd7c0935d76b81f382ed7a9f
2026-12-03 17:19:42 UTC  CROP  P17 P17_c03.jpg scan_box=450,771,633,957 size=689x700 on=G02
2026-12-03 17:19:42 UTC  CROP  X01 X01_c01.jpg scan_box=641,923,925,1031 size=700x266 on=G03
2026-12-03 17:21:00 UTC  APPLY  places=9 changed=9 page_sha256=1122efb70360974ae0008432dfd2c960ecdd8307bb7f0b5da307e14f04fd086c answers_sha256=86cd0d7f3d9357c7cce728653c3f7150cfea70ca05df91b3ea5e8a8d29aa865d unknown_commands=0
2026-12-03 17:21:01 UTC  DONE  all conditions hold
2026-12-03 17:33:34 UTC  DONE  all conditions hold
```
