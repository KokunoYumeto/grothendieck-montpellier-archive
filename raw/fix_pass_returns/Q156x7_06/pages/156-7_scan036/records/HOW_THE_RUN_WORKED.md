# How the run worked: Q156x7_06_156-7_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_06_156-7_036

Page: cote 156-7, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 19:29:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 5 |
| SENSE | 3 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:25:22 UTC  PLACES  places=25 pictures=6 his=1 placed_by_map=31
2026-12-03 19:26:08 UTC  CROP  P01 P01_c01.jpg scan_box=476,26,706,153 size=700x387
2026-12-03 19:26:08 UTC  CROP  P04 P04_c01.jpg scan_box=848,452,930,543 size=631x700
2026-12-03 19:26:08 UTC  CROP  P05 P05_c01.jpg scan_box=468,568,666,662 size=700x332
2026-12-03 19:26:08 UTC  CROP  P06 P06_c01.jpg scan_box=1161,533,1312,640 size=700x496
2026-12-03 19:26:09 UTC  CROP  P08 P08_c01.jpg scan_box=321,797,690,879 size=700x156
2026-12-03 19:26:09 UTC  CROP  P09 P09_c01.jpg scan_box=1058,746,1255,834 size=700x313
2026-12-03 19:26:09 UTC  CROP  P10 P10_c01.jpg scan_box=665,871,819,962 size=700x414
2026-12-03 19:26:09 UTC  CROP  P11 P11_c01.jpg scan_box=1026,846,1331,929 size=700x190
2026-12-03 19:26:09 UTC  CROP  P12 P12_c01.jpg scan_box=1463,803,1662,916 size=700x397
2026-12-03 19:26:09 UTC  CROP  P12 P12_c02.jpg scan_box=299,966,518,1114 size=700x473
2026-12-03 19:26:09 UTC  CROP  P13 P13_c01.jpg scan_box=544,960,791,1071 size=700x315
2026-12-03 19:26:10 UTC  CROP  P15 P15_c01.jpg scan_box=796,1037,1309,1147 size=700x150
2026-12-03 19:26:10 UTC  CROP  P16 P16_c01.jpg scan_box=1153,1165,1279,1266 size=700x561
2026-12-03 19:26:10 UTC  CROP  P17 P17_c01.jpg scan_box=882,1155,1653,1264 size=700x99
2026-12-03 19:26:10 UTC  CROP  P18 P18_c01.jpg scan_box=314,1373,1123,1497 size=700x107
2026-12-03 19:26:10 UTC  CROP  P19 P19_c01.jpg scan_box=312,1512,441,1593 size=700x440
2026-12-03 19:26:10 UTC  CROP  P20 P20_c01.jpg scan_box=1114,1428,1213,1510 size=700x580
2026-12-03 19:26:46 UTC  CROP  P21 P21_c01.jpg scan_box=1284,1514,1621,1638 size=700x258
2026-12-03 19:26:46 UTC  CROP  P23 P23_c01.jpg scan_box=357,1988,452,2070 size=700x604
2026-12-03 19:26:46 UTC  CROP  P24 P24_c01.jpg scan_box=1193,1916,1629,2024 size=700x173
2026-12-03 19:26:46 UTC  CROP  P25 P25_c01.jpg scan_box=387,2064,511,2157 size=700x525
2026-12-03 19:26:46 UTC  CROP  P26 P26_c01.jpg scan_box=518,2080,680,2142 size=700x268
2026-12-03 19:26:47 UTC  CROP  P27 P27_c01.jpg scan_box=1079,2120,1163,2199 size=700x658
2026-12-03 19:26:47 UTC  CROP  P29 P29_c01.jpg scan_box=409,2211,522,2279 size=700x421
2026-12-03 19:26:47 UTC  CROP  P30 P30_c01.jpg scan_box=853,2203,948,2284 size=700x597
2026-12-03 19:26:47 UTC  CROP  P31 P31_c01.jpg scan_box=1243,2180,1647,2272 size=700x159
2026-12-03 19:27:27 UTC  READINGS  places=25 letters=49 seen_sha256=28a71aabdf13cf4d4ca5e920bf164499832340f1bbf76b8893115f9ab5a8221c
2026-12-03 19:28:20 UTC  CROP  P18 P18_c02.jpg scan_box=432,1343,877,1456 size=700x178
2026-12-03 19:28:20 UTC  CROP  P21 P21_c02.jpg scan_box=1079,1539,1287,1652 size=700x380
2026-12-03 19:28:20 UTC  CROP  P20 P20_c02.jpg scan_box=1262,1430,1594,1515 size=700x179
2026-12-03 19:29:11 UTC  APPLY  places=25 changed=12 page_sha256=74f8dd1ca469ab00f19986ecfcf9c42898cb085a84ddb71b5d9ba5eb7ef28934 answers_sha256=1f0661b0fc66a8e92b6d02a091ea319a20689d1b43e318bc446a14d1cb986b11 unknown_commands=0
2026-12-03 19:29:11 UTC  DONE  all conditions hold
```
