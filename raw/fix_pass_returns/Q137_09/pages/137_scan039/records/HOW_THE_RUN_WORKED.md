# How the run worked: Q137_09_137_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_09_137_039

Page: cote 137, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 19:11:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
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
2026-12-03 19:09:36 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=13
2026-12-03 19:10:07 UTC  CROP  P01 P01_c01.jpg scan_box=973,137,1075,203 size=700x453
2026-12-03 19:10:07 UTC  CROP  P02 P02_c01.jpg scan_box=1181,213,1262,269 size=700x484
2026-12-03 19:10:07 UTC  CROP  P03 P03_c01.jpg scan_box=242,299,919,378 size=700x82
2026-12-03 19:10:07 UTC  CROP  P03 P03_c02.jpg scan_box=922,301,1046,366 size=700x367
2026-12-03 19:10:07 UTC  CROP  P04 P04_c01.jpg scan_box=1050,293,1150,380 size=700x609
2026-12-03 19:10:07 UTC  CROP  P05 P05_c01.jpg scan_box=805,391,1232,474 size=700x136
2026-12-03 19:10:07 UTC  CROP  P06 P06_c01.jpg scan_box=1075,468,1379,584 size=700x267 on=G01
2026-12-03 19:10:08 UTC  CROP  P09 P09_c01.jpg scan_box=259,742,577,844 size=700x225
2026-12-03 19:10:08 UTC  CROP  P11 P11_c01.jpg scan_box=1053,1285,1198,1369 size=700x406
2026-12-03 19:10:08 UTC  CROP  P12 P12_c01.jpg scan_box=240,1487,651,1588 size=700x172
2026-12-03 19:10:08 UTC  CROP  P13 P13_c01.jpg scan_box=767,1479,1210,1576 size=700x153
2026-12-03 19:10:08 UTC  CROP  P10 P10_c01.jpg scan_box=1211,990,1430,1108 size=700x377 on=page.jpg
2026-12-03 19:10:45 UTC  READINGS  places=10 letters=20 seen_sha256=68632728d4c8b5947da3002527127bbbb2ee2b531004302e7aebc1638ec9e465
2026-12-03 19:11:57 UTC  APPLY  places=10 changed=5 page_sha256=88dbc5944eac9b13507f924aba93aaedc4370d74709ecc17303f0b5d90edc4ac answers_sha256=ec3fa49b5c16c34b43ac02e3ba18d838ceb6692c2eb5750e9a18765ca20c6edf unknown_commands=0
2026-12-03 19:11:57 UTC  DONE  all conditions hold
```
