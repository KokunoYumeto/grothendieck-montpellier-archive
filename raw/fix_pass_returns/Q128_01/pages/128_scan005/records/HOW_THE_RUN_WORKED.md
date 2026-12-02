# How the run worked: Q128_01_128_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_01_128_005

Page: cote 128, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:37 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=26
2026-12-02 13:04:58 UTC  CROP  P04 P04_c01.jpg scan_box=858,451,1024,534 size=700x350
2026-12-02 13:04:58 UTC  CROP  P05 P05_c01.jpg scan_box=632,874,1032,966 size=700x161
2026-12-02 13:04:59 UTC  CROP  P05 P05_c02.jpg scan_box=1011,786,1178,843 size=700x239
2026-12-02 13:05:00 UTC  CROP  P06 P06_c01.jpg scan_box=624,1050,926,1149 size=700x229 on=G03
2026-12-02 13:05:00 UTC  CROP  P07 P07_c01.jpg scan_box=905,941,1391,1062 size=700x174
2026-12-02 13:05:00 UTC  CROP  P07 P07_c02.jpg scan_box=1392,941,1665,1045 size=700x267
2026-12-02 13:05:01 UTC  CROP  P10 P10_c01.jpg scan_box=1151,1190,1414,1277 size=700x232
2026-12-02 13:05:01 UTC  CROP  P14 P14_c01.jpg scan_box=1431,1317,1669,1435 size=700x347
2026-12-02 13:05:01 UTC  CROP  P15 P15_c01.jpg scan_box=178,1316,750,1513 size=700x241
2026-12-02 13:05:02 UTC  CROP  P15 P15_c02.jpg scan_box=81,1502,735,1684 size=700x195
2026-12-02 13:05:02 UTC  CROP  P24 P24_c01.jpg scan_box=489,2068,938,2136 size=700x106
2026-12-02 13:05:03 UTC  CROP  P25 P25_c01.jpg scan_box=1409,2076,1667,2139 size=700x171
2026-12-02 13:05:03 UTC  CROP  P26 P26_c01.jpg scan_box=1187,2088,1409,2141 size=700x167
2026-12-02 13:05:04 UTC  CROP  P27 P27_c01.jpg scan_box=19,973,311,1153 size=700x432 on=G03
2026-12-02 13:05:04 UTC  CROP  P28 P28_c01.jpg scan_box=71,1149,407,1251 size=700x213 on=G03
2026-12-02 13:05:04 UTC  CROP  P18 P18_c01.jpg scan_box=749,1729,1016,1818 size=700x233
2026-12-02 13:07:57 UTC  READINGS  places=13 letters=26 seen_sha256=e7f6ec8b7020419664a23e0c0d09fa9a6e5a3f83ea31d193476bb25aacffb626
2026-12-02 13:09:36 UTC  CROP  P25 P25_c02.jpg scan_box=956,2096,1254,2148 size=700x122
2026-12-02 13:09:36 UTC  CROP  P28 P28_c02.jpg scan_box=326,2057,664,2144 size=700x180 on=G05
2026-12-02 13:10:21 UTC  CROP  P07 P07_c03.jpg scan_box=1079,940,1140,1001 size=700x700
2026-12-02 13:10:45 UTC  CROP  X01 X01_c01.jpg scan_box=430,2071,499,2130 size=700x599 on=G05
2026-12-02 13:12:56 UTC  APPLY  places=13 changed=4 page_sha256=8a92c93c4acd9c49cb377a92253458612cf71fab3b4e2f7699884a87cdd2f72f answers_sha256=8141b5b201b048612081dd39472cf82002411c49d83361827a92174fe7b25940 unknown_commands=0
2026-12-02 13:12:57 UTC  DONE  all conditions hold
2026-12-02 13:27:08 UTC  DONE  all conditions hold
2026-12-02 13:28:26 UTC  DONE  all conditions hold
```
