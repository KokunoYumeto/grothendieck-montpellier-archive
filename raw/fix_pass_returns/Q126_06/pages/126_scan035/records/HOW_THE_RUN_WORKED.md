# How the run worked: Q126_06_126_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_06_126_035

Page: cote 126, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |

| decided by | places |
|---|---|
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:58:13 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=9
2026-12-02 11:58:56 UTC  CROP  P01 P01_c01.jpg scan_box=251,181,390,257 size=700x383
2026-12-02 11:58:56 UTC  CROP  P06 P06_c01.jpg scan_box=1075,497,1299,580 size=700x259
2026-12-02 11:58:56 UTC  CROP  P07 P07_c01.jpg scan_box=1446,478,1558,560 size=700x512
2026-12-02 11:58:57 UTC  CROP  P09 P09_c01.jpg scan_box=1187,701,1447,814 size=700x304
2026-12-02 11:58:57 UTC  CROP  X01 X01_c01.jpg scan_box=1191,701,1305,783 size=700x504 on=G01
2026-12-02 11:59:24 UTC  READINGS  places=4 letters=8 seen_sha256=2d433652d95ef41a730f355fb9dd8dc3e9a2cf70840d476d938128f2c72ad705
2026-12-02 12:01:21 UTC  APPLY  places=4 changed=3 page_sha256=5074d8132d456484cd58aaae8246074e71165da7dd3ac60db09e9a094f1a798e answers_sha256=2bcd439ca743daee6b2cf5f4af56c026321aed841cb409e2b73fb4732253bc2c unknown_commands=0
2026-12-02 12:01:21 UTC  DONE  all conditions hold
2026-12-02 12:06:02 UTC  DONE  all conditions hold
```
