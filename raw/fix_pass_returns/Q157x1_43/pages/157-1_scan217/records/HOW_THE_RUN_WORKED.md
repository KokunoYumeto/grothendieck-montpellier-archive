# How the run worked: Q157x1_43_157-1_217

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_43_157-1_217

Page: cote 157-1, scan 217. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 8 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:28 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=16
2026-12-03 15:53:24 UTC  CROP  P01 P01_c01.jpg scan_box=432,94,664,193 size=700x299
2026-12-03 15:53:24 UTC  CROP  P01 P01_c02.jpg scan_box=749,94,1014,203 size=700x288
2026-12-03 15:53:25 UTC  CROP  P06 P06_c01.jpg scan_box=917,575,1239,664 size=700x193
2026-12-03 15:53:25 UTC  CROP  P06 P06_c02.jpg scan_box=935,670,1234,760 size=700x211
2026-12-03 15:53:25 UTC  CROP  P07 P07_c01.jpg scan_box=764,858,908,1023 size=611x700
2026-12-03 15:53:25 UTC  CROP  P07 P07_c02.jpg scan_box=1232,825,1502,985 size=700x415
2026-12-03 15:53:26 UTC  CROP  P08 P08_c01.jpg scan_box=721,1025,1028,1134 size=700x249
2026-12-03 15:53:26 UTC  CROP  P12 P12_c01.jpg scan_box=1328,1289,1505,1421 size=700x522
2026-12-03 15:53:26 UTC  CROP  P13 P13_c01.jpg scan_box=387,1557,679,1645 size=700x211
2026-12-03 15:53:26 UTC  CROP  P14 P14_c01.jpg scan_box=1052,1669,1387,1792 size=700x257
2026-12-03 15:53:26 UTC  CROP  P14 P14_c02.jpg scan_box=1128,1806,1453,1919 size=700x243
2026-12-03 15:53:26 UTC  CROP  P16 P16_c01.jpg scan_box=476,2254,797,2317 size=700x137
2026-12-03 15:54:38 UTC  READINGS  places=8 letters=8 seen_sha256=7d85d3393c509e25655210f4dbd926c34099bbcbb506063abafb7f1160d1343d
2026-12-03 15:55:41 UTC  CROP  P07 P07_c03.jpg scan_box=532,887,760,992 size=700x322
2026-12-03 15:55:41 UTC  CROP  P08 P08_c02.jpg scan_box=383,1239,755,1325 size=700x162 on=G04
2026-12-03 15:55:41 UTC  CROP  X01 X01_c01.jpg scan_box=1293,285,1477,346 size=700x232 on=G02
2026-12-03 15:55:41 UTC  CROP  X02 X02_c01.jpg scan_box=566,531,813,612 size=700x230 on=G02
2026-12-03 15:56:57 UTC  APPLY  places=8 changed=10 page_sha256=901993956d97234ba349f25dad37505d9382b6c62b03adead29f6a7a176fedcb answers_sha256=9d7905aaa32b3167975e30a63560158f6dcc353ac1acb594ee891e43f679876f unknown_commands=0
2026-12-03 15:56:58 UTC  DONE  all conditions hold
```
