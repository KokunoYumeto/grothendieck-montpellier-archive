# How the run worked: Q157x3_33_157-3_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_33_157-3_162

Page: cote 157-3, scan 162. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |

Changed without a close-up: P06 (none (G02 x0.86)).

## The log

```
2026-12-03 15:20:02 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-03 15:21:15 UTC  CROP  P01 P01_c01.jpg scan_box=868,115,1034,204 size=700x375
2026-12-03 15:21:16 UTC  CROP  P02 P02_c01.jpg scan_box=1267,104,1457,188 size=700x309
2026-12-03 15:21:16 UTC  CROP  P03 P03_c01.jpg scan_box=838,214,1212,322 size=700x202
2026-12-03 15:21:16 UTC  CROP  P04 P04_c01.jpg scan_box=212,578,394,684 size=700x408
2026-12-03 15:21:17 UTC  CROP  P07 P07_c01.jpg scan_box=1093,1422,1259,1499 size=700x325
2026-12-03 15:21:17 UTC  CROP  P08 P08_c01.jpg scan_box=615,1693,780,1767 size=700x314
2026-12-03 15:21:17 UTC  CROP  P09 P09_c01.jpg scan_box=232,1818,588,1915 size=700x191 on=G04
2026-12-03 15:21:17 UTC  CROP  P10 P10_c01.jpg scan_box=468,1917,563,1982 size=700x479
2026-12-03 15:21:18 UTC  CROP  P11 P11_c01.jpg scan_box=1336,1820,1588,1943 size=700x342
2026-12-03 15:21:18 UTC  CROP  P13 P13_c01.jpg scan_box=221,2192,430,2271 size=700x265
2026-12-03 15:21:18 UTC  CROP  P14 P14_c01.jpg scan_box=436,2225,698,2289 size=700x171
2026-12-03 15:21:18 UTC  CROP  P15 P15_c01.jpg scan_box=565,2283,849,2339 size=700x138
2026-12-03 15:21:19 UTC  CROP  P16 P16_c01.jpg scan_box=19,1151,378,1415 size=700x515 on=page.jpg
2026-12-03 15:21:19 UTC  CROP  P16 P16_c02.jpg scan_box=19,1342,347,1630 size=700x615 on=page.jpg
2026-12-03 15:22:55 UTC  READINGS  places=14 letters=14 seen_sha256=5eba44d933727d3d16536edc4c9d9d8dfcaa90205803ce569bfbe4d94006df3b
2026-12-03 15:25:34 UTC  CROP  X01 X01_c01.jpg scan_box=1356,389,1561,475 size=700x294 on=G01
2026-12-03 15:25:35 UTC  CROP  X02 X02_c01.jpg scan_box=1335,1511,1606,1595 size=700x217 on=G03
2026-12-03 15:25:35 UTC  CROP  X03 X03_c01.jpg scan_box=577,1989,823,2076 size=700x248 on=G04
2026-12-03 15:26:31 UTC  APPLY  places=14 changed=17 page_sha256=8bb2c9d7b753d3799f75ce120228fc0aea351a1bb45c82c76c71304966a509ac answers_sha256=e7c25672e82df6e044ef2b66255bcf350c593d33687a1c40c394cba016ceb356 unknown_commands=0
2026-12-03 15:26:31 UTC  DONE  all conditions hold
```
