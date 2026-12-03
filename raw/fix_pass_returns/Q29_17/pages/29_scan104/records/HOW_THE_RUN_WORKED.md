# How the run worked: Q29_17_29_104

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_17_29_104

Page: cote 29, scan 104. Written by tools/done.py from out/progress.log, 2026-12-03 14:59:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| open | 1 |

| decided by | places |
|---|---|
| STROKE | 1 |

| confidence | places |
|---|---|
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:54:34 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-03 14:55:26 UTC  CROP  P01 P01_c01.jpg scan_box=1037,38,1224,138 size=700x374
2026-12-03 14:55:26 UTC  CROP  P01 P01_c02.jpg scan_box=638,1753,1010,1878 size=700x235
2026-12-03 14:55:27 UTC  CROP  P01 P01_c03.jpg scan_box=931,1952,1133,2077 size=700x433
2026-12-03 14:56:54 UTC  READINGS  places=1 letters=2 seen_sha256=fc52365bfb4a328f792aaf01e62590d866238ec8656724dbb28d943b721dba95
2026-12-03 14:59:39 UTC  APPLY  places=1 changed=1 page_sha256=8798572fb9836d25cf16e26e82c457c7ca8fef7a9dc209c88acd4eee6000afad answers_sha256=65d25e7218cb1016016374fcd26ac081cbc76c25bccdabd9aaa41c282ae8ad7a unknown_commands=0
2026-12-03 14:59:40 UTC  DONE  all conditions hold
```
