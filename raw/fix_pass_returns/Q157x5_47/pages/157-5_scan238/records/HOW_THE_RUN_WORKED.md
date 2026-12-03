# How the run worked: Q157x5_47_157-5_238

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_47_157-5_238

Page: cote 157-5, scan 238. Written by tools/done.py from out/progress.log, 2026-12-03 15:51:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:24 UTC  PLACES  places=11 pictures=6 his=0 placed_by_map=18
2026-12-03 15:42:17 UTC  CROP  P01 P01_c01.jpg scan_box=676,17,743,77 size=700x627
2026-12-03 15:42:17 UTC  CROP  P04 P04_c01.jpg scan_box=449,175,607,253 size=700x346
2026-12-03 15:42:18 UTC  CROP  P05 P05_c01.jpg scan_box=117,287,229,365 size=700x488
2026-12-03 15:42:18 UTC  CROP  P08 P08_c01.jpg scan_box=1125,466,1284,564 size=700x431
2026-12-03 15:42:18 UTC  CROP  P09 P09_c01.jpg scan_box=890,572,1176,665 size=700x228
2026-12-03 15:42:18 UTC  CROP  P10 P10_c01.jpg scan_box=1239,668,1360,774 size=700x613
2026-12-03 15:42:19 UTC  CROP  P11 P11_c01.jpg scan_box=228,842,622,960 size=700x210
2026-12-03 15:42:19 UTC  CROP  P12 P12_c01.jpg scan_box=1432,1097,1570,1218 size=700x614
2026-12-03 15:42:19 UTC  CROP  P14 P14_c01.jpg scan_box=1167,1294,1341,1391 size=700x390
2026-12-03 15:42:19 UTC  CROP  P16 P16_c01.jpg scan_box=520,1593,634,1696 size=700x632
2026-12-03 15:43:16 UTC  CROP  P19 P19_c01.jpg scan_box=7,850,404,1306 size=609x700 on=page.jpg
2026-12-03 15:43:16 UTC  CROP  P19 P19_c02.jpg scan_box=143,655,604,1027 size=700x565 on=page.jpg
2026-12-03 15:44:00 UTC  CROP  P19 P19_c03.jpg scan_box=7,631,672,1298 size=698x700 on=page.jpg
2026-12-03 15:44:54 UTC  READINGS  places=11 letters=11 seen_sha256=6c33c73589ca6900eeb3dea9d4397cd8312d1687aaf2a224fc28dc316f21e5b6
2026-12-03 15:48:57 UTC  CROP  X01 X01_c01.jpg scan_box=515,344,824,422 size=700x177 on=G01
2026-12-03 15:48:57 UTC  CROP  X02 X02_c01.jpg scan_box=960,1496,1322,1793 size=700x574 on=G03
2026-12-03 15:48:58 UTC  CROP  P15 P15_c01.jpg scan_box=435,1518,523,1610 size=670x700 on=G03
2026-12-03 15:51:26 UTC  APPLY  places=11 changed=12 page_sha256=93ec0b7c3fbc0eb88e999e5be9be107b2c13744ff553c0f4ee600d0889dac13a answers_sha256=b05f5c68fa8bb26d49f98c5f0cf35491005ce69186ed3ff350c8df7c741b86c5 unknown_commands=0
2026-12-03 15:51:27 UTC  DONE  all conditions hold
```
