# How the run worked: Q91_06_91_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_06_91_043

Page: cote 91, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 08:49:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:46:16 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=15
2026-12-03 08:47:06 UTC  CROP  P01 P01_c01.jpg scan_box=316,44,434,143 size=700x587
2026-12-03 08:47:06 UTC  CROP  P02 P02_c01.jpg scan_box=1053,58,1411,153 size=700x186
2026-12-03 08:47:06 UTC  CROP  P03 P03_c01.jpg scan_box=852,236,1232,323 size=700x160
2026-12-03 08:47:07 UTC  CROP  P03 P03_c02.jpg scan_box=1257,246,1490,336 size=700x270
2026-12-03 08:47:07 UTC  CROP  P04 P04_c01.jpg scan_box=584,321,845,398 size=700x207
2026-12-03 08:47:07 UTC  CROP  P08 P08_c01.jpg scan_box=761,429,1006,505 size=700x217
2026-12-03 08:47:07 UTC  CROP  P09 P09_c01.jpg scan_box=755,488,953,578 size=700x318
2026-12-03 08:47:07 UTC  CROP  P12 P12_c01.jpg scan_box=1044,624,1375,721 size=700x205
2026-12-03 08:47:07 UTC  CROP  X01 X01_c01.jpg scan_box=378,855,569,952 size=700x355 on=G02
2026-12-03 08:47:56 UTC  READINGS  places=7 letters=13 seen_sha256=fa0bb14c7d46339b7e05d3607e6dd3fa3e3e6c6d808636a16225039318e09a6f
2026-12-03 08:49:28 UTC  APPLY  places=7 changed=6 page_sha256=224dbc560c1172f86127967af987f006a4e86632888695da073d93449a27d82a answers_sha256=6b05459b594dc327a9c1ae9273a3ca8d989aae41bf75d3886f26dca01d8bfdef unknown_commands=0
2026-12-03 08:49:28 UTC  DONE  all conditions hold
```
