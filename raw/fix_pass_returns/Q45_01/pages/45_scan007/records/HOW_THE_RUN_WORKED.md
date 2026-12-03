# How the run worked: Q45_01_45_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_01_45_007

Page: cote 45, scan 7. Written by tools/done.py from out/progress.log, 2026-12-03 14:38:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:21:50 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=18
2026-12-03 14:22:47 UTC  CROP  P01 P01_c01.jpg scan_box=1083,146,1220,215 size=700x353
2026-12-03 14:22:47 UTC  CROP  P02 P02_c01.jpg scan_box=641,220,906,311 size=700x240
2026-12-03 14:22:47 UTC  CROP  P03 P03_c01.jpg scan_box=1046,220,1175,313 size=700x505
2026-12-03 14:22:47 UTC  CROP  P03 P03_c02.jpg scan_box=1200,243,1474,315 size=700x184
2026-12-03 14:22:47 UTC  CROP  P05 P05_c01.jpg scan_box=533,755,639,823 size=700x449
2026-12-03 14:22:48 UTC  CROP  P06 P06_c01.jpg scan_box=1102,883,1648,969 size=700x110
2026-12-03 14:22:48 UTC  CROP  P07 P07_c01.jpg scan_box=1292,990,1548,1066 size=700x208
2026-12-03 14:22:48 UTC  CROP  P09 P09_c01.jpg scan_box=504,1299,608,1371 size=700x485
2026-12-03 14:22:48 UTC  CROP  P10 P10_c01.jpg scan_box=851,1252,1286,1376 size=700x200
2026-12-03 14:22:48 UTC  CROP  P11 P11_c01.jpg scan_box=347,1392,534,1467 size=700x281
2026-12-03 14:23:06 UTC  CROP  P13 P13_c01.jpg scan_box=1279,1481,1528,1570 size=700x250
2026-12-03 14:23:06 UTC  CROP  P14 P14_c01.jpg scan_box=482,1605,626,1665 size=700x292
2026-12-03 14:23:07 UTC  CROP  P15 P15_c01.jpg scan_box=842,1561,1080,1663 size=700x300
2026-12-03 14:23:07 UTC  CROP  P16 P16_c01.jpg scan_box=1315,1579,1557,1663 size=700x243
2026-12-03 14:23:07 UTC  CROP  P17 P17_c01.jpg scan_box=640,1775,739,1853 size=700x552
2026-12-03 14:23:07 UTC  CROP  P18 P18_c01.jpg scan_box=612,1910,953,2073 size=700x335
2026-12-03 14:23:07 UTC  CROP  P18 P18_c02.jpg scan_box=950,1887,1278,2044 size=700x335
2026-12-03 14:23:07 UTC  CROP  P18 P18_c03.jpg scan_box=882,1959,1160,2064 size=700x264
2026-12-03 14:23:08 UTC  CROP  P19 P19_c01.jpg scan_box=353,2057,669,2137 size=700x177
2026-12-03 14:24:12 UTC  READINGS  places=18 letters=34 seen_sha256=a9bf25082ba8e9199eeb5c22f373e2a415f739016d514e65892ea9b6e61d8958
2026-12-03 14:25:51 UTC  CROP  X01 X01_c01.jpg scan_box=1453,528,1564,616 size=700x555 on=G02
2026-12-03 14:25:51 UTC  CROP  X02 X02_c01.jpg scan_box=278,887,592,997 size=700x245 on=G03
2026-12-03 14:27:05 UTC  APPLY  places=18 changed=8 page_sha256=d5057e9d0ce103bb8ccbb3fcd645711ab0f6e56d382d550c73ba56879b9ae673 answers_sha256=65c2ea592e8f3fb5d48af289e0a9f63563bdaa8a5771a013fe424f15a635f566 unknown_commands=0
2026-12-03 14:27:05 UTC  DONE  all conditions hold
2026-12-03 14:38:24 UTC  DONE  all conditions hold
```
