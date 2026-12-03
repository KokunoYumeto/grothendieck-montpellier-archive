# How the run worked: Q157x2_86_157-2_432

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_86_157-2_432

Page: cote 157-2, scan 432. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:14:40 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=12
2026-12-03 17:15:22 UTC  CROP  P04 P04_c01.jpg scan_box=500,360,826,482 size=700x262
2026-12-03 17:15:22 UTC  CROP  P04 P04_c02.jpg scan_box=839,345,1138,476 size=700x307
2026-12-03 17:15:22 UTC  CROP  P04 P04_c03.jpg scan_box=1170,322,1478,452 size=700x295
2026-12-03 17:15:22 UTC  CROP  P05 P05_c01.jpg scan_box=711,505,779,611 size=449x700
2026-12-03 17:15:23 UTC  CROP  P09 P09_c01.jpg scan_box=1256,551,1481,666 size=700x358
2026-12-03 17:15:23 UTC  CROP  P12 P12_c01.jpg scan_box=996,949,1159,1040 size=700x391
2026-12-03 17:16:33 UTC  READINGS  places=4 letters=4 seen_sha256=f26171e06cfe9271d80124a8b7299b8788090b853d2deed70d6cee2341068d7f
2026-12-03 17:17:36 UTC  CROP  P04 P04_c04.jpg scan_box=846,347,893,447 size=329x700
2026-12-03 17:19:31 UTC  APPLY  places=4 changed=3 page_sha256=77ccfa5fde8765ee44d5bb3651a61d7190f7bbaa5de52eb503e3068583364b54 answers_sha256=11ab3d94b466191b4efa8ebadf7b9321496b030b559659a671abbc997a3c30fb unknown_commands=0
2026-12-03 17:19:31 UTC  DONE  all conditions hold
2026-12-03 17:19:56 UTC  DONE  all conditions hold
```
