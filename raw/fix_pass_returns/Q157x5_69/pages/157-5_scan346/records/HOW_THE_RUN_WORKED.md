# How the run worked: Q157x5_69_157-5_346

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_69_157-5_346

Page: cote 157-5, scan 346. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:41:07 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=13
2026-12-03 15:42:16 UTC  CROP  P01 P01_c01.jpg scan_box=496,126,1093,233 size=700x125
2026-12-03 15:42:16 UTC  CROP  P01 P01_c02.jpg scan_box=239,245,927,372 size=700x129
2026-12-03 15:42:16 UTC  CROP  P03 P03_c01.jpg scan_box=394,452,578,579 size=700x483
2026-12-03 15:42:16 UTC  CROP  P04 P04_c01.jpg scan_box=1447,413,1671,527 size=700x356
2026-12-03 15:42:17 UTC  CROP  P05 P05_c01.jpg scan_box=1079,644,1467,794 size=700x271
2026-12-03 15:42:17 UTC  CROP  P06 P06_c01.jpg scan_box=725,896,1652,1022 size=700x95
2026-12-03 15:42:17 UTC  CROP  P07 P07_c01.jpg scan_box=764,1623,948,1743 size=700x457
2026-12-03 15:42:18 UTC  CROP  P08 P08_c01.jpg scan_box=603,1735,1004,1899 size=700x286
2026-12-03 15:42:18 UTC  CROP  P08 P08_c02.jpg scan_box=1236,1704,1672,1886 size=700x292
2026-12-03 15:42:18 UTC  CROP  P09 P09_c01.jpg scan_box=836,1880,965,1973 size=700x505
2026-12-03 15:42:18 UTC  CROP  P11 P11_c01.jpg scan_box=752,2138,949,2238 size=700x355
2026-12-03 15:42:19 UTC  CROP  P12 P12_c01.jpg scan_box=1208,2183,1281,2257 size=691x700
2026-12-03 15:42:19 UTC  CROP  P14 P14_c01.jpg scan_box=11,358,578,901 size=700x670 on=page.jpg
2026-12-03 15:42:19 UTC  CROP  P14 P14_c02.jpg scan_box=7,805,446,1412 size=506x700 on=page.jpg
2026-12-03 15:44:55 UTC  READINGS  places=11 letters=11 seen_sha256=d1a72813e67ad97236119fe0e870b4602fa3e9e584a3068540ffabf4256362cc
2026-12-03 15:47:06 UTC  CROP  X01 X01_c01.jpg scan_box=827,907,1159,1014 size=700x226 on=G02
2026-12-03 15:48:13 UTC  APPLY  places=11 changed=11 page_sha256=3413ca349bef52323be4a1ccd1e8482faf887085035fcf41c964a67dfc14d0ed answers_sha256=521cc97b58f08c3188bfa4efdbdb117a2d052c0e70b2206fbcedc14ae10f2575 unknown_commands=0
2026-12-03 15:48:13 UTC  DONE  all conditions hold
2026-12-03 16:04:16 UTC  DONE  all conditions hold
```
