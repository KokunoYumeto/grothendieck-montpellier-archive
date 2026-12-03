# How the run worked: Q57_34_57_252

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_34_57_252

Page: cote 57, scan 252. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:05 UTC.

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
| a letter | 7 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 2 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: P07 (none (G03 x1.00)), X03 (none (G05 x1.00)).

## The log

```
2026-12-03 15:34:36 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-03 15:36:54 UTC  CROP  P01 P01_c01.jpg scan_box=1067,81,1139,153 size=700x700
2026-12-03 15:36:54 UTC  CROP  P02 P02_c01.jpg scan_box=1034,245,1173,353 size=700x544
2026-12-03 15:36:55 UTC  CROP  P03 P03_c01.jpg scan_box=644,346,1021,448 size=700x189
2026-12-03 15:36:56 UTC  CROP  P04 P04_c01.jpg scan_box=851,352,1017,436 size=700x354
2026-12-03 15:36:57 UTC  CROP  P05 P05_c01.jpg scan_box=341,477,650,685 size=700x471
2026-12-03 15:36:57 UTC  CROP  P05 P05_c02.jpg scan_box=1105,450,1398,584 size=700x320
2026-12-03 15:36:58 UTC  CROP  P05 P05_c03.jpg scan_box=1262,601,1492,724 size=700x374
2026-12-03 15:36:59 UTC  CROP  P06 P06_c01.jpg scan_box=332,888,689,972 size=700x165
2026-12-03 15:36:59 UTC  CROP  P08 P08_c01.jpg scan_box=1245,996,1609,1085 size=700x171
2026-12-03 15:37:00 UTC  CROP  P09 P09_c01.jpg scan_box=792,1071,1353,1183 size=700x140
2026-12-03 15:37:00 UTC  CROP  P09 P09_c02.jpg scan_box=1097,1066,1319,1137 size=700x224
2026-12-03 15:37:00 UTC  CROP  P12 P12_c01.jpg scan_box=1153,1207,1393,1295 size=700x257
2026-12-03 15:37:01 UTC  CROP  P13 P13_c01.jpg scan_box=1095,1283,1349,1393 size=700x303
2026-12-03 15:37:01 UTC  CROP  P14 P14_c01.jpg scan_box=890,1402,1086,1481 size=700x282
2026-12-03 15:37:02 UTC  CROP  P17 P17_c01.jpg scan_box=402,1903,602,1989 size=700x301
2026-12-03 15:37:03 UTC  CROP  P18 P18_c01.jpg scan_box=625,1908,1222,2001 size=700x109
2026-12-03 15:37:04 UTC  CROP  P20 P20_c01.jpg scan_box=420,2059,717,2134 size=700x177
2026-12-03 15:37:05 UTC  CROP  P21 P21_c01.jpg scan_box=1105,2056,1648,2135 size=700x102
2026-12-03 15:40:55 UTC  READINGS  places=18 letters=36 seen_sha256=66413d44be81862dc705846ae1d891f5229211665ed9c4edbfbf7806410a119b
2026-12-03 15:45:31 UTC  CROP  P09 P09_c03.jpg scan_box=382,1789,803,1893 size=700x173 on=page.jpg
2026-12-03 15:45:31 UTC  CROP  X01 X01_c01.jpg scan_box=374,1614,657,1682 size=700x168 on=G04
2026-12-03 15:45:32 UTC  CROP  X02 X02_c01.jpg scan_box=1260,1918,1456,1990 size=700x257 on=G05
2026-12-03 15:52:19 UTC  APPLY  places=18 changed=13 page_sha256=543707988a3e70eae4bf167f1a18c9550a3a31daebeaf33a6dbb30f943a2e988 answers_sha256=18ca02c1adb41f4ca81b22bfdb5508b828c7063b721e0b7d3c34acbc69639a78 unknown_commands=0
2026-12-03 15:52:19 UTC  DONE  all conditions hold
2026-12-03 15:53:05 UTC  DONE  all conditions hold
```
