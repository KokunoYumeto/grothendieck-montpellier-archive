# How the run worked: Q157x1_01_157-1_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_01_157-1_002

Page: cote 157-1, scan 2. Written by tools/done.py from out/progress.log, 2026-12-03 15:45:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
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
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:37 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=18
2026-12-03 15:40:46 UTC  CROP  P01 P01_c01.jpg scan_box=1475,841,1615,927 size=700x430
2026-12-03 15:40:47 UTC  CROP  P01 P01_c02.jpg scan_box=1752,954,1860,1024 size=700x454
2026-12-03 15:40:47 UTC  CROP  P04 P04_c01.jpg scan_box=1294,1311,1365,1366 size=700x542
2026-12-03 15:40:48 UTC  CROP  P05 P05_c01.jpg scan_box=1059,1355,1434,1431 size=700x142
2026-12-03 15:40:48 UTC  CROP  P06 P06_c01.jpg scan_box=1706,1318,1938,1391 size=700x220
2026-12-03 15:40:48 UTC  CROP  P06 P06_c02.jpg scan_box=1068,1415,1270,1484 size=700x239
2026-12-03 15:40:48 UTC  CROP  P08 P08_c01.jpg scan_box=1645,1437,1745,1523 size=700x602
2026-12-03 15:40:49 UTC  CROP  P11 P11_c01.jpg scan_box=1849,1632,1935,1720 size=684x700
2026-12-03 15:40:49 UTC  CROP  P13 P13_c01.jpg scan_box=1163,1748,1308,1804 size=700x270
2026-12-03 15:40:49 UTC  CROP  P15 P15_c01.jpg scan_box=1798,1926,1911,2010 size=700x520
2026-12-03 15:40:50 UTC  CROP  P18 P18_c01.jpg scan_box=1426,2156,1549,2231 size=700x427
2026-12-03 15:40:50 UTC  CROP  P22 P22_c01.jpg scan_box=609,1707,722,2079 size=213x700 on=page.jpg
2026-12-03 15:40:50 UTC  CROP  P23 P23_c01.jpg scan_box=645,2361,753,2514 size=494x700 on=page.jpg
2026-12-03 15:42:01 UTC  READINGS  places=11 letters=11 seen_sha256=4a65360751c52409544214d4ea579f2c137d18cce0e6bde5f192be6ed2ff840d
2026-12-03 15:43:14 UTC  CROP  P23 P23_c02.jpg scan_box=582,940,744,1716 size=146x700 on=page.jpg
2026-12-03 15:43:14 UTC  CROP  X01 X01_c01.jpg scan_box=1575,1271,1786,1335 size=700x212 on=G02
2026-12-03 15:45:48 UTC  APPLY  places=11 changed=9 page_sha256=0cd6bd76d6d835b4ff43347b182eee6b2222f5c406352d454dae611fa471bf01 answers_sha256=9dfffd707b97995e966ccb0da46ebdb6d684691c076370bebf96f7a38f98d501 unknown_commands=0
2026-12-03 15:45:48 UTC  DONE  all conditions hold
```
