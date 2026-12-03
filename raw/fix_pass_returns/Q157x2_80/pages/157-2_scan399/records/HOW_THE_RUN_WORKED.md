# How the run worked: Q157x2_80_157-2_399

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_80_157-2_399

Page: cote 157-2, scan 399. Written by tools/done.py from out/progress.log, 2026-12-03 17:07:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:01:19 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=12
2026-12-03 17:02:21 UTC  CROP  P01 P01_c01.jpg scan_box=354,106,463,235 size=591x700
2026-12-03 17:02:22 UTC  CROP  P03 P03_c01.jpg scan_box=591,398,1109,487 size=700x120
2026-12-03 17:02:23 UTC  CROP  P05 P05_c01.jpg scan_box=1324,558,1419,647 size=700x656
2026-12-03 17:02:24 UTC  CROP  P07 P07_c01.jpg scan_box=839,775,1147,857 size=700x186
2026-12-03 17:02:25 UTC  CROP  P08 P08_c01.jpg scan_box=764,1146,882,1242 size=700x569
2026-12-03 17:02:26 UTC  CROP  P08 P08_c02.jpg scan_box=1202,1121,1505,1292 size=700x395
2026-12-03 17:02:26 UTC  CROP  P09 P09_c01.jpg scan_box=1483,1518,1646,1627 size=700x468
2026-12-03 17:02:27 UTC  CROP  P11 P11_c01.jpg scan_box=604,1788,718,1850 size=700x381
2026-12-03 17:02:28 UTC  CROP  P12 P12_c01.jpg scan_box=594,1907,883,2049 size=700x344
2026-12-03 17:02:29 UTC  CROP  P12 P12_c02.jpg scan_box=553,2012,947,2187 size=700x311
2026-12-03 17:03:42 UTC  CROP  P12 P12_c03.jpg scan_box=1155,1879,1316,1990 size=700x483 on=G05
2026-12-03 17:04:39 UTC  READINGS  places=8 letters=8 seen_sha256=85548cb22e00d1581d3f2f11bcd756ff5d9398230e4e449549512d89a4c659a5
2026-12-03 17:07:39 UTC  APPLY  places=8 changed=7 page_sha256=616f179513bcfadb7eaa9e409328d5242b38ef6470514fc4ff662fe765b3ca72 answers_sha256=d8fc935568bb10fd9df499081f90cf88815ff1b6b686515a953f1211224a8d9c unknown_commands=0
2026-12-03 17:07:39 UTC  DONE  all conditions hold
```
