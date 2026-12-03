# How the run worked: Q156x7_02_156-7_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_02_156-7_018

Page: cote 156-7, scan 18. Written by tools/done.py from out/progress.log, 2026-12-03 09:31:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 11 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 6 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:04:57 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=26
2026-12-03 09:06:08 UTC  CROP  P01 P01_c01.jpg scan_box=561,309,715,432 size=700x559
2026-12-03 09:06:08 UTC  CROP  P02 P02_c01.jpg scan_box=965,222,1068,284 size=700x421
2026-12-03 09:06:08 UTC  CROP  P03 P03_c01.jpg scan_box=844,307,937,435 size=509x700
2026-12-03 09:06:08 UTC  CROP  P04 P04_c01.jpg scan_box=955,427,1054,491 size=700x453
2026-12-03 09:06:08 UTC  CROP  P05 P05_c01.jpg scan_box=763,511,839,635 size=429x700
2026-12-03 09:06:09 UTC  CROP  P06 P06_c01.jpg scan_box=284,779,480,877 size=700x350
2026-12-03 09:06:09 UTC  CROP  P07 P07_c01.jpg scan_box=278,871,510,955 size=700x253
2026-12-03 09:06:09 UTC  CROP  P10 P10_c01.jpg scan_box=297,1026,612,1110 size=700x187
2026-12-03 09:06:09 UTC  CROP  P11 P11_c01.jpg scan_box=653,1144,1068,1226 size=700x138
2026-12-03 09:06:09 UTC  CROP  P13 P13_c01.jpg scan_box=997,1232,1181,1311 size=700x301 on=G03
2026-12-03 09:06:09 UTC  CROP  P14 P14_c01.jpg scan_box=965,1302,1123,1391 size=700x394 on=G03
2026-12-03 09:06:09 UTC  CROP  P15 P15_c01.jpg scan_box=1516,1498,1662,1563 size=700x312
2026-12-03 09:06:10 UTC  CROP  P15 P15_c02.jpg scan_box=1019,1460,1112,1597 size=475x700
2026-12-03 09:06:10 UTC  CROP  P16 P16_c01.jpg scan_box=1067,1605,1298,1719 size=700x345
2026-12-03 09:06:10 UTC  CROP  P18 P18_c01.jpg scan_box=933,1753,1137,1861 size=700x371
2026-12-03 09:06:10 UTC  CROP  P21 P21_c01.jpg scan_box=1071,1824,1278,1894 size=700x237
2026-12-03 09:06:10 UTC  CROP  P22 P22_c01.jpg scan_box=1440,1831,1538,1884 size=700x379
2026-12-03 09:06:10 UTC  CROP  P23 P23_c01.jpg scan_box=317,1973,395,2032 size=700x529
2026-12-03 09:06:11 UTC  CROP  P24 P24_c01.jpg scan_box=523,1930,765,2012 size=700x237
2026-12-03 09:06:11 UTC  CROP  P25 P25_c01.jpg scan_box=1247,1884,1377,1962 size=700x420
2026-12-03 09:06:11 UTC  CROP  P28 P28_c01.jpg scan_box=695,2103,849,2194 size=700x414
2026-12-03 09:06:11 UTC  CROP  P30 P30_c01.jpg scan_box=21,1444,413,1661 size=700x388
2026-12-03 09:06:11 UTC  CROP  P30 P30_c02.jpg scan_box=16,1580,343,1817 size=700x507
2026-12-03 09:06:11 UTC  CROP  P31 P31_c01.jpg scan_box=17,1769,343,2193 size=538x700
2026-12-03 09:08:16 UTC  READINGS  places=25 letters=46 seen_sha256=f13e2558ae76ae656915701ab2507e2b10679993c7895675c18f49a36d5e1053
2026-12-03 09:09:27 UTC  CROP  P16 P16_c02.jpg scan_box=1149,1642,1284,1746 size=700x539
2026-12-03 09:09:27 UTC  CROP  P31 P31_c02.jpg scan_box=187,1828,306,1930 size=700x600 on=M01
2026-12-03 09:09:27 UTC  CROP  X01 X01_c01.jpg scan_box=718,1015,862,1108 size=700x452 on=G02
2026-12-03 09:09:27 UTC  CROP  P30 P30_c03.jpg scan_box=25,1566,182,1657 size=700x406 on=M01
2026-12-03 09:13:31 UTC  APPLY  places=25 changed=17 page_sha256=6dfe601c956c6a77ad7a6234529f0da4fc56adc927efa95f27b1def46d31c64b answers_sha256=7669504ef0d8075fb0a02ea4aca23b7b9a59f17dcb17139ecc44e48a05aa6bcf unknown_commands=0
2026-12-03 09:13:31 UTC  DONE  all conditions hold
2026-12-03 09:31:42 UTC  DONE  all conditions hold
```
