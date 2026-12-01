# How the run worked: FIXA60_83_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_025

Page: cote 83, scan 25. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:23:02 UTC  PLACES  places=2 pictures=1 his=0 placed_by_map=1
2026-12-01 15:23:28 UTC  CROP  P01 P01_c01.jpg scan_box=1096,31,1617,167 size=700x183
2026-12-01 15:23:28 UTC  CROP  P01 P01_c02.jpg scan_box=540,335,1099,442 size=700x134
2026-12-01 15:23:28 UTC  CROP  P01 P01_c03.jpg scan_box=985,459,1292,611 size=700x347
2026-12-01 15:23:28 UTC  CROP  P01 P01_c04.jpg scan_box=742,662,1479,813 size=700x143
2026-12-01 15:23:28 UTC  CROP  P01 P01_c05.jpg scan_box=667,981,1292,1344 size=700x407
2026-12-01 15:23:41 UTC  CROP  P02 P02_c01.jpg scan_box=1438,144,1654,264 size=700x389 on=G01
2026-12-01 15:23:43 UTC  READINGS  places=2 letters=3 seen_sha256=7edea29ad3f9717a133bc388dd62ac8df2035a00cff4934ad636161cd36183e3
2026-12-01 15:24:27 UTC  APPLY  places=2 changed=2 page_sha256=3d37ef4e52e7853e51ef2f2d766746822501f16861f423ffc259f0985f8786c2 answers_sha256=4c5048d26d55765d29a60d12bb2f7b179658e54d16ac176605ccbcc275dc77fd unknown_commands=0
2026-12-01 15:24:28 UTC  DONE  all conditions hold
2026-12-01 15:41:11 UTC  DONE  all conditions hold
2026-12-01 15:43:19 UTC  DONE  all conditions hold
```
