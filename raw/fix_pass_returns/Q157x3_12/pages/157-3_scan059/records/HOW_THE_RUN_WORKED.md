# How the run worked: Q157x3_12_157-3_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_12_157-3_059

Page: cote 157-3, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:20 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=23
2026-12-03 15:47:11 UTC  CROP  P02 P02_c01.jpg scan_box=1147,290,1320,349 size=700x239
2026-12-03 15:47:11 UTC  CROP  P07 P07_c01.jpg scan_box=832,653,947,730 size=700x469
2026-12-03 15:47:12 UTC  CROP  P10 P10_c01.jpg scan_box=267,800,525,913 size=700x307
2026-12-03 15:47:12 UTC  CROP  P16 P16_c01.jpg scan_box=214,1287,369,1362 size=700x339
2026-12-03 15:47:12 UTC  CROP  P17 P17_c01.jpg scan_box=1012,1320,1137,1393 size=700x409
2026-12-03 15:47:12 UTC  CROP  P20 P20_c01.jpg scan_box=249,2072,425,2122 size=700x199
2026-12-03 15:47:13 UTC  CROP  P21 P21_c01.jpg scan_box=1379,2003,1519,2081 size=700x390
2026-12-03 15:47:13 UTC  CROP  P22 P22_c01.jpg scan_box=252,2111,618,2199 size=700x168
2026-12-03 15:47:13 UTC  CROP  P24 P24_c01.jpg scan_box=19,569,817,1275 size=700x619 on=page.jpg
2026-12-03 15:47:13 UTC  CROP  P25 P25_c01.jpg scan_box=24,2036,417,2318 size=700x502 on=G05
2026-12-03 15:47:14 UTC  CROP  X01 X01_c01.jpg scan_box=577,592,711,656 size=700x334 on=G03
2026-12-03 15:47:14 UTC  CROP  X02 X02_c01.jpg scan_box=807,904,921,997 size=700x571 on=G03
2026-12-03 15:50:06 UTC  READINGS  places=10 letters=10 seen_sha256=bf7a2f541c1323647d59147b736fd51e25cc0fce55b9acdb13064c8671158883
2026-12-03 15:52:08 UTC  CROP  P09 P09_c01.jpg scan_box=906,738,1083,819 size=700x320
2026-12-03 15:52:08 UTC  CROP  P13 P13_c01.jpg scan_box=452,1046,543,1099 size=700x408
2026-12-03 15:53:09 UTC  APPLY  places=10 changed=11 page_sha256=b2883a8ee4324bf3bcea87e9723e1c235dc26a8b7372f619c623569fd7214ad3 answers_sha256=b47db1b151be182d5bee11b12ab37b9a06cd38830d7dfe98b4c2df63cf35fe02 unknown_commands=0
2026-12-03 15:53:09 UTC  DONE  all conditions hold
```
