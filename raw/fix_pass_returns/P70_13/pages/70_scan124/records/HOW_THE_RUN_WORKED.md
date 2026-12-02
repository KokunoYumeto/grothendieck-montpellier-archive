# How the run worked: P70_13_70_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_13_70_124

Page: cote 70, scan 124. Written by tools/done.py from out/progress.log, 2026-12-02 08:12:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 5 |
| STROKE | 18 |

| confidence | places |
|---|---|
| high | 24 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 15 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:02:47 UTC  PLACES  places=27 pictures=4 his=0 placed_by_map=4
2026-12-02 08:04:13 UTC  CROP  P01 P01_c01.jpg scan_box=147,34,465,198 size=700x361
2026-12-02 08:04:13 UTC  CROP  P01 P01_c02.jpg scan_box=604,44,944,197 size=700x315
2026-12-02 08:04:13 UTC  CROP  P01 P01_c03.jpg scan_box=154,208,486,405 size=700x415
2026-12-02 08:04:13 UTC  CROP  P01 P01_c04.jpg scan_box=613,294,844,391 size=700x294
2026-12-02 08:04:13 UTC  CROP  P02 P02_c01.jpg scan_box=1207,217,1296,277 size=700x472
2026-12-02 08:04:14 UTC  CROP  P03 P03_c01.jpg scan_box=1378,212,1482,269 size=700x384
2026-12-02 08:04:14 UTC  CROP  P04 P04_c01.jpg scan_box=1288,268,1418,325 size=700x307
2026-12-02 08:04:14 UTC  CROP  P05 P05_c01.jpg scan_box=1259,384,1658,463 size=700x139
2026-12-02 08:04:14 UTC  CROP  P05 P05_c02.jpg scan_box=1182,465,1541,542 size=700x150
2026-12-02 08:04:14 UTC  CROP  P06 P06_c01.jpg scan_box=182,444,399,575 size=700x423
2026-12-02 08:04:14 UTC  CROP  P06 P06_c02.jpg scan_box=426,439,612,572 size=700x501
2026-12-02 08:04:14 UTC  CROP  P07 P07_c01.jpg scan_box=154,554,487,656 size=700x214
2026-12-02 08:04:15 UTC  CROP  P07 P07_c02.jpg scan_box=944,526,1220,653 size=700x322
2026-12-02 08:04:15 UTC  CROP  P08 P08_c01.jpg scan_box=982,664,1054,716 size=700x506 on=G04
2026-12-02 08:04:15 UTC  CROP  P09 P09_c01.jpg scan_box=1106,648,1182,719 size=700x654 on=G04
2026-12-02 08:04:15 UTC  CROP  P10 P10_c01.jpg scan_box=1120,715,1198,779 size=700x574 on=G04
2026-12-02 08:04:15 UTC  CROP  P11 P11_c01.jpg scan_box=1131,678,1189,728 size=700x603
2026-12-02 08:04:15 UTC  CROP  P12 P12_c01.jpg scan_box=1193,677,1248,728 size=700x649
2026-12-02 08:04:15 UTC  CROP  P13 P13_c01.jpg scan_box=1317,672,1384,729 size=700x596
2026-12-02 08:04:16 UTC  CROP  P14 P14_c01.jpg scan_box=1397,674,1462,725 size=700x549
2026-12-02 08:04:16 UTC  CROP  P16 P16_c01.jpg scan_box=1589,674,1666,726 size=700x473
2026-12-02 08:04:16 UTC  CROP  P17 P17_c01.jpg scan_box=1130,745,1193,807 size=700x689
2026-12-02 08:04:16 UTC  CROP  P18 P18_c01.jpg scan_box=1188,730,1250,810 size=542x700
2026-12-02 08:04:16 UTC  CROP  P19 P19_c01.jpg scan_box=1301,729,1388,807 size=700x628
2026-12-02 08:04:16 UTC  CROP  P20 P20_c01.jpg scan_box=1396,725,1465,804 size=611x700
2026-12-02 08:04:16 UTC  CROP  P21 P21_c01.jpg scan_box=1470,727,1573,798 size=700x483
2026-12-02 08:04:17 UTC  CROP  P23 P23_c01.jpg scan_box=1595,718,1666,792 size=672x700
2026-12-02 08:04:17 UTC  CROP  P24 P24_c01.jpg scan_box=1324,801,1406,883 size=700x700
2026-12-02 08:04:17 UTC  CROP  P25 P25_c01.jpg scan_box=1406,797,1465,882 size=486x700
2026-12-02 08:04:17 UTC  CROP  P26 P26_c01.jpg scan_box=1114,910,1190,977 size=700x617
2026-12-02 08:04:17 UTC  CROP  P27 P27_c01.jpg scan_box=1337,909,1443,980 size=700x469
2026-12-02 08:04:17 UTC  CROP  P26 P26_c02.jpg scan_box=1006,1006,1634,1134 size=700x143 on=page.jpg
2026-12-02 08:05:46 UTC  CROP  P07 P07_c03.jpg scan_box=1057,598,1148,653 size=700x423
2026-12-02 08:06:52 UTC  READINGS  places=27 letters=53 seen_sha256=b2f78032461dbcfafd841e78b07ff368815a93d5cae3b5cfff156b9d3995c71d
2026-12-02 08:10:00 UTC  APPLY  places=27 changed=10 page_sha256=630ef30c628dea29f4cbed0fe682f8b4486f843df433d391677a00e377175214 answers_sha256=85691b5bbd87d073d1bafddac787755e7442634f76ce7295f72cc86328cdc60c unknown_commands=0
2026-12-02 08:10:00 UTC  DONE  all conditions hold
2026-12-02 08:11:56 UTC  APPLY  places=27 changed=10 page_sha256=630ef30c628dea29f4cbed0fe682f8b4486f843df433d391677a00e377175214 answers_sha256=11162299cd1335bf910a93d8f7dce7400b69eb1d8b044310f319390e0fca9a62 unknown_commands=0
2026-12-02 08:11:56 UTC  DONE  all conditions hold
2026-12-02 08:12:48 UTC  DONE  all conditions hold
```
