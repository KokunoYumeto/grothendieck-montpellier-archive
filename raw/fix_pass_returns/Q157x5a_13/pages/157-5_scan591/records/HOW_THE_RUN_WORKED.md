# How the run worked: Q157x5a_13_157-5_591

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_13_157-5_591

Page: cote 157-5, scan 591. Written by tools/done.py from out/progress.log, 2026-12-03 16:15:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 2 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:14:10 UTC  PLACES  places=1 pictures=2 his=0 placed_by_map=2
2026-12-03 16:14:28 UTC  CROP  P01 P01_c01.jpg scan_box=1188,51,1363,182 size=700x524 on=page.jpg
2026-12-03 16:14:28 UTC  CROP  P02 P02_c01.jpg scan_box=1337,74,1489,159 size=700x391 on=page.jpg
2026-12-03 16:14:36 UTC  READINGS  places=1 letters=1 seen_sha256=a97b8d14c1239ed9c22911acb98d78908ba594cd5de69a701a4b0c5e823a6ca4
2026-12-03 16:15:00 UTC  APPLY  places=1 changed=1 page_sha256=bccbd195b1b478ae40c5c9c9c4074d1e86b148f908cdfa3adc7f6fe951d95ae9 answers_sha256=c8ad76f9dde71fc8ff3ec54787d8cb2ce59f406f50563529282bff188f060723 unknown_commands=0
2026-12-03 16:15:00 UTC  DONE  all conditions hold
```
