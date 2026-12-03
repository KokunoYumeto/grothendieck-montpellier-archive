# How the run worked: Q157x3_01_157-3_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_01_157-3_005

Page: cote 157-3, scan 5. Written by tools/done.py from out/progress.log, 2026-12-03 15:47:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:04 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=23
2026-12-03 15:35:04 UTC  CROP  P01 P01_c01.jpg scan_box=326,74,424,138 size=700x457
2026-12-03 15:35:05 UTC  CROP  P05 P05_c01.jpg scan_box=1288,136,1384,200 size=700x467
2026-12-03 15:35:05 UTC  CROP  P07 P07_c01.jpg scan_box=476,209,1074,298 size=700x104
2026-12-03 15:35:06 UTC  CROP  P09 P09_c01.jpg scan_box=628,495,765,583 size=700x450
2026-12-03 15:35:07 UTC  CROP  P12 P12_c01.jpg scan_box=379,691,651,789 size=700x252
2026-12-03 15:35:07 UTC  CROP  P13 P13_c01.jpg scan_box=630,865,1082,986 size=700x187
2026-12-03 15:35:08 UTC  CROP  P13 P13_c02.jpg scan_box=1249,829,1663,950 size=700x205
2026-12-03 15:35:08 UTC  CROP  P14 P14_c01.jpg scan_box=245,1022,535,1105 size=700x200
2026-12-03 15:35:09 UTC  CROP  P16 P16_c01.jpg scan_box=641,1225,1197,1356 size=700x165
2026-12-03 15:35:09 UTC  CROP  P17 P17_c01.jpg scan_box=265,1419,654,1501 size=700x148
2026-12-03 15:35:10 UTC  CROP  P18 P18_c01.jpg scan_box=714,1383,801,1465 size=700x660
2026-12-03 15:35:10 UTC  CROP  P19 P19_c01.jpg scan_box=928,1357,1068,1433 size=700x380
2026-12-03 15:35:11 UTC  CROP  P21 P21_c01.jpg scan_box=378,1692,462,1757 size=700x542
2026-12-03 15:35:12 UTC  CROP  P22 P22_c01.jpg scan_box=657,1741,1068,1868 size=700x216
2026-12-03 15:35:12 UTC  CROP  P22 P22_c02.jpg scan_box=1223,1713,1648,1840 size=700x209
2026-12-03 15:35:13 UTC  CROP  P23 P23_c01.jpg scan_box=573,2074,1207,2184 size=700x121
2026-12-03 15:35:14 UTC  CROP  P23 P23_c02.jpg scan_box=676,2186,1295,2288 size=700x115
2026-12-03 15:36:48 UTC  CROP  P23 P23_c03.jpg scan_box=998,2178,1121,2270 size=700x524
2026-12-03 15:36:50 UTC  CROP  P13 P13_c03.jpg scan_box=1567,840,1663,947 size=628x700
2026-12-03 15:37:16 UTC  READINGS  places=14 letters=14 seen_sha256=025fbf7a701aff15627d5795654a5caba20722c618ef82f47a0e63459c84b2f1
2026-12-03 15:39:16 UTC  APPLY  places=14 changed=10 page_sha256=57a9d6d644edeb27d293858c2bcb049c0df33efd44f9f23954cd89c7ffef4184 answers_sha256=2cd3703dabe0e9fba47fb0f3644156e0dd01952728590c52f28b2530137f2297 unknown_commands=0
2026-12-03 15:39:17 UTC  DONE  all conditions hold
2026-12-03 15:47:34 UTC  DONE  all conditions hold
```
