# How the run worked: Q25_34_25_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q25_34_25_163

Page: cote 25, scan 163. Written by tools/done.py from out/progress.log, 2026-12-03 15:13:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:09:28 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-03 15:10:09 UTC  CROP  P02 P02_c01.jpg scan_box=607,285,747,341 size=700x280
2026-12-03 15:10:09 UTC  CROP  P04 P04_c01.jpg scan_box=875,706,968,773 size=700x504
2026-12-03 15:10:10 UTC  CROP  P09 P09_c01.jpg scan_box=550,1568,625,1628 size=700x560
2026-12-03 15:10:10 UTC  CROP  P14 P14_c01.jpg scan_box=1540,1929,1656,1990 size=700x368
2026-12-03 15:10:10 UTC  CROP  P15 P15_c01.jpg scan_box=627,1991,728,2047 size=700x388
2026-12-03 15:10:10 UTC  CROP  P16 P16_c01.jpg scan_box=11,2056,141,2145 size=700x479 on=page.jpg
2026-12-03 15:10:10 UTC  CROP  P16 P16_c02.jpg scan_box=1558,11,1642,95 size=700x700 on=page.jpg
2026-12-03 15:10:39 UTC  READINGS  places=6 letters=6 seen_sha256=01c3adfc41d1d4bc80594e5810fc8ca5e3ec93da54b0c255e673775756e8bd56
2026-12-03 15:12:01 UTC  CROP  P08 P08_c01.jpg scan_box=1209,1283,1435,1346 size=700x195 on=G03
2026-12-03 15:12:01 UTC  CROP  X01 X01_c01.jpg scan_box=318,1280,382,1342 size=700x678 on=G03
2026-12-03 15:12:02 UTC  CROP  X02 X02_c01.jpg scan_box=560,1710,625,1774 size=700x689 on=G04
2026-12-03 15:12:02 UTC  CROP  X03 X03_c01.jpg scan_box=1323,1712,1390,1779 size=700x700 on=G04
2026-12-03 15:12:02 UTC  CROP  X04 X04_c01.jpg scan_box=1427,1784,1497,1854 size=700x700 on=G04
2026-12-03 15:13:01 UTC  APPLY  places=6 changed=8 page_sha256=88a0134c1eb31c921dcc14497476845b07c3b219bfecb8fc7fc0ca9d41af7ff7 answers_sha256=bf22c6cc6eecea79e1073564ae83340b4b5ab6492422bc955e82982c1109ea5d unknown_commands=0
2026-12-03 15:13:01 UTC  DONE  all conditions hold
```
