# How the run worked: Q157x5a_01_157-5_531

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_01_157-5_531

Page: cote 157-5, scan 531. Written by tools/done.py from out/progress.log, 2026-12-03 17:37:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:30:44 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=18
2026-12-03 17:31:43 UTC  CROP  P01 P01_c01.jpg scan_box=825,274,1127,362 size=700x204
2026-12-03 17:31:44 UTC  CROP  P02 P02_c01.jpg scan_box=757,400,1017,551 size=700x407
2026-12-03 17:31:44 UTC  CROP  P05 P05_c01.jpg scan_box=1352,686,1593,790 size=700x302
2026-12-03 17:31:45 UTC  CROP  P07 P07_c01.jpg scan_box=1223,846,1620,953 size=700x189 on=G01
2026-12-03 17:31:45 UTC  CROP  P12 P12_c01.jpg scan_box=564,1339,1099,1469 size=700x170
2026-12-03 17:31:46 UTC  CROP  P15 P15_c01.jpg scan_box=1085,1448,1668,1598 size=700x180 on=G03
2026-12-03 17:31:46 UTC  CROP  P18 P18_c01.jpg scan_box=1094,1783,1668,2055 size=700x332
2026-12-03 17:31:47 UTC  CROP  P19 P19_c01.jpg scan_box=67,450,408,730 size=700x575 on=page.jpg
2026-12-03 17:31:47 UTC  CROP  P20 P20_c01.jpg scan_box=34,2040,211,2298 size=480x700 on=G03
2026-12-03 17:33:40 UTC  CROP  P01 P01_c02.jpg scan_box=236,498,483,595 size=700x275 on=G01
2026-12-03 17:33:40 UTC  CROP  P05 P05_c02.jpg scan_box=1346,623,1655,799 size=700x399 on=G01
2026-12-03 17:33:40 UTC  CROP  P19 P19_c02.jpg scan_box=7,442,392,766 size=700x589 on=page.jpg
2026-12-03 17:34:48 UTC  READINGS  places=9 letters=9 seen_sha256=58a462ac816db0f6384131ed0a57a26d984145210c6d26e37245929257bd16f6
2026-12-03 17:36:15 UTC  CROP  X01 X01_c01.jpg scan_box=522,910,773,1005 size=700x265 on=G01
2026-12-03 17:37:02 UTC  APPLY  places=9 changed=9 page_sha256=74200d44c30736952761fbd08b986fc55f42252bc952e4df9cd062b93e3ba97b answers_sha256=0cebc7baa9609af4d3945258989cf2f36a9dd655a42c1673fd0cc02fa3d1c937 unknown_commands=0
2026-12-03 17:37:02 UTC  DONE  all conditions hold
```
