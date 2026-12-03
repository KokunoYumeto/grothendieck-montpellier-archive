# How the run worked: Q157x5_91_157-5_456

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_91_157-5_456

Page: cote 157-5, scan 456. Written by tools/done.py from out/progress.log, 2026-12-03 15:08:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| mine | 16 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:04:22 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=34
2026-12-03 15:05:14 UTC  CROP  P02 P02_c01.jpg scan_box=1224,300,1407,404 size=700x398
2026-12-03 15:05:14 UTC  CROP  P04 P04_c01.jpg scan_box=446,668,594,740 size=700x341
2026-12-03 15:05:15 UTC  CROP  P05 P05_c01.jpg scan_box=652,592,808,728 size=700x610
2026-12-03 15:05:15 UTC  CROP  P06 P06_c01.jpg scan_box=817,641,1264,710 size=700x108
2026-12-03 15:05:15 UTC  CROP  P08 P08_c01.jpg scan_box=648,733,724,822 size=598x700
2026-12-03 15:05:15 UTC  CROP  P09 P09_c01.jpg scan_box=834,687,1206,794 size=700x201
2026-12-03 15:05:15 UTC  CROP  P10 P10_c01.jpg scan_box=1412,678,1672,766 size=700x237
2026-12-03 15:05:16 UTC  CROP  P11 P11_c01.jpg scan_box=659,825,974,911 size=700x191
2026-12-03 15:05:16 UTC  CROP  P13 P13_c01.jpg scan_box=1183,784,1444,878 size=700x252
2026-12-03 15:05:16 UTC  CROP  P19 P19_c01.jpg scan_box=276,1119,588,1234 size=700x258 on=G03
2026-12-03 15:05:16 UTC  CROP  P21 P21_c01.jpg scan_box=1078,1302,1166,1416 size=540x700
2026-12-03 15:05:16 UTC  CROP  P22 P22_c01.jpg scan_box=1235,1289,1368,1393 size=700x547
2026-12-03 15:05:17 UTC  CROP  P23 P23_c01.jpg scan_box=1428,1483,1554,1544 size=700x339
2026-12-03 15:05:17 UTC  CROP  P24 P24_c01.jpg scan_box=717,1574,1209,1681 size=700x152
2026-12-03 15:05:17 UTC  CROP  P25 P25_c01.jpg scan_box=1560,1503,1643,1610 size=543x700
2026-12-03 15:05:17 UTC  CROP  P26 P26_c01.jpg scan_box=273,1701,668,1816 size=700x204
2026-12-03 15:05:17 UTC  CROP  P27 P27_c01.jpg scan_box=785,1786,1004,1858 size=700x230
2026-12-03 15:05:18 UTC  CROP  P28 P28_c01.jpg scan_box=265,1889,404,1970 size=700x408
2026-12-03 15:05:18 UTC  CROP  P31 P31_c01.jpg scan_box=999,2017,1401,2089 size=700x125 on=G04
2026-12-03 15:05:18 UTC  CROP  X01 X01_c01.jpg scan_box=708,981,896,1098 size=700x436 on=G02
2026-12-03 15:05:18 UTC  CROP  X02 X02_c01.jpg scan_box=750,2131,901,2202 size=700x329 on=G04
2026-12-03 15:06:22 UTC  CROP  P27 P27_c02.jpg scan_box=927,1757,1043,1824 size=700x404
2026-12-03 15:06:57 UTC  READINGS  places=19 letters=19 seen_sha256=084d5d45e4a53867f0fc3bb0755b93398cdb9e9c39ba6878b7f8d9d0794e77df
2026-12-03 15:08:53 UTC  APPLY  places=19 changed=17 page_sha256=a475caf6d69007983b8da21f2f16e8a72b7f55197106d6e03345877137cbf53c answers_sha256=d840eb9047b5d5c8058320849232a883d8cefe13fdf377082be24394afb55364 unknown_commands=0
2026-12-03 15:08:53 UTC  DONE  all conditions hold
```
