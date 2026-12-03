# How the run worked: Q157x3_57_157-3_284

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_57_157-3_284

Page: cote 157-3, scan 284. Written by tools/done.py from out/progress.log, 2026-12-03 20:45:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:41:40 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=19
2026-12-03 20:41:47 UTC  CROP  P02 P02_c01.jpg scan_box=1365,317,1629,432 size=700x305
2026-12-03 20:41:48 UTC  CROP  P03 P03_c01.jpg scan_box=429,474,592,566 size=700x395
2026-12-03 20:41:48 UTC  CROP  P05 P05_c01.jpg scan_box=1079,418,1224,520 size=700x492
2026-12-03 20:41:48 UTC  CROP  P08 P08_c01.jpg scan_box=532,746,743,830 size=700x279
2026-12-03 20:41:48 UTC  CROP  P09 P09_c01.jpg scan_box=612,807,761,899 size=700x432
2026-12-03 20:41:48 UTC  CROP  P10 P10_c01.jpg scan_box=841,875,1157,1101 size=700x501
2026-12-03 20:41:48 UTC  CROP  P11 P11_c01.jpg scan_box=477,1069,827,1387 size=700x636
2026-12-03 20:41:48 UTC  CROP  P11 P11_c02.jpg scan_box=1004,1115,1415,1272 size=700x267
2026-12-03 20:41:48 UTC  CROP  P16 P16_c01.jpg scan_box=828,1420,1049,1546 size=700x399
2026-12-03 20:41:48 UTC  CROP  P17 P17_c01.jpg scan_box=723,1918,955,2022 size=700x314
2026-12-03 20:41:57 UTC  CROP  P19 P19_c01.jpg scan_box=1508,2131,1680,2339 size=579x700 on=page.jpg
2026-12-03 20:42:08 UTC  READINGS  places=8 letters=8 seen_sha256=eb1ac9ca545d889610f176fa4913756a6f59c9a5be8c423f9c686831e261de4c
2026-12-03 20:42:14 UTC  CROP  X01 X01_c01.jpg scan_box=724,1917,959,2022 size=700x313 on=G04
2026-12-03 20:42:47 UTC  APPLY  places=8 changed=7 page_sha256=6b40fdfce3f2671ed0b3c3e2aa1d6e309767752f2b42b679fb4746ea2c11215c answers_sha256=eea17fa5a81f374fdb7fba0be4da0b161c213b2f0fec31e75950b029f761f97a unknown_commands=0
2026-12-03 20:42:47 UTC  DONE  all conditions hold
2026-12-03 20:45:03 UTC  DONE  all conditions hold
```
