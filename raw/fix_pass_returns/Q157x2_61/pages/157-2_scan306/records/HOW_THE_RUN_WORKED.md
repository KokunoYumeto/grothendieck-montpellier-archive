# How the run worked: Q157x2_61_157-2_306

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_61_157-2_306

Page: cote 157-2, scan 306. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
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
| INK | 2 |
| PAGE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:03:49 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=13
2026-12-03 16:05:03 UTC  CROP  P01 P01_c01.jpg scan_box=632,164,959,246 size=700x176
2026-12-03 16:05:03 UTC  CROP  P02 P02_c01.jpg scan_box=655,355,757,463 size=661x700
2026-12-03 16:05:03 UTC  CROP  P02 P02_c02.jpg scan_box=1079,337,1195,449 size=700x676
2026-12-03 16:05:03 UTC  CROP  P03 P03_c01.jpg scan_box=863,543,1045,628 size=700x327
2026-12-03 16:05:04 UTC  CROP  P08 P08_c01.jpg scan_box=973,1073,1269,1166 size=700x220
2026-12-03 16:05:04 UTC  CROP  P13 P13_c01.jpg scan_box=1122,1867,1386,2056 size=700x501
2026-12-03 16:05:04 UTC  CROP  P13 P13_c02.jpg scan_box=773,1947,1217,2110 size=700x257
2026-12-03 16:05:04 UTC  CROP  P13 P13_c03.jpg scan_box=1163,2079,1660,2222 size=700x201
2026-12-03 16:05:05 UTC  CROP  P14 P14_c01.jpg scan_box=239,1112,595,1424 size=700x613 on=page.jpg
2026-12-03 16:05:55 UTC  READINGS  places=6 letters=6 seen_sha256=8736b8561efb336cc18e7eb3517931e656c71c58f03eb15231ab23f292595854
2026-12-03 16:08:40 UTC  APPLY  places=6 changed=5 page_sha256=5c276885c540155176f6e318e6dffc80387bbbcc58c76bcdc8b45aa5eecf83a2 answers_sha256=b09965add0c8344a26531cca313c7bac60745bb278e50933c9f15a996ce81807 unknown_commands=0
2026-12-03 16:08:40 UTC  DONE  all conditions hold
2026-12-03 16:28:08 UTC  DONE  all conditions hold
```
