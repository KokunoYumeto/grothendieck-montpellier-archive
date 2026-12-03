# How the run worked: Q157x1_10_157-1_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_10_157-1_051

Page: cote 157-1, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:25:41 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=14
2026-12-03 16:26:59 UTC  CROP  P01 P01_c01.jpg scan_box=218,107,358,193 size=700x430
2026-12-03 16:26:59 UTC  CROP  P04 P04_c01.jpg scan_box=235,205,533,294 size=700x209
2026-12-03 16:26:59 UTC  CROP  P06 P06_c01.jpg scan_box=577,590,659,717 size=452x700
2026-12-03 16:26:59 UTC  CROP  P06 P06_c02.jpg scan_box=1191,557,1331,661 size=700x520
2026-12-03 16:26:59 UTC  CROP  P08 P08_c01.jpg scan_box=1131,1242,1254,1341 size=700x563
2026-12-03 16:27:00 UTC  CROP  P09 P09_c01.jpg scan_box=1309,1252,1403,1335 size=700x618
2026-12-03 16:27:00 UTC  CROP  P11 P11_c01.jpg scan_box=953,1788,1102,1865 size=700x362
2026-12-03 16:27:00 UTC  CROP  X01 X01_c01.jpg scan_box=675,2137,861,2231 size=700x354 on=G04
2026-12-03 16:27:00 UTC  CROP  P10 P10_c01.jpg scan_box=588,1612,695,1721 size=687x700 on=G03
2026-12-03 16:27:54 UTC  READINGS  places=6 letters=6 seen_sha256=137c7f8a7aab8bd67ed2790a6341b1e8c0f127d891ac0cd3a7037939f74828f6
2026-12-03 16:30:26 UTC  APPLY  places=6 changed=6 page_sha256=2a534d42318ae57f8b0974e191e36060b2b7941d81cb40916344804c82819f5f answers_sha256=207ef75af0785152ccebdd4ef0dc1328585ef5e6967c3ce7d7a46a28f2c2913f unknown_commands=0
2026-12-03 16:30:27 UTC  DONE  all conditions hold
2026-12-03 16:31:01 UTC  DONE  all conditions hold
2026-12-03 16:31:33 UTC  DONE  all conditions hold
```
