# How the run worked: Q134x3_09_134-3_093

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x3_09_134-3_093

Page: cote 134-3, scan 93. Written by tools/done.py from out/progress.log, 2026-12-03 16:21:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:12:56 UTC  PLACES  places=10 pictures=9 his=0 placed_by_map=32
2026-12-03 16:14:22 UTC  CROP  P02 P02_c01.jpg scan_box=601,159,697,227 size=700x496
2026-12-03 16:14:22 UTC  CROP  P05 P05_c01.jpg scan_box=227,428,357,504 size=700x409
2026-12-03 16:14:22 UTC  CROP  P06 P06_c01.jpg scan_box=1596,442,1683,504 size=700x499
2026-12-03 16:14:22 UTC  CROP  P08 P08_c01.jpg scan_box=676,731,766,799 size=700x529
2026-12-03 16:14:22 UTC  CROP  P12 P12_c01.jpg scan_box=1226,966,1299,1031 size=700x623
2026-12-03 16:14:22 UTC  CROP  P13 P13_c01.jpg scan_box=1400,966,1487,1030 size=700x515
2026-12-03 16:14:23 UTC  CROP  P18 P18_c01.jpg scan_box=726,1325,814,1388 size=700x501
2026-12-03 16:14:23 UTC  CROP  P23 P23_c01.jpg scan_box=1087,1605,1210,1669 size=700x364
2026-12-03 16:14:23 UTC  CROP  P26 P26_c01.jpg scan_box=1564,1810,1645,1881 size=700x614
2026-12-03 16:14:23 UTC  CROP  P30 P30_c01.jpg scan_box=504,2035,573,2109 size=653x700
2026-12-03 16:14:24 UTC  CROP  X01 X01_c01.jpg scan_box=1469,214,1543,274 size=700x568 on=G01
2026-12-03 16:14:24 UTC  CROP  X02 X02_c01.jpg scan_box=2,1045,194,1172 size=700x463 on=G05
2026-12-03 16:16:40 UTC  READINGS  places=10 letters=10 seen_sha256=cb3789af9d3b9fb22d243104008d5acaa36a7cb5e0fe8612f94cd6277f6e6168
2026-12-03 16:20:17 UTC  APPLY  places=10 changed=12 page_sha256=f07d0b31ca2d0725af79891c325a1e293035344183c485e480860c23e4d3fb96 answers_sha256=098e94dfc79eb9595be69dfe36b934e329027a190bd1a28f6f05a70118198e48 unknown_commands=0
2026-12-03 16:20:17 UTC  DONE  all conditions hold
2026-12-03 16:21:10 UTC  DONE  all conditions hold
```
