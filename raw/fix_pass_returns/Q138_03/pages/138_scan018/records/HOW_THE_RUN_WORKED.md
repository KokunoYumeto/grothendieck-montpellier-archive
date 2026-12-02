# How the run worked: Q138_03_138_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_03_138_018

Page: cote 138, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 13:35:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:12:01 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=6
2026-12-02 13:12:23 UTC  CROP  P02 P02_c01.jpg scan_box=1213,231,1394,293 size=700x240
2026-12-02 13:12:24 UTC  CROP  P03 P03_c01.jpg scan_box=1504,274,1724,339 size=700x207
2026-12-02 13:12:24 UTC  CROP  P04 P04_c01.jpg scan_box=1332,324,1424,381 size=700x434
2026-12-02 13:12:24 UTC  CROP  P05 P05_c01.jpg scan_box=1145,441,1379,518 size=700x230
2026-12-02 13:12:24 UTC  CROP  P06 P06_c01.jpg scan_box=1450,505,1736,580 size=700x184
2026-12-02 13:13:28 UTC  READINGS  places=5 letters=9 seen_sha256=fc362e41c87b6e2501ca65891aa436bb2f3af126c78417091e82e1ebdbcb6ebc
2026-12-02 13:14:54 UTC  APPLY  places=5 changed=2 page_sha256=1e45d075c90c05e79d1337bd66d3d59036edb2f2b33da82e3bb1a35a836606ea answers_sha256=e0aeba2c24b7cc34c9538f420dcb2687b02f999356d0854de36ff89068ad0c14 unknown_commands=0
2026-12-02 13:14:54 UTC  DONE  all conditions hold
2026-12-02 13:35:49 UTC  DONE  all conditions hold
```
