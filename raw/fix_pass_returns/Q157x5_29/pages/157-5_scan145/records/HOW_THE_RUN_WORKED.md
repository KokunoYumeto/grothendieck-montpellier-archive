# How the run worked: Q157x5_29_157-5_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_29_157-5_145

Page: cote 157-5, scan 145. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:16 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=9
2026-12-03 15:32:12 UTC  CROP  P02 P02_c01.jpg scan_box=1227,308,1302,378 size=700x653
2026-12-03 15:32:12 UTC  CROP  P03 P03_c01.jpg scan_box=521,389,918,478 size=700x157
2026-12-03 15:32:12 UTC  CROP  P04 P04_c01.jpg scan_box=1058,415,1193,503 size=700x456
2026-12-03 15:32:13 UTC  CROP  P05 P05_c01.jpg scan_box=1431,699,1673,851 size=700x440
2026-12-03 15:32:13 UTC  CROP  P05 P05_c02.jpg scan_box=281,794,478,899 size=700x373
2026-12-03 15:32:13 UTC  CROP  P09 P09_c01.jpg scan_box=383,2142,856,2240 size=700x145
2026-12-03 15:32:58 UTC  READINGS  places=5 letters=5 seen_sha256=e1c30a8cd33cd46108bcec657d43fe08adf0809d6e8502e661fb0c6eb7ad480f
2026-12-03 15:34:33 UTC  CROP  P03 P03_c02.jpg scan_box=710,355,1118,543 size=700x323
2026-12-03 15:34:33 UTC  CROP  X01 X01_c01.jpg scan_box=716,429,902,544 size=700x433 on=G02
2026-12-03 15:34:33 UTC  CROP  X02 X02_c01.jpg scan_box=599,1472,902,1604 size=700x305 on=G03
2026-12-03 15:35:42 UTC  APPLY  places=5 changed=7 page_sha256=a33c59c262a28a31eaa83ab790ae934519e19703868af3f460d862459c8caa37 answers_sha256=61a4dbe66e77d63fd3d63fa11f2cba30e3fbe5876ba422b5106b4a5c2adff906 unknown_commands=0
2026-12-03 15:35:42 UTC  DONE  all conditions hold
2026-12-03 16:04:57 UTC  DONE  all conditions hold
```
