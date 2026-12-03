# How the run worked: Q157x1_28_157-1_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_28_157-1_144

Page: cote 157-1, scan 144. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:16 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=16
2026-12-03 15:36:05 UTC  CROP  P01 P01_c01.jpg scan_box=593,123,1051,314 size=700x292
2026-12-03 15:36:06 UTC  CROP  P01 P01_c02.jpg scan_box=604,129,668,182 size=700x580
2026-12-03 15:36:06 UTC  CROP  P04 P04_c01.jpg scan_box=1268,972,1520,1078 size=700x294
2026-12-03 15:36:06 UTC  CROP  P04 P04_c02.jpg scan_box=268,1103,598,1196 size=700x197
2026-12-03 15:36:06 UTC  CROP  P06 P06_c01.jpg scan_box=626,1281,1220,1418 size=700x161
2026-12-03 15:36:07 UTC  CROP  P07 P07_c01.jpg scan_box=560,1513,653,1617 size=626x700
2026-12-03 15:36:07 UTC  CROP  P09 P09_c01.jpg scan_box=686,1610,973,1698 size=700x215
2026-12-03 15:36:07 UTC  CROP  P14 P14_c01.jpg scan_box=1266,1872,1366,1959 size=700x609
2026-12-03 15:37:07 UTC  READINGS  places=6 letters=6 seen_sha256=46c337310293d7a0d6322d42d162e6d9d9ea0ab993345cdc7d28933cd479e7fb
2026-12-03 15:38:41 UTC  APPLY  places=6 changed=4 page_sha256=0a178990cb464305fad1bfec39aee63bd83424db155c434d6f8c38055964626d answers_sha256=4c917020c72a1f7c0035b3aceae9f2008a1950021dd4ebd973853f4c7c79a8c5 unknown_commands=0
2026-12-03 15:38:42 UTC  DONE  all conditions hold
2026-12-03 15:56:46 UTC  DONE  all conditions hold
```
