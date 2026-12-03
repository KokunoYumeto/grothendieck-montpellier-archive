# How the run worked: Q157x5_86_157-5_430

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_86_157-5_430

Page: cote 157-5, scan 430. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:54 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=18
2026-12-03 15:11:59 UTC  CROP  P01 P01_c01.jpg scan_box=1200,663,1439,733 size=700x205
2026-12-03 15:12:00 UTC  CROP  P02 P02_c01.jpg scan_box=954,954,1161,1033 size=700x267
2026-12-03 15:12:00 UTC  CROP  P04 P04_c01.jpg scan_box=901,1069,1103,1146 size=700x267
2026-12-03 15:12:00 UTC  CROP  P05 P05_c01.jpg scan_box=324,1293,484,1371 size=700x341
2026-12-03 15:12:00 UTC  CROP  P07 P07_c01.jpg scan_box=1095,1228,1269,1316 size=700x354
2026-12-03 15:12:01 UTC  CROP  P08 P08_c01.jpg scan_box=315,1387,485,1455 size=700x280
2026-12-03 15:12:01 UTC  CROP  P11 P11_c01.jpg scan_box=280,1365,1490,1489 size=700x72
2026-12-03 15:12:01 UTC  CROP  P13 P13_c01.jpg scan_box=1214,1450,1576,1528 size=700x151
2026-12-03 15:12:01 UTC  CROP  P14 P14_c01.jpg scan_box=735,1609,838,1686 size=700x523
2026-12-03 15:12:01 UTC  CROP  P17 P17_c01.jpg scan_box=1526,1961,1650,2031 size=700x395
2026-12-03 15:12:02 UTC  CROP  P19 P19_c01.jpg scan_box=32,1005,295,1314 size=596x700 on=G02
2026-12-03 15:12:45 UTC  CROP  P14 P14_c02.jpg scan_box=770,1662,887,1734 size=700x431
2026-12-03 15:13:41 UTC  READINGS  places=11 letters=11 seen_sha256=49fb579dc1e615e19e3d91f3cd0fa829a1bacfc9713d77fa632cb302efd25499
2026-12-03 15:14:47 UTC  CROP  P07 P07_c02.jpg scan_box=916,1251,1170,1332 size=700x223
2026-12-03 15:15:36 UTC  CROP  X01 X01_c01.jpg scan_box=280,1750,383,1816 size=700x449 on=G02
2026-12-03 15:17:50 UTC  APPLY  places=11 changed=9 page_sha256=a4b27a69ce23480fdf7892a07d748c9f766af99d4c836b3e196cd1670afbc0b1 answers_sha256=6dbaee81b50719993452ce7c9a06a90a3cc898b54258904b6abe451ce9ccebd2 unknown_commands=0
2026-12-03 15:17:50 UTC  DONE  all conditions hold
```
