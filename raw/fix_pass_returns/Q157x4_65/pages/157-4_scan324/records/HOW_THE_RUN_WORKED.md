# How the run worked: Q157x4_65_157-4_324

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_65_157-4_324

Page: cote 157-4, scan 324. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:24 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=15
2026-12-03 15:45:43 UTC  CROP  P01 P01_c01.jpg scan_box=582,70,760,188 size=700x464
2026-12-03 15:45:43 UTC  CROP  P01 P01_c02.jpg scan_box=699,188,826,333 size=613x700
2026-12-03 15:45:43 UTC  CROP  P01 P01_c03.jpg scan_box=737,441,1161,598 size=700x259
2026-12-03 15:45:44 UTC  CROP  P02 P02_c01.jpg scan_box=1013,150,1175,213 size=700x272
2026-12-03 15:45:44 UTC  CROP  P02 P02_c02.jpg scan_box=1177,309,1462,432 size=700x302
2026-12-03 15:45:44 UTC  CROP  P03 P03_c01.jpg scan_box=19,516,304,945 size=465x700
2026-12-03 15:45:45 UTC  CROP  P05 P05_c01.jpg scan_box=1165,740,1601,862 size=700x196
2026-12-03 15:45:45 UTC  CROP  P13 P13_c01.jpg scan_box=916,2159,1069,2242 size=700x380
2026-12-03 15:45:45 UTC  CROP  P14 P14_c01.jpg scan_box=847,2224,1075,2318 size=700x289
2026-12-03 15:45:45 UTC  CROP  P15 P15_c01.jpg scan_box=1176,2217,1448,2315 size=700x252
2026-12-03 15:47:02 UTC  READINGS  places=7 letters=7 seen_sha256=abd83423c5d2a6f6c37d8157f547e7b9a02f9a6911317d6aae0158290b510060
2026-12-03 15:50:56 UTC  APPLY  places=7 changed=4 page_sha256=0fee78d0677560bca290702c3bf07352227f4451883c504482875d23ac40b444 answers_sha256=ac27c02fa2889c82523f5a712f8aa8b9763a33e2f04f49278efe0b2b3b37b4a8 unknown_commands=0
2026-12-03 15:50:56 UTC  DONE  all conditions hold
```
