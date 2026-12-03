# How the run worked: Q157x2_83_157-2_415

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_83_157-2_415

Page: cote 157-2, scan 415. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:46 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=17
2026-12-03 15:28:46 UTC  CROP  P01 P01_c01.jpg scan_box=1193,76,1392,183 size=700x376
2026-12-03 15:28:47 UTC  CROP  P01 P01_c02.jpg scan_box=1384,114,1457,184 size=700x671
2026-12-03 15:28:47 UTC  CROP  P02 P02_c01.jpg scan_box=458,211,539,281 size=700x605
2026-12-03 15:28:47 UTC  CROP  P04 P04_c01.jpg scan_box=666,390,957,485 size=700x229
2026-12-03 15:28:47 UTC  CROP  P05 P05_c01.jpg scan_box=798,559,956,656 size=700x430
2026-12-03 15:28:48 UTC  CROP  P06 P06_c01.jpg scan_box=518,808,740,914 size=700x334
2026-12-03 15:28:48 UTC  CROP  P07 P07_c01.jpg scan_box=1318,886,1505,1002 size=700x434
2026-12-03 15:28:48 UTC  CROP  P11 P11_c01.jpg scan_box=276,1639,435,1728 size=700x392
2026-12-03 15:28:48 UTC  CROP  P12 P12_c01.jpg scan_box=489,1617,571,1708 size=631x700
2026-12-03 15:28:49 UTC  CROP  P14 P14_c01.jpg scan_box=1071,1788,1193,1843 size=700x316
2026-12-03 15:28:49 UTC  CROP  P17 P17_c01.jpg scan_box=805,2099,953,2223 size=700x586
2026-12-03 15:28:49 UTC  CROP  P17 P17_c02.jpg scan_box=604,2156,836,2273 size=700x353
2026-12-03 15:28:49 UTC  CROP  P18 P18_c01.jpg scan_box=19,15,435,530 size=565x700 on=page.jpg
2026-12-03 15:30:33 UTC  CROP  P05 P05_c02.jpg scan_box=949,556,1118,688 size=700x547
2026-12-03 15:30:34 UTC  CROP  P17 P17_c03.jpg scan_box=967,2113,1261,2245 size=700x314
2026-12-03 15:30:52 UTC  CROP  P18 P18_c02.jpg scan_box=37,240,126,334 size=663x700
2026-12-03 15:31:35 UTC  READINGS  places=11 letters=11 seen_sha256=f9da1b101c38ad3d7f93d4ba4d1bdb43e5388e66cffa0b0dcc4856c1116a77db
2026-12-03 15:33:39 UTC  APPLY  places=11 changed=7 page_sha256=2aa5667e32e6acab1f1bf39cb87151c169cffef90502d1fa78a16cb5ba71b63b answers_sha256=33c5c6fa81cf263930a9d39ed41c7a746477eda7bc897d7517b3ac66a28ec414 unknown_commands=0
2026-12-03 15:33:39 UTC  DONE  all conditions hold
```
