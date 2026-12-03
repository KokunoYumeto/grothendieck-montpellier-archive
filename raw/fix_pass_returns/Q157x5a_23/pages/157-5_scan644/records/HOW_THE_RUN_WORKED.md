# How the run worked: Q157x5a_23_157-5_644

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_23_157-5_644

Page: cote 157-5, scan 644. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:44:46 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-03 18:45:34 UTC  CROP  P01 P01_c01.jpg scan_box=1175,66,1373,166 size=700x354
2026-12-03 18:45:34 UTC  CROP  P02 P02_c01.jpg scan_box=346,846,548,923 size=700x267
2026-12-03 18:45:34 UTC  CROP  P04 P04_c01.jpg scan_box=459,1243,780,1330 size=700x190
2026-12-03 18:45:34 UTC  CROP  P05 P05_c01.jpg scan_box=902,1220,998,1286 size=700x481
2026-12-03 18:45:35 UTC  CROP  P06 P06_c01.jpg scan_box=1294,1368,1577,1456 size=700x218
2026-12-03 18:45:35 UTC  CROP  P07 P07_c01.jpg scan_box=1077,1521,1221,1600 size=700x384
2026-12-03 18:45:35 UTC  CROP  P08 P08_c01.jpg scan_box=1168,1551,1656,1638 size=700x125
2026-12-03 18:45:35 UTC  CROP  P10 P10_c01.jpg scan_box=1442,1967,1531,2052 size=700x669
2026-12-03 18:46:38 UTC  READINGS  places=8 letters=8 seen_sha256=39c5b5a775ab136c4543831b1022f191c70faab176050ff3ce9c3e3c217ea12a
2026-12-03 18:47:27 UTC  CROP  P08 P08_c02.jpg scan_box=1226,1558,1328,1632 size=700x508
2026-12-03 18:47:27 UTC  CROP  X01 X01_c01.jpg scan_box=574,267,1093,379 size=700x151 on=page.jpg
2026-12-03 18:49:56 UTC  APPLY  places=8 changed=7 page_sha256=590bc9ba38de6b2dc50bb3cc5fc0370ec58e0d40aa128507279e98247c6ec518 answers_sha256=d2de96844d7f6a6efc417b9ca280211c81c590320defdd21b8cb3b80660b87e6 unknown_commands=0
2026-12-03 18:49:56 UTC  DONE  all conditions hold
2026-12-03 18:50:24 UTC  DONE  all conditions hold
```
