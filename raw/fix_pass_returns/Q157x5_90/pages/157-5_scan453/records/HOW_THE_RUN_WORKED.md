# How the run worked: Q157x5_90_157-5_453

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_90_157-5_453

Page: cote 157-5, scan 453. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:33:12 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=27
2026-12-03 15:34:14 UTC  CROP  P01 P01_c01.jpg scan_box=331,120,479,202 size=700x388
2026-12-03 15:34:15 UTC  CROP  P06 P06_c01.jpg scan_box=641,882,934,1098 size=700x516
2026-12-03 15:34:15 UTC  CROP  P06 P06_c02.jpg scan_box=1306,869,1545,964 size=700x278
2026-12-03 15:34:15 UTC  CROP  P07 P07_c01.jpg scan_box=275,1143,734,1243 size=700x153 on=G03
2026-12-03 15:34:16 UTC  CROP  P08 P08_c01.jpg scan_box=576,1148,957,1279 size=700x241 on=G03
2026-12-03 15:34:16 UTC  CROP  P09 P09_c01.jpg scan_box=444,1282,705,1399 size=700x314
2026-12-03 15:34:16 UTC  CROP  P10 P10_c01.jpg scan_box=806,1325,940,1439 size=700x596
2026-12-03 15:34:17 UTC  CROP  P12 P12_c01.jpg scan_box=260,1546,895,1723 size=700x195
2026-12-03 15:34:17 UTC  CROP  P13 P13_c01.jpg scan_box=922,1597,1054,1704 size=700x567
2026-12-03 15:34:17 UTC  CROP  P14 P14_c01.jpg scan_box=1040,1601,1195,1696 size=700x429
2026-12-03 15:34:17 UTC  CROP  P15 P15_c01.jpg scan_box=1499,1740,1683,1868 size=700x487 on=page.jpg
2026-12-03 15:34:18 UTC  CROP  P16 P16_c01.jpg scan_box=395,1822,775,1984 size=700x298
2026-12-03 15:34:18 UTC  CROP  P16 P16_c02.jpg scan_box=1104,1721,1577,1882 size=700x238
2026-12-03 15:34:18 UTC  CROP  P19 P19_c01.jpg scan_box=477,2105,618,2208 size=700x511
2026-12-03 15:34:19 UTC  CROP  P22 P22_c01.jpg scan_box=1040,2144,1121,2263 size=476x700
2026-12-03 15:34:19 UTC  CROP  P24 P24_c01.jpg scan_box=297,2247,522,2347 size=700x311
2026-12-03 15:34:19 UTC  CROP  P25 P25_c01.jpg scan_box=1129,2209,1263,2302 size=700x486
2026-12-03 15:34:19 UTC  CROP  P27 P27_c01.jpg scan_box=812,2273,1229,2354 size=700x136
2026-12-03 15:35:43 UTC  CROP  P15 P15_c02.jpg scan_box=1499,1608,1687,1728 size=700x447 on=page.jpg
2026-12-03 15:35:44 UTC  CROP  P15 P15_c03.jpg scan_box=239,1916,472,1999 size=700x249
2026-12-03 15:36:13 UTC  READINGS  places=15 letters=15 seen_sha256=53bdf614b625e31fb616102b88d048575e61f20e7333334ce4b3c6839234e5a6
2026-12-03 15:38:07 UTC  CROP  X01 X01_c01.jpg scan_box=237,456,407,585 size=700x531 on=G01
2026-12-03 15:40:03 UTC  APPLY  places=15 changed=14 page_sha256=f274f101f4d3b18c5ae1e8084a34304e8f73ec5ce10ae6517d87a5440be9f746 answers_sha256=ab94a37a17774f87d849cf5db3fd19c21ab2aece5f958904f1e41153448f3129 unknown_commands=0
2026-12-03 15:40:03 UTC  DONE  all conditions hold
2026-12-03 15:54:47 UTC  DONE  all conditions hold
```
