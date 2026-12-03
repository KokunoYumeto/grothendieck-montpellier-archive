# How the run worked: Q157x5a_15_157-5_601

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_15_157-5_601

Page: cote 157-5, scan 601. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:59 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=22
2026-12-03 15:21:53 UTC  CROP  P01 P01_c01.jpg scan_box=1501,78,1685,224 size=700x555
2026-12-03 15:21:53 UTC  CROP  P02 P02_c01.jpg scan_box=269,330,468,402 size=700x253
2026-12-03 15:21:54 UTC  CROP  P03 P03_c01.jpg scan_box=941,282,1098,357 size=700x334
2026-12-03 15:21:54 UTC  CROP  P04 P04_c01.jpg scan_box=1255,268,1370,386 size=682x700
2026-12-03 15:21:54 UTC  CROP  P05 P05_c01.jpg scan_box=1393,272,1516,351 size=700x450
2026-12-03 15:21:55 UTC  CROP  P06 P06_c01.jpg scan_box=265,432,325,507 size=560x700
2026-12-03 15:21:55 UTC  CROP  P09 P09_c01.jpg scan_box=1276,631,1380,700 size=700x464
2026-12-03 15:21:55 UTC  CROP  P13 P13_c01.jpg scan_box=657,1177,729,1265 size=573x700
2026-12-03 15:21:55 UTC  CROP  P14 P14_c01.jpg scan_box=881,1430,1429,1551 size=700x155
2026-12-03 15:21:56 UTC  CROP  P15 P15_c01.jpg scan_box=474,1589,560,1662 size=700x594
2026-12-03 15:21:56 UTC  CROP  P16 P16_c01.jpg scan_box=928,1638,1050,1701 size=700x361
2026-12-03 15:21:56 UTC  CROP  P18 P18_c01.jpg scan_box=232,2246,359,2316 size=700x386
2026-12-03 15:21:56 UTC  CROP  P19 P19_c01.jpg scan_box=380,2204,620,2307 size=700x300
2026-12-03 15:21:57 UTC  CROP  P21 P21_c01.jpg scan_box=354,2283,825,2350 size=700x100
2026-12-03 15:23:06 UTC  READINGS  places=14 letters=14 seen_sha256=f3fb2e148c275f5d173c6662c8d9a9d15a24ba9085b6d2c8d13bbf9c2b4fd89c
2026-12-03 15:24:56 UTC  APPLY  places=14 changed=12 page_sha256=a3681668fc8f0c26732a27422efcc6340bda987f9fab100e8645f852a417339d answers_sha256=d84ad0526bbad63eec3b90cc5f4b7bb284c6ab482cb763b73133d21b1e90dfa3 unknown_commands=0
2026-12-03 15:24:56 UTC  DONE  all conditions hold
```
