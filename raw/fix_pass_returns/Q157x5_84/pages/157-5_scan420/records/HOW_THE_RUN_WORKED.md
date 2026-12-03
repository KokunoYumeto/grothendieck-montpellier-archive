# How the run worked: Q157x5_84_157-5_420

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_84_157-5_420

Page: cote 157-5, scan 420. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:33 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=15
2026-12-03 15:15:20 UTC  CROP  P01 P01_c01.jpg scan_box=927,299,1237,410 size=700x251
2026-12-03 15:15:20 UTC  CROP  P01 P01_c02.jpg scan_box=1206,391,1428,486 size=700x300
2026-12-03 15:15:21 UTC  CROP  P07 P07_c01.jpg scan_box=558,1053,726,1154 size=700x421
2026-12-03 15:15:21 UTC  CROP  P09 P09_c01.jpg scan_box=219,1164,642,1281 size=700x194
2026-12-03 15:15:22 UTC  CROP  P12 P12_c01.jpg scan_box=724,1616,1021,1785 size=700x398
2026-12-03 15:15:22 UTC  CROP  P16 P16_c01.jpg scan_box=15,7,479,487 size=677x700 on=page.jpg
2026-12-03 15:15:50 UTC  CROP  P01 P01_c03.jpg scan_box=186,360,306,429 size=700x402
2026-12-03 15:16:13 UTC  READINGS  places=5 letters=5 seen_sha256=273f5da4839b57636754845695e450abb567b0c5a630f276414bb9ef2fbd347e
2026-12-03 15:19:06 UTC  APPLY  places=5 changed=5 page_sha256=f815d0c8d109d84104a12907893bf3c48bdcf5b5bb6832a150dfd6240a6b125a answers_sha256=bf41c0cdf877472862d06ac89abb77f43063ba749019d678936ff49343888147 unknown_commands=0
2026-12-03 15:19:06 UTC  DONE  all conditions hold
```
