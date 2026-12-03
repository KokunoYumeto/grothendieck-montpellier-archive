# How the run worked: Q64_26_64_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_26_64_086

Page: cote 64, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 8 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:13:16 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=15
2026-12-03 15:14:17 UTC  CROP  P01 P01_c01.jpg scan_box=672,270,971,389 size=700x279
2026-12-03 15:14:18 UTC  CROP  P03 P03_c01.jpg scan_box=1406,642,1644,755 size=700x332
2026-12-03 15:14:19 UTC  CROP  P04 P04_c01.jpg scan_box=766,983,1202,1140 size=700x252
2026-12-03 15:14:19 UTC  CROP  P05 P05_c01.jpg scan_box=572,1202,703,1290 size=700x470
2026-12-03 15:14:20 UTC  CROP  P05 P05_c02.jpg scan_box=803,1161,1221,1334 size=700x290
2026-12-03 15:14:20 UTC  CROP  P06 P06_c01.jpg scan_box=1008,1361,1206,1447 size=700x304
2026-12-03 15:14:21 UTC  CROP  P07 P07_c01.jpg scan_box=1224,1366,1318,1474 size=609x700
2026-12-03 15:14:21 UTC  CROP  P09 P09_c01.jpg scan_box=1086,1486,1633,1630 size=700x184 on=page
2026-12-03 15:14:22 UTC  CROP  P10 P10_c01.jpg scan_box=607,1826,1084,1954 size=700x188
2026-12-03 15:14:23 UTC  CROP  P11 P11_c01.jpg scan_box=907,2012,1524,2083 size=700x81
2026-12-03 15:14:23 UTC  CROP  P12 P12_c01.jpg scan_box=243,2136,758,2232 size=700x130
2026-12-03 15:14:24 UTC  CROP  P13 P13_c01.jpg scan_box=1087,2145,1489,2221 size=700x132
2026-12-03 15:14:24 UTC  CROP  P14 P14_c01.jpg scan_box=643,2238,905,2335 size=700x259
2026-12-03 15:14:25 UTC  CROP  P15 P15_c01.jpg scan_box=1364,2222,1504,2302 size=700x400
2026-12-03 15:15:47 UTC  READINGS  places=13 letters=22 seen_sha256=68693f83b8e25515db5ff58276c81ebf3bb564dcc414c5c7f36406500468ccc9
2026-12-03 15:17:28 UTC  APPLY  places=13 changed=10 page_sha256=ccf08178fa01c326a3de0820c9c575c6945e098c449228b26dd999c9ca328dbb answers_sha256=ef73cf7bdeee4568f8a2ed3a501d97e3e1a8e7f6ce9af19ca830f9c28d961142 unknown_commands=0
2026-12-03 15:17:29 UTC  DONE  all conditions hold
```
