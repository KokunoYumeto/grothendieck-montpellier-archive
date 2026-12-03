# How the run worked: Q156x8_22_156-8_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_22_156-8_110

Page: cote 156-8, scan 110. Written by tools/done.py from out/progress.log, 2026-12-03 12:46:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:37:02 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=18
2026-12-03 12:38:45 UTC  CROP  P01 P01_c01.jpg scan_box=1302,100,1374,192 size=548x700
2026-12-03 12:38:45 UTC  CROP  P02 P02_c01.jpg scan_box=1436,116,1614,199 size=700x326
2026-12-03 12:38:45 UTC  CROP  P03 P03_c01.jpg scan_box=292,299,526,394 size=700x284
2026-12-03 12:38:46 UTC  CROP  P04 P04_c01.jpg scan_box=1081,260,1169,353 size=662x700
2026-12-03 12:38:46 UTC  CROP  P06 P06_c01.jpg scan_box=284,395,619,499 size=700x217
2026-12-03 12:38:46 UTC  CROP  P07 P07_c01.jpg scan_box=625,479,1179,592 size=700x143
2026-12-03 12:38:46 UTC  CROP  P08 P08_c01.jpg scan_box=824,611,1006,741 size=700x500
2026-12-03 12:38:46 UTC  CROP  P09 P09_c01.jpg scan_box=1398,735,1547,827 size=700x432
2026-12-03 12:38:46 UTC  CROP  P10 P10_c01.jpg scan_box=863,961,1003,1093 size=700x660
2026-12-03 12:38:46 UTC  CROP  P11 P11_c01.jpg scan_box=1024,1126,1313,1333 size=700x501
2026-12-03 12:38:46 UTC  CROP  P12 P12_c01.jpg scan_box=1447,1303,1597,1421 size=700x551
2026-12-03 12:38:47 UTC  CROP  P14 P14_c01.jpg scan_box=759,1454,1119,1633 size=700x348
2026-12-03 12:38:47 UTC  CROP  P16 P16_c01.jpg scan_box=631,1986,768,2099 size=700x577
2026-12-03 12:40:12 UTC  READINGS  places=15 letters=28 seen_sha256=c1249c74b279b7bf4ceecc1edbffff764066691dcf2a215d32f676e37d2d09cc
2026-12-03 12:42:37 UTC  CROP  P06 P06_c02.jpg scan_box=746,355,1391,470 size=700x125
2026-12-03 12:42:37 UTC  CROP  P09 P09_c02.jpg scan_box=1152,730,1449,869 size=700x328
2026-12-03 12:42:37 UTC  CROP  P10 P10_c02.jpg scan_box=1011,919,1564,1080 size=700x204
2026-12-03 12:42:38 UTC  CROP  P11 P11_c02.jpg scan_box=491,1168,926,1360 size=700x309
2026-12-03 12:42:38 UTC  CROP  P13 P13_c01.jpg scan_box=315,1483,621,1641 size=700x361
2026-12-03 12:42:38 UTC  CROP  P16 P16_c02.jpg scan_box=784,1956,1303,2111 size=700x209
2026-12-03 12:44:12 UTC  CROP  P02 P02_c02.jpg scan_box=278,210,451,321 size=700x449
2026-12-03 12:46:11 UTC  APPLY  places=15 changed=9 page_sha256=0e506112c67cb75679d2b8f634e5767c703072d8ca6180566c1c8a1d9f7a6a60 answers_sha256=a17a68b119d49f3a097f37beed0c6409eeb5f5aa64134e58a5d53c9fe8d40047 unknown_commands=0
2026-12-03 12:46:11 UTC  DONE  all conditions hold
```
