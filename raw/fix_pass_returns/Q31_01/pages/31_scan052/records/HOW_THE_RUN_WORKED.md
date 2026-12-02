# How the run worked: Q31_01_31_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_01_31_052

Page: cote 31, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:51:08 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=23
2026-12-02 08:58:59 UTC  CROP  P03 P03_c01.jpg scan_box=194,141,269,200 size=700x551
2026-12-02 08:59:00 UTC  CROP  P04 P04_c01.jpg scan_box=274,98,840,161 size=700x78
2026-12-02 08:59:00 UTC  CROP  P04 P04_c02.jpg scan_box=759,103,1355,169 size=700x78
2026-12-02 08:59:00 UTC  CROP  P04 P04_c03.jpg scan_box=1325,107,1745,200 size=700x155
2026-12-02 08:59:00 UTC  CROP  P05 P05_c01.jpg scan_box=204,223,689,304 size=700x117
2026-12-02 08:59:00 UTC  CROP  P06 P06_c01.jpg scan_box=795,221,1048,303 size=700x227
2026-12-02 08:59:00 UTC  CROP  P08 P08_c01.jpg scan_box=297,379,539,491 size=700x324
2026-12-02 08:59:01 UTC  CROP  P08 P08_c02.jpg scan_box=579,524,794,651 size=700x413
2026-12-02 08:59:01 UTC  CROP  P09 P09_c01.jpg scan_box=879,400,1195,488 size=700x195
2026-12-02 08:59:01 UTC  CROP  P10 P10_c01.jpg scan_box=925,524,1466,597 size=700x94
2026-12-02 08:59:01 UTC  CROP  P11 P11_c01.jpg scan_box=1040,650,1421,746 size=700x176
2026-12-02 08:59:01 UTC  CROP  P11 P11_c02.jpg scan_box=1508,648,1710,757 size=700x378
2026-12-02 08:59:01 UTC  CROP  P13 P13_c01.jpg scan_box=693,866,1331,985 size=700x131
2026-12-02 08:59:02 UTC  CROP  P14 P14_c01.jpg scan_box=970,976,1236,1066 size=700x237
2026-12-02 08:59:02 UTC  CROP  P15 P15_c01.jpg scan_box=1288,960,1449,1047 size=700x378
2026-12-02 08:59:02 UTC  CROP  P16 P16_c01.jpg scan_box=260,1104,338,1188 size=650x700
2026-12-02 08:59:02 UTC  CROP  P18 P18_c01.jpg scan_box=892,1205,1041,1285 size=700x376
2026-12-02 08:59:02 UTC  CROP  P19 P19_c01.jpg scan_box=1049,1296,1265,1398 size=700x331
2026-12-02 08:59:02 UTC  CROP  P21 P21_c01.jpg scan_box=1351,1349,1532,1464 size=700x445
2026-12-02 08:59:03 UTC  CROP  P22 P22_c01.jpg scan_box=1641,1416,1729,1485 size=700x549
2026-12-02 08:59:59 UTC  CROP  P04 P04_c04.jpg scan_box=1079,149,1206,217 size=700x375
2026-12-02 09:00:51 UTC  READINGS  places=16 letters=31 seen_sha256=9313551ce576c1f8277cb6d19f7cf39e1c28ba2f624ff35eb57acfff21374b08
2026-12-02 09:03:55 UTC  APPLY  places=16 changed=5 page_sha256=1b7189ef61145cb0a2e0ee574ff178e2eea59a2159f5eb0dc062189c889227e0 answers_sha256=1c49a800d723dcaf71ba2c99787d5c3817b43b138ac98099bdfac5e9851a41b8 unknown_commands=0
2026-12-02 09:03:56 UTC  DONE  all conditions hold
2026-12-02 09:40:54 UTC  DONE  all conditions hold
```
