# How the run worked: Q157x5_57_157-5_288

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_57_157-5_288

Page: cote 157-5, scan 288. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:18 UTC.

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
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:44 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=37
2026-12-03 15:50:15 UTC  CROP  P02 P02_c01.jpg scan_box=566,89,670,168 size=700x532
2026-12-03 15:50:15 UTC  CROP  P04 P04_c01.jpg scan_box=1042,173,1163,244 size=700x411
2026-12-03 15:50:15 UTC  CROP  P07 P07_c01.jpg scan_box=1201,320,1456,470 size=700x412
2026-12-03 15:50:15 UTC  CROP  P20 P20_c01.jpg scan_box=676,1236,823,1342 size=700x505
2026-12-03 15:50:16 UTC  CROP  P22 P22_c01.jpg scan_box=336,1447,456,1561 size=700x665 on=G03
2026-12-03 15:50:16 UTC  CROP  P24 P24_c01.jpg scan_box=580,1488,736,1599 size=700x498 on=G03
2026-12-03 15:50:16 UTC  CROP  P25 P25_c01.jpg scan_box=726,1465,865,1584 size=700x599 on=G03
2026-12-03 15:50:16 UTC  CROP  P29 P29_c01.jpg scan_box=479,1738,611,1845 size=700x567
2026-12-03 15:50:17 UTC  CROP  P30 P30_c01.jpg scan_box=737,1699,848,1791 size=700x580
2026-12-03 15:50:17 UTC  CROP  P31 P31_c01.jpg scan_box=849,1677,953,1765 size=700x592
2026-12-03 15:50:17 UTC  CROP  P32 P32_c01.jpg scan_box=988,1811,1267,1967 size=700x391
2026-12-03 15:50:18 UTC  CROP  P32 P32_c02.jpg scan_box=1418,1785,1631,1929 size=700x473
2026-12-03 15:52:31 UTC  CROP  P31 P31_c02.jpg scan_box=950,2213,1061,2290 size=700x486 on=G03
2026-12-03 15:52:31 UTC  CROP  P32 P32_c03.jpg scan_box=1231,1718,1635,1866 size=700x256
2026-12-03 15:52:54 UTC  READINGS  places=11 letters=11 seen_sha256=8ab92d9d8bc6b12cf14dc6aaae158de8ae1a2f32a8ccfbc74ccde411e52867d9
2026-12-03 15:55:30 UTC  CROP  X01 X01_c01.jpg scan_box=337,110,432,168 size=700x427 on=G01
2026-12-03 15:56:23 UTC  APPLY  places=11 changed=11 page_sha256=ffd65288c9ed4eb289565bbfd1abdba57e286e302614485b98e4f35b8e024bab answers_sha256=b0f862927437a4d964e7bcda62335064bc90aa38d3bceed574482b2c372b1a71 unknown_commands=0
2026-12-03 15:56:23 UTC  DONE  all conditions hold
2026-12-03 16:02:18 UTC  DONE  all conditions hold
```
