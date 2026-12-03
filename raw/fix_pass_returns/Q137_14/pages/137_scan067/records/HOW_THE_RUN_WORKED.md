# How the run worked: Q137_14_137_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_14_137_067

Page: cote 137, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 14:50:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:48 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=11
2026-12-03 14:25:40 UTC  CROP  P03 P03_c01.jpg scan_box=1171,53,1292,133 size=700x463
2026-12-03 14:25:40 UTC  CROP  P05 P05_c01.jpg scan_box=247,423,542,523 size=700x237 on=page.jpg
2026-12-03 14:25:40 UTC  CROP  P07 P07_c01.jpg scan_box=1166,1010,1419,1097 size=700x241
2026-12-03 14:25:41 UTC  CROP  P08 P08_c01.jpg scan_box=1250,1153,1430,1229 size=700x296 on=G03
2026-12-03 14:25:41 UTC  CROP  P09 P09_c01.jpg scan_box=531,1503,889,1632 size=700x252 on=page.jpg
2026-12-03 14:25:41 UTC  CROP  P07 P07_c02.jpg scan_box=592,1437,830,1532 size=700x279 on=G03
2026-12-03 14:25:41 UTC  CROP  P11 P11_c01.jpg scan_box=306,1948,911,2111 size=700x189 on=page.jpg
2026-12-03 14:26:10 UTC  READINGS  places=5 letters=10 seen_sha256=28f95b240506da8c4b53ae4246ac07036cfa09c8721f9615f2666eeeaf385c35
2026-12-03 14:26:55 UTC  CROP  X01 X01_c01.jpg scan_box=618,56,923,128 size=700x165 on=G01
2026-12-03 14:26:55 UTC  CROP  X02 X02_c01.jpg scan_box=961,403,1219,480 size=700x209 on=G01
2026-12-03 14:26:55 UTC  CROP  X03 X03_c01.jpg scan_box=667,1960,845,2067 size=700x421 on=page.jpg
2026-12-03 14:28:21 UTC  APPLY  places=5 changed=6 page_sha256=94b657b5f65c636c6bfaedeacbc0e7b616bd90427b8276c045c11e64ea4fca07 answers_sha256=3d423f9d572ca9798adb4d99955c957d77d1e1158ac23db54aa2bda0f0c653a4 unknown_commands=0
2026-12-03 14:28:21 UTC  DONE  all conditions hold
2026-12-03 14:50:50 UTC  DONE  all conditions hold
```
