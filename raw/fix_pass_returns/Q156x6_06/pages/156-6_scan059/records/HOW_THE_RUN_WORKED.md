# How the run worked: Q156x6_06_156-6_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_06_156-6_059

Page: cote 156-6, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 11:51:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:46 UTC  PLACES  places=10 pictures=3 his=2 placed_by_map=12
2026-12-03 11:46:35 UTC  CROP  P01 P01_c01.jpg scan_box=1325,83,1531,210 size=700x432
2026-12-03 11:46:35 UTC  CROP  P02 P02_c01.jpg scan_box=1226,177,1344,282 size=700x623
2026-12-03 11:46:35 UTC  CROP  P04 P04_c01.jpg scan_box=1013,271,1323,412 size=700x318
2026-12-03 11:46:36 UTC  CROP  P06 P06_c01.jpg scan_box=611,446,946,542 size=700x201
2026-12-03 11:46:36 UTC  CROP  P07 P07_c01.jpg scan_box=299,690,516,779 size=700x287 on=G02
2026-12-03 11:46:36 UTC  CROP  P08 P08_c01.jpg scan_box=600,691,686,797 size=568x700
2026-12-03 11:46:36 UTC  CROP  P09 P09_c01.jpg scan_box=306,828,443,913 size=700x434
2026-12-03 11:46:36 UTC  CROP  P10 P10_c01.jpg scan_box=648,847,1013,980 size=700x255
2026-12-03 11:46:37 UTC  CROP  P11 P11_c01.jpg scan_box=942,1213,1315,1298 size=700x160
2026-12-03 11:46:37 UTC  CROP  P12 P12_c01.jpg scan_box=806,1337,886,1436 size=566x700
2026-12-03 11:46:37 UTC  CROP  P12 P12_c02.jpg scan_box=1391,1447,1507,1528 size=700x489
2026-12-03 11:47:17 UTC  CROP  P12 P12_c03.jpg scan_box=998,1479,1119,1558 size=700x457
2026-12-03 11:47:18 UTC  CROP  P12 P12_c04.jpg scan_box=294,1489,583,1614 size=700x303
2026-12-03 11:48:10 UTC  READINGS  places=10 letters=19 seen_sha256=36a1e5a438094a24453b3cb12328ee276ec7d95514471232f0cac4d9d3f409ee
2026-12-03 11:49:07 UTC  CROP  P12 P12_c05.jpg scan_box=286,1368,457,1469 size=700x413
2026-12-03 11:51:09 UTC  APPLY  places=10 changed=5 page_sha256=0868f431e96c6e68976c9df9e653e885f913980ba2121143b8e8a70d50c185a7 answers_sha256=9f85be48b297fe43d975fac7894bb7792478908892e3c0b020e9e52f0540d2f0 unknown_commands=0
2026-12-03 11:51:09 UTC  DONE  all conditions hold
```
