# How the run worked: Q21_03_21_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_03_21_018

Page: cote 21, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 08:28:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:22:39 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=28
2026-12-03 08:24:23 UTC  CROP  P01 P01_c01.jpg scan_box=258,76,379,167 size=700x526
2026-12-03 08:24:23 UTC  CROP  P03 P03_c01.jpg scan_box=290,302,438,371 size=700x326
2026-12-03 08:24:24 UTC  CROP  P04 P04_c01.jpg scan_box=717,261,1077,366 size=700x204
2026-12-03 08:24:24 UTC  CROP  P05 P05_c01.jpg scan_box=891,388,1373,471 size=700x121
2026-12-03 08:24:24 UTC  CROP  P07 P07_c01.jpg scan_box=813,580,921,663 size=700x538
2026-12-03 08:24:24 UTC  CROP  P12 P12_c01.jpg scan_box=859,1049,940,1090 size=700x354
2026-12-03 08:24:24 UTC  CROP  P13 P13_c01.jpg scan_box=903,1076,1271,1140 size=700x122
2026-12-03 08:24:24 UTC  CROP  P16 P16_c01.jpg scan_box=1352,1172,1523,1259 size=700x356
2026-12-03 08:24:24 UTC  CROP  P17 P17_c01.jpg scan_box=396,1287,772,1379 size=700x171
2026-12-03 08:24:24 UTC  CROP  P19 P19_c01.jpg scan_box=1493,1308,1570,1369 size=700x555
2026-12-03 08:24:25 UTC  CROP  P20 P20_c01.jpg scan_box=1440,1269,1685,1461 size=700x549 on=page.jpg
2026-12-03 08:24:25 UTC  CROP  P21 P21_c01.jpg scan_box=392,1475,900,1647 size=700x237
2026-12-03 08:24:25 UTC  CROP  P22 P22_c01.jpg scan_box=898,1648,1284,1743 size=700x172
2026-12-03 08:24:25 UTC  CROP  P24 P24_c01.jpg scan_box=1342,1893,1442,1966 size=700x511
2026-12-03 08:24:25 UTC  CROP  P28 P28_c01.jpg scan_box=1152,2041,1261,2102 size=700x392
2026-12-03 08:24:25 UTC  CROP  P29 P29_c01.jpg scan_box=15,1269,260,1518 size=689x700 on=page.jpg
2026-12-03 08:25:44 UTC  READINGS  places=20 letters=40 seen_sha256=b043f63442715b17452b8ee34f3b1fbac77f835a3f47fa96950a9720b2ad0e82
2026-12-03 08:28:10 UTC  APPLY  places=20 changed=6 page_sha256=0b11f4cead4c186c402eb1f492f32ee887e01a6cb5543d6bd9f8e33b48190751 answers_sha256=6fc436bd88d88fb96451e025d742e5c470fca4af345a215befc0da67fd68a69c unknown_commands=0
2026-12-03 08:28:10 UTC  DONE  all conditions hold
```
