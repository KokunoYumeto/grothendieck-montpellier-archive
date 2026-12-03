# How the run worked: Q157x4_54_157-4_271

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_54_157-4_271

Page: cote 157-4, scan 271. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:27:35 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=18
2026-12-03 15:28:26 UTC  CROP  P01 P01_c01.jpg scan_box=190,68,435,174 size=700x303
2026-12-03 15:28:26 UTC  CROP  P02 P02_c01.jpg scan_box=584,86,1214,168 size=700x91
2026-12-03 15:28:26 UTC  CROP  P04 P04_c01.jpg scan_box=510,403,694,468 size=700x247
2026-12-03 15:28:27 UTC  CROP  P05 P05_c01.jpg scan_box=465,504,558,566 size=700x467
2026-12-03 15:28:27 UTC  CROP  P09 P09_c01.jpg scan_box=351,845,503,932 size=700x401
2026-12-03 15:28:27 UTC  CROP  P11 P11_c01.jpg scan_box=370,1017,496,1096 size=700x439
2026-12-03 15:28:27 UTC  CROP  P13 P13_c01.jpg scan_box=909,1608,1434,1730 size=700x163
2026-12-03 15:28:28 UTC  CROP  P14 P14_c01.jpg scan_box=640,1797,850,1912 size=700x383
2026-12-03 15:28:28 UTC  CROP  P14 P14_c02.jpg scan_box=1177,1729,1438,1865 size=700x365
2026-12-03 15:28:28 UTC  CROP  P15 P15_c01.jpg scan_box=364,1907,469,1987 size=700x533
2026-12-03 15:28:28 UTC  CROP  P16 P16_c01.jpg scan_box=809,1865,995,1948 size=700x312
2026-12-03 15:28:29 UTC  CROP  P18 P18_c01.jpg scan_box=403,2022,571,2111 size=700x371
2026-12-03 15:28:41 UTC  CROP  P14 P14_c03.jpg scan_box=840,1796,999,1887 size=700x401
2026-12-03 15:29:15 UTC  READINGS  places=11 letters=11 seen_sha256=ba99d82b218b371202837f522f8ae5a0e503e7dab90a7ac4dfb196f05bda6761
2026-12-03 15:31:15 UTC  APPLY  places=11 changed=6 page_sha256=f568c64ab2dfa36216dc1be0d372973967762d0c02788762b2665961fd1f668f answers_sha256=db33fbb72867a788f9d63d47f070c86a862e3696950d89cd5701c916aaf68761 unknown_commands=0
2026-12-03 15:31:15 UTC  DONE  all conditions hold
```
