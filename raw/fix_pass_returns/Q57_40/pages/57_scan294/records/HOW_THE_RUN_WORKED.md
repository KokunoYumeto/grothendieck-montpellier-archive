# How the run worked: Q57_40_57_294

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_40_57_294

Page: cote 57, scan 294. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:30 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=7
2026-12-03 15:17:43 UTC  CROP  P01 P01_c01.jpg scan_box=49,316,183,461 size=647x700 on=page.jpg
2026-12-03 15:17:43 UTC  CROP  P01 P01_c02.jpg scan_box=177,127,341,233 size=700x452
2026-12-03 15:17:43 UTC  CROP  P01 P01_c03.jpg scan_box=640,345,1023,456 size=700x203
2026-12-03 15:17:43 UTC  CROP  P01 P01_c04.jpg scan_box=1079,530,1667,649 size=700x142
2026-12-03 15:17:43 UTC  CROP  P02 P02_c01.jpg scan_box=288,889,570,999 size=700x273
2026-12-03 15:17:44 UTC  CROP  P02 P02_c02.jpg scan_box=1007,882,1248,997 size=700x334
2026-12-03 15:17:44 UTC  CROP  P02 P02_c03.jpg scan_box=1245,765,1671,1020 size=700x419
2026-12-03 15:17:44 UTC  CROP  P02 P02_c04.jpg scan_box=822,1140,1155,1246 size=700x223
2026-12-03 15:17:44 UTC  CROP  P03 P03_c01.jpg scan_box=465,1487,553,1553 size=700x525
2026-12-03 15:17:45 UTC  CROP  P04 P04_c01.jpg scan_box=722,1417,868,1536 size=700x571
2026-12-03 15:17:45 UTC  CROP  P05 P05_c01.jpg scan_box=979,1455,1312,1576 size=700x254
2026-12-03 15:17:45 UTC  CROP  P06 P06_c01.jpg scan_box=836,1551,1020,1666 size=700x438
2026-12-03 15:17:45 UTC  CROP  P07 P07_c01.jpg scan_box=18,1553,251,1773 size=700x661 on=G03
2026-12-03 15:17:45 UTC  CROP  P08 P08_c01.jpg scan_box=697,11,1666,175 size=700x118 on=page.jpg
2026-12-03 15:17:46 UTC  CROP  P09 P09_c01.jpg scan_box=19,1561,250,1764 size=700x615 on=G03
2026-12-03 15:19:49 UTC  READINGS  places=9 letters=18 seen_sha256=626c783f73aa5c6da7da3d1eeb960199c59f5b08e58f9cb8bbee8d3f2153e893
2026-12-03 15:21:34 UTC  CROP  X01 X01_c01.jpg scan_box=814,1234,1118,1325 size=700x210 on=G02
2026-12-03 15:22:53 UTC  APPLY  places=9 changed=5 page_sha256=915ba8bdd33282188c05fc86f62ba3946523c64bd59c685410ad172930aac77e answers_sha256=6e1013821f69abf121a4f13420aee158458b9b14bbb1b6acff21695394511fdf unknown_commands=0
2026-12-03 15:22:53 UTC  DONE  all conditions hold
```
