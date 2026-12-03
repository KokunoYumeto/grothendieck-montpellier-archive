# How the run worked: Q157x4_48_157-4_240

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_48_157-4_240

Page: cote 157-4, scan 240. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:35 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=14
2026-12-03 15:24:15 UTC  CROP  P02 P02_c01.jpg scan_box=874,227,1011,347 size=700x613
2026-12-03 15:24:16 UTC  CROP  P05 P05_c01.jpg scan_box=980,669,1163,751 size=700x314
2026-12-03 15:24:16 UTC  CROP  P07 P07_c01.jpg scan_box=897,762,1254,895 size=700x261
2026-12-03 15:24:16 UTC  CROP  P08 P08_c01.jpg scan_box=654,1047,1125,1229 size=700x270
2026-12-03 15:24:17 UTC  CROP  P10 P10_c01.jpg scan_box=562,1633,797,1727 size=700x280 on=G03
2026-12-03 15:24:17 UTC  CROP  P11 P11_c01.jpg scan_box=1458,1929,1569,2008 size=700x498
2026-12-03 15:24:17 UTC  CROP  P12 P12_c01.jpg scan_box=347,2145,468,2264 size=700x688
2026-12-03 15:24:17 UTC  CROP  P14 P14_c01.jpg scan_box=641,2279,945,2356 size=700x177
2026-12-03 15:25:33 UTC  CROP  P05 P05_c02.jpg scan_box=980,614,1168,689 size=700x279
2026-12-03 15:26:00 UTC  READINGS  places=8 letters=8 seen_sha256=958d0b0b5bd46e9b9e09923ad5b9d76d813f7c900f18a7537001d467afd6ea9c
2026-12-03 15:27:44 UTC  APPLY  places=8 changed=6 page_sha256=4b1e84f4b5e0e65f192ca5dd20a4ab24e4df9ff9b016f96a40477cd159b679bd answers_sha256=3b59bde12f975abba94dcc7f7942efbecda3493c6cbfd682c41307fe56fba84a unknown_commands=0
2026-12-03 15:27:44 UTC  DONE  all conditions hold
```
