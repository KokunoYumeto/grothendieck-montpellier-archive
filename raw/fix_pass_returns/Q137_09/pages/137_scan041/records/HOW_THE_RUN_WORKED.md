# How the run worked: Q137_09_137_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_09_137_041

Page: cote 137, scan 41. Written by tools/done.py from out/progress.log, 2026-12-03 19:42:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:26:00 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=11
2026-12-03 19:27:13 UTC  CROP  P01 P01_c01.jpg scan_box=720,33,1246,133 size=700x133
2026-12-03 19:27:13 UTC  CROP  P01 P01_c02.jpg scan_box=891,239,1423,393 size=700x203
2026-12-03 19:27:13 UTC  CROP  P01 P01_c03.jpg scan_box=1209,530,1519,651 size=700x273
2026-12-03 19:27:13 UTC  CROP  P01 P01_c04.jpg scan_box=781,784,1317,950 size=700x217
2026-12-03 19:27:13 UTC  CROP  P01 P01_c05.jpg scan_box=257,993,865,1121 size=700x147
2026-12-03 19:27:13 UTC  CROP  P02 P02_c01.jpg scan_box=264,1225,480,1299 size=700x240
2026-12-03 19:27:14 UTC  CROP  P03 P03_c01.jpg scan_box=950,1249,1215,1368 size=700x314
2026-12-03 19:27:14 UTC  CROP  P04 P04_c01.jpg scan_box=317,1356,830,1483 size=700x173
2026-12-03 19:27:14 UTC  CROP  P04 P04_c02.jpg scan_box=980,1454,1498,1679 size=700x304
2026-12-03 19:27:14 UTC  CROP  P05 P05_c01.jpg scan_box=247,1636,879,1733 size=700x107
2026-12-03 19:27:14 UTC  CROP  P06 P06_c01.jpg scan_box=520,1706,885,1772 size=700x127
2026-12-03 19:27:14 UTC  CROP  P07 P07_c01.jpg scan_box=637,1767,731,1837 size=700x521
2026-12-03 19:27:15 UTC  CROP  P08 P08_c01.jpg scan_box=926,1855,1416,1952 size=700x139
2026-12-03 19:27:15 UTC  CROP  P10 P10_c01.jpg scan_box=1096,1934,1443,2034 size=700x202
2026-12-03 19:27:15 UTC  CROP  P11 P11_c01.jpg scan_box=1278,2097,1499,2211 size=700x361
2026-12-03 19:27:15 UTC  CROP  P12 P12_c01.jpg scan_box=39,257,257,479 size=687x700
2026-12-03 19:29:37 UTC  READINGS  places=12 letters=24 seen_sha256=1f2f32744a56a2f9ebf0df7162f4dbcba52cf195e4aac36988a726ceca87f49f
2026-12-03 19:33:41 UTC  CROP  X01 X01_c01.jpg scan_box=264,1296,644,1377 size=700x149 on=G02
2026-12-03 19:35:55 UTC  APPLY-STOPPED  row P03: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is 'catégor. \deleted{additive}\inserted{\deleted{\illegible{1}}$k$-ad
2026-12-03 19:36:00 UTC  APPLY-STOPPED  rows P01 and P12 cover the same stretch of the page; decide them as one: give both the same reading of the whole stretch.
2026-12-03 19:39:11 UTC  APPLY  places=12 changed=11 page_sha256=3c7ca17dc5763142ebc371c56a3b4adcd0a4e3b43d689fdbd96b5f0aee1b6297 answers_sha256=dc447d1b0aa14b3f89cd2240f029f31e61b238e06283acd1ff51e948fb617e45 unknown_commands=0
2026-12-03 19:39:11 UTC  DONE  all conditions hold
2026-12-03 19:42:06 UTC  DONE  all conditions hold
```
