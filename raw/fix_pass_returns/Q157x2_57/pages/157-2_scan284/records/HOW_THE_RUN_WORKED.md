# How the run worked: Q157x2_57_157-2_284

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_57_157-2_284

Page: cote 157-2, scan 284. Written by tools/done.py from out/progress.log, 2026-12-03 20:46:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:48 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=11
2026-12-03 20:40:58 UTC  CROP  P01 P01_c01.jpg scan_box=1181,165,1307,249 size=700x467
2026-12-03 20:40:58 UTC  CROP  P03 P03_c01.jpg scan_box=489,390,779,489 size=700x239
2026-12-03 20:40:59 UTC  CROP  P03 P03_c02.jpg scan_box=887,361,1222,510 size=700x311
2026-12-03 20:40:59 UTC  CROP  P05 P05_c01.jpg scan_box=1027,509,1185,607 size=700x434
2026-12-03 20:40:59 UTC  CROP  P12 P12_c01.jpg scan_box=51,151,475,419 size=700x442 on=page.jpg
2026-12-03 20:40:59 UTC  CROP  P12 P12_c02.jpg scan_box=363,7,822,255 size=700x378 on=page.jpg
2026-12-03 20:40:59 UTC  CROP  P12 P12_c03.jpg scan_box=31,187,555,498 size=700x415 on=page.jpg
2026-12-03 20:41:22 UTC  READINGS  places=4 letters=4 seen_sha256=0e57f5434bac9ac6d418817d86591cdad11dd8b4cb54298557bab0fbc958130b
2026-12-03 20:41:26 UTC  CROP  X01 X01_c01.jpg scan_box=765,1323,993,1438 size=700x353 on=G02
2026-12-03 20:41:26 UTC  CROP  P04 P04_c01.jpg scan_box=836,493,1039,622 size=700x445 on=G01
2026-12-03 20:41:50 UTC  APPLY  places=4 changed=4 page_sha256=68f2ad234331611611e21e0b87eeb05588c2f1b8112a0d05bdb0d4a36d3d1da4 answers_sha256=910dcefb3a39f90e80a7d3e64eccab9dbe3ef0cab838cb01893f434883dc8f61 unknown_commands=0
2026-12-03 20:41:50 UTC  DONE  all conditions hold
2026-12-03 20:46:38 UTC  DONE  all conditions hold
```
