# How the run worked: Q157x5_67_157-5_338

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_67_157-5_338

Page: cote 157-5, scan 338. Written by tools/done.py from out/progress.log, 2026-12-03 16:31:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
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
| SENSE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:21:08 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=9
2026-12-03 16:21:44 UTC  CROP  P02 P02_c01.jpg scan_box=1274,539,1442,670 size=700x546
2026-12-03 16:21:44 UTC  CROP  P04 P04_c01.jpg scan_box=1261,807,1555,933 size=700x300
2026-12-03 16:21:44 UTC  CROP  P06 P06_c01.jpg scan_box=912,1204,1028,1351 size=552x700
2026-12-03 16:21:45 UTC  CROP  P07 P07_c01.jpg scan_box=611,1567,948,1720 size=700x318
2026-12-03 16:21:45 UTC  CROP  P08 P08_c01.jpg scan_box=622,1936,1084,2059 size=700x186
2026-12-03 16:21:45 UTC  CROP  P08 P08_c02.jpg scan_box=242,1983,462,2080 size=700x309
2026-12-03 16:21:45 UTC  CROP  P09 P09_c01.jpg scan_box=748,2260,977,2355 size=700x290
2026-12-03 16:21:46 UTC  CROP  P09 P09_c02.jpg scan_box=975,2257,1358,2355 size=700x179
2026-12-03 16:21:46 UTC  CROP  X01 X01_c01.jpg scan_box=414,329,518,435 size=687x700 on=G01
2026-12-03 16:21:46 UTC  CROP  X01 X01_c02.jpg scan_box=552,197,969,520 size=700x542 on=G01
2026-12-03 16:21:46 UTC  CROP  X01 X01_c03.jpg scan_box=973,188,1307,506 size=700x666 on=G01
2026-12-03 16:23:12 UTC  READINGS  places=6 letters=6 seen_sha256=7fdef54351ab0432f8300980d831f288e74ddbec514f03725ca08a7fd2f0cb8f
2026-12-03 16:25:31 UTC  APPLY  places=6 changed=7 page_sha256=e22e2f3afda7b0e12249271a04e90287d72621f0d16c09ec96437b0822b0ab35 answers_sha256=1f5e617bac95942a1e0ea0eeb1ceeacd7edcc9211742f0d94163f2ce82b9ba60 unknown_commands=0
2026-12-03 16:25:31 UTC  DONE  all conditions hold
2026-12-03 16:31:08 UTC  DONE  all conditions hold
```
