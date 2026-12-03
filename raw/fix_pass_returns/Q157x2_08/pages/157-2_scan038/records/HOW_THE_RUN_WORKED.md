# How the run worked: Q157x2_08_157-2_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_08_157-2_038

Page: cote 157-2, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:55 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-03 15:40:53 UTC  CROP  P01 P01_c01.jpg scan_box=892,256,991,322 size=700x467
2026-12-03 15:40:54 UTC  CROP  P01 P01_c02.jpg scan_box=588,242,746,294 size=700x230
2026-12-03 15:40:55 UTC  CROP  P03 P03_c01.jpg scan_box=1480,480,1610,550 size=700x377
2026-12-03 15:40:55 UTC  CROP  P04 P04_c01.jpg scan_box=334,604,524,676 size=700x265
2026-12-03 15:40:55 UTC  CROP  P05 P05_c01.jpg scan_box=676,680,957,761 size=700x202
2026-12-03 15:40:56 UTC  CROP  P06 P06_c01.jpg scan_box=227,809,544,908 size=700x219
2026-12-03 15:40:56 UTC  CROP  P08 P08_c01.jpg scan_box=1360,700,1618,841 size=700x383
2026-12-03 15:40:57 UTC  CROP  P09 P09_c01.jpg scan_box=881,992,1088,1069 size=700x260
2026-12-03 15:40:57 UTC  CROP  P10 P10_c01.jpg scan_box=325,1069,862,1168 size=700x129
2026-12-03 15:40:57 UTC  CROP  P11 P11_c01.jpg scan_box=873,1105,1008,1155 size=700x259 on=G03
2026-12-03 15:40:57 UTC  CROP  P12 P12_c01.jpg scan_box=1194,1070,1274,1165 size=589x700 on=G03
2026-12-03 15:40:58 UTC  CROP  P13 P13_c01.jpg scan_box=994,1348,1462,1476 size=700x191
2026-12-03 15:40:58 UTC  CROP  P14 P14_c01.jpg scan_box=21,677,387,1206 size=484x700 on=G02
2026-12-03 15:42:10 UTC  CROP  P01 P01_c03.jpg scan_box=1004,237,1236,300 size=700x190
2026-12-03 15:42:10 UTC  CROP  P13 P13_c02.jpg scan_box=435,1925,818,2057 size=700x241
2026-12-03 15:42:10 UTC  CROP  P04 P04_c02.jpg scan_box=215,163,623,263 size=700x172 on=page.jpg
2026-12-03 15:43:05 UTC  READINGS  places=12 letters=12 seen_sha256=c2c58b1bdab2ef19e4d807965f140bab827f595b3f187232a8836df0ceffb300
2026-12-03 15:44:11 UTC  CROP  P14 P14_c02.jpg scan_box=168,588,415,806 size=700x618 on=G02
2026-12-03 15:44:12 UTC  CROP  X01 X01_c01.jpg scan_box=226,460,312,508 size=700x391 on=G02
2026-12-03 15:46:46 UTC  APPLY  places=12 changed=12 page_sha256=861821dad902d900fffb9853d1c55e6adae8d88a167ddd283e1db97a445491a4 answers_sha256=3ca14012e857ed8792d0d2b6bb9ffa7f226f441cb8f6207b70ad3ab35682f3a9 unknown_commands=0
2026-12-03 15:46:46 UTC  DONE  all conditions hold
```
