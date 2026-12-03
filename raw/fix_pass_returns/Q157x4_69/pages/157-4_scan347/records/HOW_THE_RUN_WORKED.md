# How the run worked: Q157x4_69_157-4_347

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_69_157-4_347

Page: cote 157-4, scan 347. Written by tools/done.py from out/progress.log, 2026-12-03 17:14:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:10:42 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=11
2026-12-03 17:11:36 UTC  CROP  P01 P01_c01.jpg scan_box=972,149,1334,249 size=700x193
2026-12-03 17:11:37 UTC  CROP  P02 P02_c01.jpg scan_box=1037,1296,1217,1362 size=700x257
2026-12-03 17:11:37 UTC  CROP  P03 P03_c01.jpg scan_box=1073,1366,1230,1440 size=700x330
2026-12-03 17:11:37 UTC  CROP  P04 P04_c01.jpg scan_box=592,1485,756,1586 size=700x431
2026-12-03 17:11:37 UTC  CROP  P04 P04_c02.jpg scan_box=750,1474,1024,1672 size=700x506
2026-12-03 17:12:28 UTC  READINGS  places=4 letters=4 seen_sha256=559bfc831469edc4302dfe5c3c899d20e248e3b4b89497a09370d35a83f2ad64
2026-12-03 17:13:12 UTC  CROP  X01 X01_c01.jpg scan_box=611,2123,792,2188 size=700x251 on=G03
2026-12-03 17:14:10 UTC  CROP  X02 X02_c01.jpg scan_box=375,781,1006,901 size=700x133 on=page.jpg
2026-12-03 17:14:52 UTC  APPLY  places=4 changed=6 page_sha256=a55108a9fcdd6601c6b9bbc5613fa703efd7b86ba6bb1b55bbac4b43b4e1ac7a answers_sha256=49c31d2359ac568dce4e2edd777e680539158d6994d7c26278a31aadfc35e048 unknown_commands=0
2026-12-03 17:14:52 UTC  DONE  all conditions hold
```
