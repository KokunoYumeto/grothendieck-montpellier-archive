# How the run worked: Q82_12_82_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q82_12_82_066

Page: cote 82, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 13:18:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 10 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:40 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=25
2026-12-02 12:56:20 UTC  CROP  P01 P01_c01.jpg scan_box=644,77,768,184 size=700x604
2026-12-02 12:56:21 UTC  CROP  P01 P01_c02.jpg scan_box=975,76,1465,183 size=700x153
2026-12-02 12:56:21 UTC  CROP  P03 P03_c01.jpg scan_box=788,208,1103,333 size=700x278
2026-12-02 12:56:21 UTC  CROP  P05 P05_c01.jpg scan_box=813,416,1173,541 size=700x243
2026-12-02 12:56:21 UTC  CROP  P06 P06_c01.jpg scan_box=926,543,1101,638 size=700x380
2026-12-02 12:56:22 UTC  CROP  P07 P07_c01.jpg scan_box=665,626,1007,758 size=700x270
2026-12-02 12:56:22 UTC  CROP  P07 P07_c02.jpg scan_box=1143,613,1673,759 size=700x193
2026-12-02 12:56:22 UTC  CROP  P08 P08_c01.jpg scan_box=325,818,940,985 size=700x190
2026-12-02 12:56:22 UTC  CROP  P08 P08_c02.jpg scan_box=930,832,1631,974 size=700x142
2026-12-02 12:56:23 UTC  CROP  P09 P09_c01.jpg scan_box=1476,940,1667,1029 size=700x326
2026-12-02 12:56:23 UTC  CROP  P09 P09_c02.jpg scan_box=342,1026,1152,1241 size=700x186
2026-12-02 12:56:23 UTC  CROP  P09 P09_c03.jpg scan_box=1152,1028,1586,1138 size=700x177
2026-12-02 12:56:23 UTC  CROP  P10 P10_c01.jpg scan_box=646,1141,900,1237 size=700x265
2026-12-02 12:56:23 UTC  CROP  P11 P11_c01.jpg scan_box=314,1220,455,1338 size=700x586
2026-12-02 12:56:24 UTC  CROP  P12 P12_c01.jpg scan_box=712,1413,1323,1532 size=700x136
2026-12-02 12:56:24 UTC  CROP  P14 P14_c01.jpg scan_box=830,1646,955,1720 size=700x414
2026-12-02 12:56:24 UTC  CROP  P15 P15_c01.jpg scan_box=997,1617,1159,1715 size=700x423
2026-12-02 12:56:24 UTC  CROP  P17 P17_c01.jpg scan_box=711,1882,1381,2004 size=700x127
2026-12-02 12:56:25 UTC  CROP  P19 P19_c01.jpg scan_box=1160,2022,1493,2155 size=700x280
2026-12-02 12:56:25 UTC  CROP  P21 P21_c01.jpg scan_box=1383,2126,1676,2244 size=700x282
2026-12-02 12:56:25 UTC  CROP  P22 P22_c01.jpg scan_box=533,2225,906,2303 size=700x146
2026-12-02 12:56:25 UTC  CROP  P23 P23_c01.jpg scan_box=1015,2202,1270,2294 size=700x253
2026-12-02 12:56:26 UTC  CROP  P24 P24_c01.jpg scan_box=1252,2198,1668,2291 size=700x156
2026-12-02 12:56:26 UTC  CROP  P25 P25_c01.jpg scan_box=663,2263,1042,2361 size=700x181
2026-12-02 12:56:26 UTC  CROP  P25 P25_c02.jpg scan_box=1039,2279,1194,2361 size=700x370
2026-12-02 12:59:49 UTC  CROP  P08 P08_c03.jpg scan_box=936,893,1240,967 size=700x170
2026-12-02 12:59:49 UTC  CROP  P12 P12_c02.jpg scan_box=360,1469,490,1545 size=700x409
2026-12-02 12:59:50 UTC  CROP  P21 P21_c02.jpg scan_box=1577,2121,1675,2268 size=467x700
2026-12-02 12:59:50 UTC  CROP  P25 P25_c03.jpg scan_box=893,2264,1035,2356 size=700x454
2026-12-02 13:01:13 UTC  READINGS  places=20 letters=40 seen_sha256=3bacbfbe40df48c353d88bea15a39a5d4139822b86a5fce960b72d10d4beb564
2026-12-02 13:09:44 UTC  CROP  X01 X01_c01.jpg scan_box=525,1739,714,1834 size=700x352 on=G04
2026-12-02 13:14:11 UTC  APPLY  places=20 changed=12 page_sha256=eb647d2c9460e7bb6f704e3b07b95ad0d586e15a12796f1200eb09372cbc47f8 answers_sha256=2f0f93d167b38b5bb820463f194462a083b9d451ea403ac43f873c4bb7e72788 unknown_commands=0
2026-12-02 13:14:11 UTC  DONE  all conditions hold
2026-12-02 13:18:11 UTC  DONE  all conditions hold
```
