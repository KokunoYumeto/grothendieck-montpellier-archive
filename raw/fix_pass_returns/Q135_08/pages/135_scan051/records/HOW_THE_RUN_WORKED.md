# How the run worked: Q135_08_135_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q135_08_135_051

Page: cote 135, scan 51. Written by tools/done.py from out/progress.log, 2026-12-03 08:19:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:16:13 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=19
2026-12-03 08:17:13 UTC  CROP  P01 P01_c01.jpg scan_box=183,214,259,290 size=700x700
2026-12-03 08:17:13 UTC  CROP  P07 P07_c01.jpg scan_box=180,460,430,597 size=700x384
2026-12-03 08:17:13 UTC  CROP  P09 P09_c01.jpg scan_box=408,854,526,923 size=700x409
2026-12-03 08:17:13 UTC  CROP  P09 P09_c02.jpg scan_box=725,854,842,924 size=700x419
2026-12-03 08:17:13 UTC  CROP  P09 P09_c03.jpg scan_box=721,957,783,1031 size=586x700
2026-12-03 08:17:14 UTC  CROP  P10 P10_c01.jpg scan_box=1244,854,1370,931 size=700x428
2026-12-03 08:17:14 UTC  CROP  P10 P10_c02.jpg scan_box=1261,963,1321,1031 size=618x700
2026-12-03 08:17:14 UTC  CROP  P12 P12_c01.jpg scan_box=1207,1475,1453,1546 size=700x202
2026-12-03 08:17:14 UTC  CROP  P16 P16_c01.jpg scan_box=310,2246,383,2306 size=700x575
2026-12-03 08:17:41 UTC  READINGS  places=6 letters=11 seen_sha256=8f2c9169ac16fda97777338fb1b9c424cd61c0f4bbcc62469684944ef65a7c14
2026-12-03 08:18:28 UTC  CROP  X01 X01_c01.jpg scan_box=1472,211,1675,299 size=700x303 on=G01
2026-12-03 08:19:43 UTC  APPLY  places=6 changed=3 page_sha256=37abf6f30507b218d3c4d5e1e9c9675fda2be473bb4ad30ec0d082cf9ecd8866 answers_sha256=e7c379539ba8ae4e548ba438289d5497825e1628f9f64855ce971e047695c8c1 unknown_commands=0
2026-12-03 08:19:43 UTC  DONE  all conditions hold
```
