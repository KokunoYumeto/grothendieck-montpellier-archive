# How the run worked: Q25_10_25_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_10_25_042

Page: cote 25, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| mine | 17 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 7 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:47 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=31
2026-12-03 15:33:25 UTC  CROP  P01 P01_c01.jpg scan_box=1575,13,1664,82 size=700x543
2026-12-03 15:33:25 UTC  CROP  P02 P02_c01.jpg scan_box=217,154,480,208 size=700x144
2026-12-03 15:33:26 UTC  CROP  P06 P06_c01.jpg scan_box=1173,221,1551,275 size=700x100
2026-12-03 15:33:26 UTC  CROP  P07 P07_c01.jpg scan_box=393,297,863,348 size=700x76
2026-12-03 15:33:26 UTC  CROP  P10 P10_c01.jpg scan_box=1234,363,1303,422 size=700x599
2026-12-03 15:33:26 UTC  CROP  P12 P12_c01.jpg scan_box=404,697,527,738 size=700x233
2026-12-03 15:33:26 UTC  CROP  P13 P13_c01.jpg scan_box=426,733,745,780 size=700x103
2026-12-03 15:33:27 UTC  CROP  P15 P15_c01.jpg scan_box=394,1144,486,1219 size=700x571
2026-12-03 15:33:27 UTC  CROP  P17 P17_c01.jpg scan_box=1009,1212,1201,1288 size=700x277
2026-12-03 15:33:27 UTC  CROP  P19 P19_c01.jpg scan_box=1587,1367,1667,1413 size=700x402
2026-12-03 15:33:28 UTC  CROP  P20 P20_c01.jpg scan_box=218,1441,413,1496 size=700x197
2026-12-03 15:33:28 UTC  CROP  P22 P22_c01.jpg scan_box=223,1490,694,1568 size=700x116
2026-12-03 15:33:28 UTC  CROP  P24 P24_c01.jpg scan_box=700,1582,759,1644 size=666x700
2026-12-03 15:33:28 UTC  CROP  P25 P25_c01.jpg scan_box=1495,1590,1562,1649 size=700x616
2026-12-03 15:33:29 UTC  CROP  P27 P27_c01.jpg scan_box=627,1733,695,1790 size=700x587
2026-12-03 15:33:29 UTC  CROP  P28 P28_c01.jpg scan_box=967,1812,1017,1854 size=700x588
2026-12-03 15:33:29 UTC  CROP  P29 P29_c01.jpg scan_box=1008,1752,1366,1826 size=700x145
2026-12-03 15:33:29 UTC  CROP  P30 P30_c01.jpg scan_box=1428,1867,1669,1917 size=700x145
2026-12-03 15:34:36 UTC  READINGS  places=18 letters=18 seen_sha256=7f838d905820f2344cb1749fa12267ee4164726f26dcc14163e4be4e7ff3cc0c
2026-12-03 15:36:10 UTC  CROP  X01 X01_c01.jpg scan_box=299,1577,456,1632 size=700x245 on=G05
2026-12-03 15:36:10 UTC  CROP  X02 X02_c01.jpg scan_box=836,1869,947,1922 size=700x334 on=G06
2026-12-03 15:36:10 UTC  CROP  X03 X03_c01.jpg scan_box=690,793,984,851 size=700x138 on=page
2026-12-03 15:37:36 UTC  APPLY  places=18 changed=20 page_sha256=8641d8e9b5623debe9df7b21ced2de488d6d6847cfd87aa30ec9d6e9a62dfcac answers_sha256=4b8b4c51bad8538dcdd4693ff83c6b5450954594b5784861878a60a93c0a24b3 unknown_commands=0
2026-12-03 15:37:36 UTC  DONE  all conditions hold
```
