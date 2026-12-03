# How the run worked: Q157x2_36_157-2_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_36_157-2_180

Page: cote 157-2, scan 180. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:12 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=28
2026-12-03 15:37:33 UTC  CROP  P01 P01_c01.jpg scan_box=371,99,621,169 size=700x196
2026-12-03 15:37:33 UTC  CROP  P03 P03_c01.jpg scan_box=743,98,860,174 size=700x455
2026-12-03 15:37:34 UTC  CROP  P05 P05_c01.jpg scan_box=209,359,493,445 size=700x212
2026-12-03 15:37:34 UTC  CROP  P06 P06_c01.jpg scan_box=242,456,465,554 size=700x308
2026-12-03 15:37:34 UTC  CROP  P09 P09_c01.jpg scan_box=1327,435,1664,537 size=700x212
2026-12-03 15:37:34 UTC  CROP  P10 P10_c01.jpg scan_box=474,576,692,649 size=700x234
2026-12-03 15:37:35 UTC  CROP  P12 P12_c01.jpg scan_box=541,632,879,734 size=700x211
2026-12-03 15:37:35 UTC  CROP  P14 P14_c01.jpg scan_box=529,744,608,862 size=469x700
2026-12-03 15:37:35 UTC  CROP  P18 P18_c01.jpg scan_box=923,1268,1043,1374 size=700x618
2026-12-03 15:37:36 UTC  CROP  P18 P18_c02.jpg scan_box=805,1498,950,1618 size=700x579
2026-12-03 15:37:36 UTC  CROP  P19 P19_c01.jpg scan_box=1577,1638,1664,1727 size=684x700
2026-12-03 15:37:36 UTC  CROP  P20 P20_c01.jpg scan_box=867,1700,1156,1777 size=700x187
2026-12-03 15:37:37 UTC  CROP  P22 P22_c01.jpg scan_box=398,1999,539,2098 size=700x491
2026-12-03 15:37:37 UTC  CROP  P23 P23_c01.jpg scan_box=1025,1981,1272,2067 size=700x244
2026-12-03 15:37:38 UTC  CROP  P26 P26_c01.jpg scan_box=713,2235,817,2299 size=700x431
2026-12-03 15:37:38 UTC  CROP  P29 P29_c01.jpg scan_box=15,388,262,787 size=433x700 on=G02
2026-12-03 15:39:36 UTC  CROP  P16 P16_c01.jpg scan_box=1402,976,1522,1068 size=700x537
2026-12-03 15:40:24 UTC  READINGS  places=15 letters=15 seen_sha256=e5d3913695b505c533ed82008872715900ecfc6ac156d5730079f667d02ec5ea
2026-12-03 15:43:28 UTC  CROP  X01 X01_c01.jpg scan_box=1026,176,1125,236 size=700x424 on=G01
2026-12-03 15:44:30 UTC  APPLY  places=15 changed=13 page_sha256=c1b75f806517c6df2529f4d5d770de1682a869e342446ccd20cbde519ada10b3 answers_sha256=227126dfbe602b387ec2785bfc3ad82380e321dc29792e9338d1a64dae5f3845 unknown_commands=0
2026-12-03 15:44:30 UTC  DONE  all conditions hold
2026-12-03 16:03:12 UTC  DONE  all conditions hold
```
