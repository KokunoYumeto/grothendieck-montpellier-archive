# How the run worked: Q157x5_13_157-5_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_13_157-5_065

Page: cote 157-5, scan 65. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:11 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=19
2026-12-03 15:38:18 UTC  CROP  P03 P03_c01.jpg scan_box=1061,260,1204,374 size=700x558
2026-12-03 15:38:18 UTC  CROP  P06 P06_c01.jpg scan_box=1277,554,1602,643 size=700x192
2026-12-03 15:38:19 UTC  CROP  P07 P07_c01.jpg scan_box=558,655,690,770 size=700x610
2026-12-03 15:38:19 UTC  CROP  P08 P08_c01.jpg scan_box=799,815,1004,881 size=700x225
2026-12-03 15:38:19 UTC  CROP  P08 P08_c02.jpg scan_box=1245,794,1494,857 size=700x177
2026-12-03 15:38:20 UTC  CROP  P09 P09_c01.jpg scan_box=520,878,857,994 size=700x241
2026-12-03 15:38:20 UTC  CROP  P09 P09_c02.jpg scan_box=534,941,1337,1125 size=700x160
2026-12-03 15:38:20 UTC  CROP  P10 P10_c01.jpg scan_box=742,1252,1075,1349 size=700x204
2026-12-03 15:38:21 UTC  CROP  P12 P12_c01.jpg scan_box=478,1554,609,1634 size=700x427
2026-12-03 15:38:21 UTC  CROP  P13 P13_c01.jpg scan_box=612,1539,763,1640 size=700x468
2026-12-03 15:38:22 UTC  CROP  P14 P14_c01.jpg scan_box=1290,1486,1495,1564 size=700x266
2026-12-03 15:38:22 UTC  CROP  P15 P15_c01.jpg scan_box=614,1630,770,1768 size=700x619
2026-12-03 15:38:23 UTC  CROP  P17 P17_c01.jpg scan_box=1370,1676,1532,1761 size=700x367
2026-12-03 15:38:23 UTC  CROP  P19 P19_c01.jpg scan_box=745,2133,1109,2330 size=700x379
2026-12-03 15:38:23 UTC  CROP  X01 X01_c01.jpg scan_box=1062,1402,1413,1545 size=700x285 on=G05
2026-12-03 15:39:18 UTC  READINGS  places=12 letters=12 seen_sha256=8e17cec80883ff6dff95863d586ea521c909d98f87df17417e62f1d1d84b098a
2026-12-03 15:40:13 UTC  CROP  P15 P15_c02.jpg scan_box=814,1619,1271,1707 size=700x135
2026-12-03 15:42:34 UTC  APPLY  places=12 changed=11 page_sha256=82bd42392b16f04e19c86d6bb6a448c7486772d15e526fe5fb175b07dbb8fb85 answers_sha256=ce3e048ccc86fbd9d65d274a0ef23bcf74004e184ba4b3aa8728e5849f0974be unknown_commands=0
2026-12-03 15:42:34 UTC  DONE  all conditions hold
2026-12-03 16:06:29 UTC  DONE  all conditions hold
```
