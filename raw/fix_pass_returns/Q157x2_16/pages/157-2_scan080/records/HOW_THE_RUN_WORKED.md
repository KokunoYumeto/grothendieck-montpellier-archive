# How the run worked: Q157x2_16_157-2_080

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_16_157-2_080

Page: cote 157-2, scan 80. Written by tools/done.py from out/progress.log, 2026-12-03 16:08:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:08 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=18
2026-12-03 15:49:30 UTC  CROP  P01 P01_c01.jpg scan_box=526,85,723,173 size=700x313
2026-12-03 15:49:31 UTC  CROP  P02 P02_c01.jpg scan_box=421,168,737,272 size=700x230
2026-12-03 15:49:31 UTC  CROP  P04 P04_c01.jpg scan_box=562,301,847,419 size=700x290
2026-12-03 15:49:31 UTC  CROP  P07 P07_c01.jpg scan_box=1515,456,1637,536 size=700x459
2026-12-03 15:49:32 UTC  CROP  P08 P08_c01.jpg scan_box=287,630,610,743 size=700x245
2026-12-03 15:49:32 UTC  CROP  P09 P09_c01.jpg scan_box=1489,536,1660,626 size=700x368
2026-12-03 15:49:32 UTC  CROP  P11 P11_c01.jpg scan_box=815,641,1425,748 size=700x123
2026-12-03 15:49:33 UTC  CROP  P12 P12_c01.jpg scan_box=756,1123,1317,1259 size=700x170
2026-12-03 15:49:33 UTC  CROP  P13 P13_c01.jpg scan_box=960,1296,1089,1406 size=700x597
2026-12-03 15:49:33 UTC  CROP  P13 P13_c02.jpg scan_box=796,1476,900,1581 size=693x700
2026-12-03 15:49:34 UTC  CROP  P13 P13_c03.jpg scan_box=1325,1473,1585,1577 size=700x280
2026-12-03 15:49:34 UTC  CROP  P15 P15_c01.jpg scan_box=980,1652,1407,1768 size=700x190
2026-12-03 15:49:35 UTC  CROP  P16 P16_c01.jpg scan_box=877,1891,1163,2127 size=700x578
2026-12-03 15:49:35 UTC  CROP  P16 P16_c02.jpg scan_box=1148,1983,1655,2110 size=700x175
2026-12-03 15:49:36 UTC  CROP  P17 P17_c01.jpg scan_box=1445,2198,1651,2283 size=700x289
2026-12-03 15:49:36 UTC  CROP  P18 P18_c01.jpg scan_box=290,2273,754,2353 size=700x121
2026-12-03 15:51:23 UTC  READINGS  places=12 letters=12 seen_sha256=d811022fb82f541b3ad6e3a61a80b831c862b30eb29791cd94d0552c99e3e034
2026-12-03 15:53:53 UTC  APPLY  places=12 changed=9 page_sha256=44990aa073fdc32daac2dd2c27c001ec7bdf47a2cac7bbca31f7e84099d3aace answers_sha256=7eb58da0fb68ba99463bfe65073025b6f3de80022bf1a33dfbe0c840f3e321a4 unknown_commands=0
2026-12-03 15:53:53 UTC  DONE  all conditions hold
2026-12-03 16:08:07 UTC  DONE  all conditions hold
```
