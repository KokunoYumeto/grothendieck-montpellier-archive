# How the run worked: Q157x3_21_157-3_105

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_21_157-3_105

Page: cote 157-3, scan 105. Written by tools/done.py from out/progress.log, 2026-12-03 17:31:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:17:04 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=16
2026-12-03 17:18:41 UTC  CROP  P02 P02_c01.jpg scan_box=1168,359,1485,462 size=700x227
2026-12-03 17:18:42 UTC  CROP  P07 P07_c01.jpg scan_box=388,1737,495,1812 size=700x491
2026-12-03 17:18:42 UTC  CROP  P10 P10_c01.jpg scan_box=457,1764,856,1873 size=700x191
2026-12-03 17:18:42 UTC  CROP  P14 P14_c01.jpg scan_box=1106,1972,1300,2086 size=700x411
2026-12-03 17:18:42 UTC  CROP  P15 P15_c01.jpg scan_box=1369,2044,1509,2118 size=700x370
2026-12-03 17:18:42 UTC  CROP  P19 P19_c01.jpg scan_box=23,1532,570,2027 size=700x633 on=page.jpg
2026-12-03 17:18:43 UTC  CROP  P19 P19_c02.jpg scan_box=21,1910,339,2195 size=700x627
2026-12-03 17:18:43 UTC  CROP  X01 X01_c01.jpg scan_box=927,621,1102,709 size=700x352 on=M01
2026-12-03 17:19:47 UTC  READINGS  places=6 letters=6 seen_sha256=34576215122e22b09cd873ebcf9136488091da295e7723d092fc6766c5795686
2026-12-03 17:22:41 UTC  CROP  X02 X02_c01.jpg scan_box=923,2065,1051,2129 size=700x350 on=G04
2026-12-03 17:23:29 UTC  APPLY  places=6 changed=7 page_sha256=56177729699490ab9cdd98bc01611ab74167208cfd6a21d10ec963abc398d06d answers_sha256=8da91e68544373effa6c1b07d1da2716ec50aa8841afc4617221379e88e28d67 unknown_commands=0
2026-12-03 17:23:30 UTC  DONE  all conditions hold
2026-12-03 17:31:45 UTC  DONE  all conditions hold
```
