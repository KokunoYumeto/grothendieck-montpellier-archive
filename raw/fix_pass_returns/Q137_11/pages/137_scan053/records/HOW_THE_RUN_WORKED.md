# How the run worked: Q137_11_137_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_11_137_053

Page: cote 137, scan 53. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:24:50 UTC  PLACES  places=20 pictures=6 his=0 placed_by_map=21
2026-12-03 14:26:02 UTC  CROP  P01 P01_c01.jpg scan_box=351,33,604,106 size=700x202
2026-12-03 14:26:02 UTC  CROP  P02 P02_c01.jpg scan_box=504,120,1023,250 size=700x175
2026-12-03 14:26:02 UTC  CROP  P03 P03_c01.jpg scan_box=583,257,768,334 size=700x291
2026-12-03 14:26:02 UTC  CROP  P03 P03_c02.jpg scan_box=737,333,1051,488 size=700x346
2026-12-03 14:26:02 UTC  CROP  P04 P04_c01.jpg scan_box=658,564,1328,667 size=700x108
2026-12-03 14:26:03 UTC  CROP  P05 P05_c01.jpg scan_box=149,737,593,850 size=700x178
2026-12-03 14:26:03 UTC  CROP  P05 P05_c02.jpg scan_box=590,717,1036,881 size=700x257
2026-12-03 14:26:03 UTC  CROP  P06 P06_c01.jpg scan_box=230,897,498,959 size=700x162
2026-12-03 14:26:03 UTC  CROP  P07 P07_c01.jpg scan_box=593,932,713,984 size=700x303
2026-12-03 14:26:03 UTC  CROP  P08 P08_c01.jpg scan_box=625,1171,925,1268 size=700x226
2026-12-03 14:26:03 UTC  CROP  P08 P08_c02.jpg scan_box=1125,1132,1447,1232 size=700x217
2026-12-03 14:26:03 UTC  CROP  P09 P09_c01.jpg scan_box=285,1360,679,1547 size=700x332
2026-12-03 14:26:03 UTC  CROP  P10 P10_c01.jpg scan_box=448,1605,563,1671 size=700x402
2026-12-03 14:26:04 UTC  CROP  P12 P12_c01.jpg scan_box=659,1663,949,1734 size=700x171
2026-12-03 14:26:04 UTC  CROP  P13 P13_c01.jpg scan_box=762,1650,836,1774 size=418x700
2026-12-03 14:26:04 UTC  CROP  P14 P14_c01.jpg scan_box=757,1724,1006,1791 size=700x188
2026-12-03 14:26:41 UTC  CROP  P15 P15_c01.jpg scan_box=388,1807,662,1906 size=700x253
2026-12-03 14:26:41 UTC  CROP  P16 P16_c01.jpg scan_box=452,1892,807,1963 size=700x140
2026-12-03 14:26:41 UTC  CROP  P17 P17_c01.jpg scan_box=452,1964,732,2034 size=700x175
2026-12-03 14:26:41 UTC  CROP  P17 P17_c02.jpg scan_box=1122,1909,1358,2021 size=700x332
2026-12-03 14:26:41 UTC  CROP  P18 P18_c01.jpg scan_box=1004,2024,1299,2094 size=700x166
2026-12-03 14:26:42 UTC  CROP  P21 P21_c01.jpg scan_box=1225,2075,1488,2159 size=700x224
2026-12-03 14:26:42 UTC  CROP  P23 P23_c01.jpg scan_box=1013,696,1399,818 size=700x221
2026-12-03 14:26:42 UTC  CROP  P24 P24_c01.jpg scan_box=1008,803,1359,985 size=700x363
2026-12-03 14:26:42 UTC  CROP  X01 X01_c01.jpg scan_box=1115,137,1437,335 size=700x430 on=G01
2026-12-03 14:26:42 UTC  CROP  P08 P08_c03.jpg scan_box=396,1092,591,1172 size=700x287
2026-12-03 14:26:42 UTC  CROP  P09 P09_c02.jpg scan_box=675,1373,1207,1451 size=700x103
2026-12-03 14:28:17 UTC  READINGS  places=20 letters=39 seen_sha256=42a5697bf9e4c8498ffdcd9cebe650d2b190e7823a0fa7783ddafe3c78fecc96
2026-12-03 14:29:52 UTC  CROP  P23 P23_c02.jpg scan_box=223,303,318,398 size=700x700 on=G01
2026-12-03 14:29:52 UTC  CROP  X02 X02_c01.jpg scan_box=181,591,263,683 size=624x700 on=G02
2026-12-03 14:32:08 UTC  APPLY  places=20 changed=18 page_sha256=1b7dc47b1081130b03657f98e8dad037881680fd979f5cc57cb736ba1c71bae8 answers_sha256=38e1a7b57fe90d7f8ed388e1c955599f899fb0b1a773cd9609583ee8f7dfccb8 unknown_commands=0
2026-12-03 14:32:08 UTC  DONE  all conditions hold
2026-12-03 14:49:31 UTC  DONE  all conditions hold
```
