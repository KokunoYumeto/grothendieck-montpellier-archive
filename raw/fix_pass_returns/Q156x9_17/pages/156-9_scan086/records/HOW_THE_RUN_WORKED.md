# How the run worked: Q156x9_17_156-9_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_17_156-9_086

Page: cote 156-9, scan 86. Written by tools/done.py from out/progress.log, 2026-12-03 14:49:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:40:34 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=24
2026-12-03 14:41:42 UTC  CROP  P01 P01_c01.jpg scan_box=1013,136,1211,214 size=700x276
2026-12-03 14:41:43 UTC  CROP  P03 P03_c01.jpg scan_box=1162,291,1326,397 size=700x452
2026-12-03 14:41:43 UTC  CROP  P04 P04_c01.jpg scan_box=1346,307,1497,374 size=700x311
2026-12-03 14:41:43 UTC  CROP  P07 P07_c01.jpg scan_box=848,441,1133,535 size=700x231
2026-12-03 14:41:43 UTC  CROP  P08 P08_c01.jpg scan_box=1188,441,1471,558 size=700x289
2026-12-03 14:41:43 UTC  CROP  P09 P09_c01.jpg scan_box=254,545,519,665 size=700x317
2026-12-03 14:41:44 UTC  CROP  P09 P09_c02.jpg scan_box=592,539,1248,691 size=700x162
2026-12-03 14:41:44 UTC  CROP  P10 P10_c01.jpg scan_box=268,690,867,786 size=700x112
2026-12-03 14:41:44 UTC  CROP  P13 P13_c01.jpg scan_box=670,1156,1093,1275 size=700x197 on=G04
2026-12-03 14:41:44 UTC  CROP  P14 P14_c01.jpg scan_box=642,1372,1037,1568 size=700x347
2026-12-03 14:41:44 UTC  CROP  P14 P14_c02.jpg scan_box=1053,1249,1312,1540 size=623x700
2026-12-03 14:41:44 UTC  CROP  P16 P16_c01.jpg scan_box=270,1796,431,1894 size=700x426
2026-12-03 14:41:44 UTC  CROP  P17 P17_c01.jpg scan_box=686,1785,1068,1927 size=700x260
2026-12-03 14:41:45 UTC  CROP  P17 P17_c02.jpg scan_box=1165,1778,1358,1917 size=700x504
2026-12-03 14:41:45 UTC  CROP  P18 P18_c01.jpg scan_box=256,2046,449,2139 size=700x337
2026-12-03 14:41:45 UTC  CROP  P19 P19_c01.jpg scan_box=1059,2107,1304,2190 size=700x237
2026-12-03 14:41:45 UTC  CROP  P20 P20_c01.jpg scan_box=607,2198,894,2262 size=700x156
2026-12-03 14:41:45 UTC  CROP  P21 P21_c01.jpg scan_box=954,2180,1362,2264 size=700x144
2026-12-03 14:41:45 UTC  CROP  P24 P24_c01.jpg scan_box=306,2291,668,2342 size=700x99
2026-12-03 14:43:23 UTC  READINGS  places=15 letters=29 seen_sha256=411b32d7aecfa690be45212d48e295f63733951e92cc5df8a94394307fd09a80
2026-12-03 14:49:37 UTC  APPLY  places=15 changed=11 page_sha256=3c169315dbcbea69b0b6d1cf21d94cc8886e37fc30c22502fdb186cb661b286f answers_sha256=29c0586f4eac5797cf8cdbaec846c62096fb4ac7788d30acbf27928b78806279 unknown_commands=0
2026-12-03 14:49:37 UTC  DONE  all conditions hold
```
