# How the run worked: Q156x8_16_156-8_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_16_156-8_080

Page: cote 156-8, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 15:20:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:14:00 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=17
2026-12-03 15:15:19 UTC  CROP  P01 P01_c01.jpg scan_box=792,222,933,311 size=700x442
2026-12-03 15:15:20 UTC  CROP  P01 P01_c02.jpg scan_box=1032,222,1334,325 size=700x239
2026-12-03 15:15:21 UTC  CROP  P02 P02_c01.jpg scan_box=431,531,646,626 size=700x309
2026-12-03 15:15:21 UTC  CROP  P03 P03_c01.jpg scan_box=481,724,650,815 size=700x377
2026-12-03 15:15:22 UTC  CROP  P04 P04_c01.jpg scan_box=739,780,976,925 size=700x428
2026-12-03 15:15:22 UTC  CROP  P04 P04_c02.jpg scan_box=998,816,1177,948 size=700x516
2026-12-03 15:15:23 UTC  CROP  P05 P05_c01.jpg scan_box=958,1040,1140,1174 size=700x515
2026-12-03 15:15:24 UTC  CROP  P06 P06_c01.jpg scan_box=824,1219,941,1328 size=700x652
2026-12-03 15:15:24 UTC  CROP  P06 P06_c02.jpg scan_box=1052,1208,1404,1315 size=700x213
2026-12-03 15:15:25 UTC  CROP  P07 P07_c01.jpg scan_box=594,1438,933,1558 size=700x248
2026-12-03 15:15:25 UTC  CROP  P08 P08_c01.jpg scan_box=232,1532,754,1621 size=700x119
2026-12-03 15:15:26 UTC  CROP  P10 P10_c01.jpg scan_box=723,1667,946,1781 size=700x358
2026-12-03 15:15:26 UTC  CROP  P11 P11_c01.jpg scan_box=1444,1625,1537,1705 size=700x602
2026-12-03 15:15:27 UTC  CROP  P12 P12_c01.jpg scan_box=705,1766,801,1824 size=700x423
2026-12-03 15:15:27 UTC  CROP  P13 P13_c01.jpg scan_box=796,1757,891,1825 size=700x501
2026-12-03 15:15:28 UTC  CROP  P14 P14_c01.jpg scan_box=1230,1730,1334,1816 size=700x579
2026-12-03 15:15:28 UTC  CROP  P15 P15_c01.jpg scan_box=544,1917,976,2002 size=700x138
2026-12-03 15:15:29 UTC  CROP  P16 P16_c01.jpg scan_box=354,2173,473,2227 size=700x318
2026-12-03 15:16:56 UTC  READINGS  places=15 letters=27 seen_sha256=8997cd1e6e39bd8b4a478638500a3f56e13cca35825adf84fa696648b49dbb56
2026-12-03 15:18:14 UTC  CROP  X01 X01_c01.jpg scan_box=922,2147,1047,2210 size=700x353 on=G05
2026-12-03 15:20:16 UTC  APPLY  places=15 changed=9 page_sha256=bb9f4a0a2d0e9d98751be1a418a793f5a944f9e75fff0a2e7d94a97cb5dcb400 answers_sha256=b6f729eb9112ac3e0f0809aa5b542c4897047c5f6b48d2f6c17ab9cfa0b00ded unknown_commands=0
2026-12-03 15:20:17 UTC  DONE  all conditions hold
```
