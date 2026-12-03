# How the run worked: Q156x2_03_156-2_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x2_03_156-2_012

Page: cote 156-2, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:03 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=20
2026-12-03 15:12:42 UTC  CROP  P01 P01_c01.jpg scan_box=257,96,495,163 size=700x197
2026-12-03 15:12:42 UTC  CROP  P02 P02_c01.jpg scan_box=933,357,1037,421 size=700x431
2026-12-03 15:12:42 UTC  CROP  P03 P03_c01.jpg scan_box=1440,465,1570,552 size=700x468
2026-12-03 15:12:42 UTC  CROP  P05 P05_c01.jpg scan_box=1259,660,1415,718 size=700x260 on=G03
2026-12-03 15:12:43 UTC  CROP  P07 P07_c01.jpg scan_box=1442,767,1646,839 size=700x247
2026-12-03 15:12:43 UTC  CROP  P08 P08_c01.jpg scan_box=678,953,834,1061 size=700x485
2026-12-03 15:12:43 UTC  CROP  P09 P09_c01.jpg scan_box=1210,887,1436,987 size=700x310
2026-12-03 15:12:44 UTC  CROP  P12 P12_c01.jpg scan_box=442,1510,611,1579 size=700x286
2026-12-03 15:12:44 UTC  CROP  P14 P14_c01.jpg scan_box=250,1558,704,1702 size=700x222
2026-12-03 15:12:45 UTC  CROP  P15 P15_c01.jpg scan_box=316,1741,427,1820 size=700x498
2026-12-03 15:12:45 UTC  CROP  P19 P19_c01.jpg scan_box=627,2143,834,2202 size=700x200
2026-12-03 15:12:45 UTC  CROP  P20 P20_c01.jpg scan_box=1505,2208,1612,2268 size=700x393
2026-12-03 15:14:14 UTC  READINGS  places=14 letters=25 seen_sha256=9404cb04b4574d2b14d286d02253660cbc3318a6c091c220b0636e6237e84c4b
2026-12-03 15:15:24 UTC  CROP  P03 P03_c02.jpg scan_box=290,515,877,611 size=700x114
2026-12-03 15:15:24 UTC  CROP  P03 P03_c03.jpg scan_box=834,500,1444,579 size=700x91
2026-12-03 15:15:25 UTC  CROP  P03 P03_c04.jpg scan_box=392,543,1133,617 size=700x70
2026-12-03 15:17:29 UTC  APPLY  places=14 changed=5 page_sha256=f15f585568314a55cd75379f50a80377eab28bf6460d3e9952255c5c6d50f0c8 answers_sha256=81be59a394882c8dfc1ed4ada9fa8d416cb73cad35c7a6f95108de915e8cc400 unknown_commands=0
2026-12-03 15:17:30 UTC  DONE  all conditions hold
```
