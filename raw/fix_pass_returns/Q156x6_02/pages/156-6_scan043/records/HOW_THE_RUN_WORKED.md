# How the run worked: Q156x6_02_156-6_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_02_156-6_043

Page: cote 156-6, scan 43. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:15:54 UTC  PLACES  places=21 pictures=7 his=4 placed_by_map=32
2026-12-03 12:18:11 UTC  CROP  P02 P02_c01.jpg scan_box=268,320,525,418 size=700x267
2026-12-03 12:18:12 UTC  CROP  P03 P03_c01.jpg scan_box=562,308,666,392 size=700x565
2026-12-03 12:18:12 UTC  CROP  P05 P05_c01.jpg scan_box=274,500,559,593 size=700x228
2026-12-03 12:18:12 UTC  CROP  P07 P07_c01.jpg scan_box=1395,475,1539,538 size=700x306
2026-12-03 12:18:12 UTC  CROP  P11 P11_c01.jpg scan_box=1400,554,1612,653 size=700x327
2026-12-03 12:18:12 UTC  CROP  P11 P11_c02.jpg scan_box=422,698,784,834 size=700x263
2026-12-03 12:18:12 UTC  CROP  P11 P11_c03.jpg scan_box=1001,648,1546,790 size=700x182
2026-12-03 12:18:13 UTC  CROP  P12 P12_c01.jpg scan_box=1227,780,1367,870 size=700x450
2026-12-03 12:18:13 UTC  CROP  P13 P13_c01.jpg scan_box=306,883,667,990 size=700x207
2026-12-03 12:18:13 UTC  CROP  P14 P14_c01.jpg scan_box=1165,878,1306,948 size=700x348
2026-12-03 12:18:13 UTC  CROP  P15 P15_c01.jpg scan_box=1468,876,1641,975 size=700x401
2026-12-03 12:18:13 UTC  CROP  P16 P16_c01.jpg scan_box=1151,956,1520,1061 size=700x199
2026-12-03 12:18:13 UTC  CROP  P17 P17_c01.jpg scan_box=569,1098,945,1213 size=700x214
2026-12-03 12:18:13 UTC  CROP  P19 P19_c01.jpg scan_box=232,1318,324,1392 size=700x563
2026-12-03 12:18:14 UTC  CROP  P19 P19_c02.jpg scan_box=983,1277,1174,1436 size=700x583
2026-12-03 12:18:14 UTC  CROP  P22 P22_c01.jpg scan_box=951,1806,1152,1946 size=700x488
2026-12-03 12:18:14 UTC  CROP  P23 P23_c01.jpg scan_box=1010,1897,1144,1975 size=700x407
2026-12-03 12:18:14 UTC  CROP  P24 P24_c01.jpg scan_box=1236,1902,1461,1986 size=700x261
2026-12-03 12:18:14 UTC  CROP  P25 P25_c01.jpg scan_box=591,2020,653,2081 size=700x689
2026-12-03 12:18:14 UTC  CROP  P26 P26_c01.jpg scan_box=1081,2043,1176,2132 size=700x656
2026-12-03 12:18:15 UTC  CROP  P29 P29_c01.jpg scan_box=594,2201,736,2268 size=700x330
2026-12-03 12:18:15 UTC  CROP  P30 P30_c01.jpg scan_box=1469,2181,1560,2263 size=700x631
2026-12-03 12:18:15 UTC  CROP  P32 P32_c01.jpg scan_box=565,2258,790,2329 size=700x221
2026-12-03 12:18:15 UTC  CROP  P33 P33_c01.jpg scan_box=23,602,466,1077 size=653x700 on=page.jpg
2026-12-03 12:20:07 UTC  READINGS  places=21 letters=41 seen_sha256=27e1052440359fca4ecd89e3bdbdcd53501f4c2e221ece43a39551368e72d5c3
2026-12-03 12:24:09 UTC  CROP  X01 X01_c01.jpg scan_box=1154,1805,1547,1903 size=700x175 on=G05
2026-12-03 12:27:31 UTC  APPLY  places=21 changed=11 page_sha256=e110f4f3ab6bd6097fab1ce9661c6673eea637154679daeb8feddcb4a39082d6 answers_sha256=93d800a45311ee4ffdcdeb120c645394d8a458ef54d513083fb9c3649afe66a0 unknown_commands=0
2026-12-03 12:27:31 UTC  DONE  all conditions hold
2026-12-03 12:32:23 UTC  DONE  all conditions hold
```
