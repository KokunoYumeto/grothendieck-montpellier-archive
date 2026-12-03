# How the run worked: Q157x5_15_157-5_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_15_157-5_078

Page: cote 157-5, scan 78. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:27 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-03 16:07:29 UTC  CROP  P04 P04_c01.jpg scan_box=1283,440,1393,514 size=700x471
2026-12-03 16:07:30 UTC  CROP  P05 P05_c01.jpg scan_box=513,527,691,630 size=700x405
2026-12-03 16:07:30 UTC  CROP  P06 P06_c01.jpg scan_box=1317,726,1427,800 size=700x471
2026-12-03 16:07:30 UTC  CROP  P07 P07_c01.jpg scan_box=616,968,733,1032 size=700x383
2026-12-03 16:07:30 UTC  CROP  P09 P09_c01.jpg scan_box=473,1159,647,1242 size=700x334
2026-12-03 16:07:31 UTC  CROP  P10 P10_c01.jpg scan_box=849,1253,947,1311 size=700x414
2026-12-03 16:07:31 UTC  CROP  P11 P11_c01.jpg scan_box=1422,1318,1622,1402 size=700x294
2026-12-03 16:07:31 UTC  CROP  P12 P12_c01.jpg scan_box=581,1648,861,1732 size=700x210
2026-12-03 16:07:32 UTC  CROP  P13 P13_c01.jpg scan_box=1162,1592,1383,1664 size=700x228
2026-12-03 16:07:32 UTC  CROP  P13 P13_c02.jpg scan_box=301,1774,571,1865 size=700x236
2026-12-03 16:07:32 UTC  CROP  P14 P14_c01.jpg scan_box=1453,1614,1653,1724 size=700x385
2026-12-03 16:07:32 UTC  CROP  P14 P14_c02.jpg scan_box=1123,1610,1430,1756 size=700x333
2026-12-03 16:07:32 UTC  CROP  P15 P15_c01.jpg scan_box=1071,1840,1226,1947 size=700x483
2026-12-03 16:07:33 UTC  CROP  P16 P16_c01.jpg scan_box=289,2031,544,2127 size=700x264
2026-12-03 16:08:57 UTC  CROP  P14 P14_c03.jpg scan_box=1563,1656,1644,1718 size=700x536
2026-12-03 16:09:15 UTC  READINGS  places=12 letters=12 seen_sha256=e828d93e4647f3baad5eb3149cfbab58ff0021728e8bd86ec3717994b3886d4d
2026-12-03 16:11:36 UTC  APPLY  places=12 changed=11 page_sha256=fd1fb730b70d2b0ebcab3a0c6f88d66fc2c51897522ada07840d3ce20d6409c4 answers_sha256=b2368fe3eb424528a6792df9c617010579e68a1773c9939794c8402f2d5df695 unknown_commands=0
2026-12-03 16:11:36 UTC  DONE  all conditions hold
2026-12-03 16:24:06 UTC  DONE  all conditions hold
```
