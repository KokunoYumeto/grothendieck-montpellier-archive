# How the run worked: Q156x8_16_156-8_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_16_156-8_083

Page: cote 156-8, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:33 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=19
2026-12-03 15:33:59 UTC  CROP  P01 P01_c01.jpg scan_box=614,140,747,199 size=700x311
2026-12-03 15:33:59 UTC  CROP  P03 P03_c01.jpg scan_box=705,325,1248,399 size=700x95
2026-12-03 15:34:00 UTC  CROP  P06 P06_c01.jpg scan_box=700,759,860,821 size=700x271
2026-12-03 15:34:01 UTC  CROP  P07 P07_c01.jpg scan_box=1234,725,1429,798 size=700x262
2026-12-03 15:34:02 UTC  CROP  P08 P08_c01.jpg scan_box=597,917,961,1061 size=700x277 on=page.jpg
2026-12-03 15:34:02 UTC  CROP  P09 P09_c01.jpg scan_box=1050,1040,1388,1154 size=700x236
2026-12-03 15:34:03 UTC  CROP  P10 P10_c01.jpg scan_box=290,1293,577,1363 size=700x171
2026-12-03 15:34:03 UTC  CROP  P12 P12_c01.jpg scan_box=571,1351,702,1449 size=700x524
2026-12-03 15:34:04 UTC  CROP  P13 P13_c01.jpg scan_box=745,1371,889,1429 size=700x282
2026-12-03 15:34:04 UTC  CROP  P14 P14_c01.jpg scan_box=528,1448,704,1564 size=700x461
2026-12-03 15:34:05 UTC  CROP  P15 P15_c01.jpg scan_box=736,1466,866,1528 size=700x334
2026-12-03 15:34:06 UTC  CROP  P16 P16_c01.jpg scan_box=385,1764,620,1849 size=700x253
2026-12-03 15:34:06 UTC  CROP  P18 P18_c01.jpg scan_box=1061,1815,1627,1916 size=700x125
2026-12-03 15:34:07 UTC  CROP  P19 P19_c01.jpg scan_box=1041,1976,1204,2054 size=700x335
2026-12-03 15:34:07 UTC  CROP  P19 P19_c02.jpg scan_box=1021,2161,1184,2233 size=700x309
2026-12-03 15:34:08 UTC  CROP  P20 P20_c01.jpg scan_box=27,1471,642,1783 size=700x355 on=page.jpg
2026-12-03 15:34:09 UTC  CROP  P20 P20_c02.jpg scan_box=19,1686,654,2042 size=700x392 on=page.jpg
2026-12-03 15:34:09 UTC  CROP  P21 P21_c01.jpg scan_box=1262,1465,1643,1647 size=700x334 on=G04
2026-12-03 15:36:02 UTC  READINGS  places=16 letters=31 seen_sha256=8e75fe1788cfccf31e28e734404c9a62aa8063c096b69539ec9d812e52bd8080
2026-12-03 15:37:48 UTC  CROP  P20 P20_c03.jpg scan_box=1266,1583,1462,1650 size=700x239 on=G04
2026-12-03 15:37:48 UTC  CROP  X01 X01_c01.jpg scan_box=605,1723,779,1815 size=700x370 on=G05
2026-12-03 15:37:49 UTC  READINGS  places=16 letters=31 seen_sha256=94b1a35d84b3afbf399717eb7b082cb48db555f48ef70691521f3f0c3535272f
2026-12-03 15:40:05 UTC  APPLY  places=16 changed=9 page_sha256=a7be76ca3f41c2a49c577af3dd6086973567175d9feb89905ac77778efd4d3bc answers_sha256=9898e9692a83c1c041b9c635f3382dc23cb5d699424bfdc0fa10ec5fcf1b35bd unknown_commands=0
2026-12-03 15:40:06 UTC  DONE  all conditions hold
2026-12-03 15:47:50 UTC  DONE  all conditions hold
```
