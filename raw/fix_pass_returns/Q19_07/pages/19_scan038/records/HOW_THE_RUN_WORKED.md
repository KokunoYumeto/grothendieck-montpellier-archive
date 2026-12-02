# How the run worked: Q19_07_19_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_07_19_038

Page: cote 19, scan 38. Written by tools/done.py from out/progress.log, 2026-12-02 12:45:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 10 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 11 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 24 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:47 UTC  PLACES  places=33 pictures=6 his=0 placed_by_map=47
2026-12-02 12:08:17 UTC  CROP  P01 P01_c01.jpg scan_box=705,79,777,154 size=672x700
2026-12-02 12:08:18 UTC  CROP  P02 P02_c01.jpg scan_box=781,94,866,148 size=700x445
2026-12-02 12:08:18 UTC  CROP  P03 P03_c01.jpg scan_box=1041,96,1260,148 size=700x166
2026-12-02 12:08:18 UTC  CROP  P04 P04_c01.jpg scan_box=1239,49,1557,113 size=700x141
2026-12-02 12:08:18 UTC  CROP  P06 P06_c01.jpg scan_box=321,265,368,339 size=445x700
2026-12-02 12:08:18 UTC  CROP  P07 P07_c01.jpg scan_box=365,254,469,335 size=700x545
2026-12-02 12:08:19 UTC  CROP  P08 P08_c01.jpg scan_box=1265,243,1345,308 size=700x569
2026-12-02 12:08:19 UTC  CROP  P09 P09_c01.jpg scan_box=1345,258,1440,306 size=700x354
2026-12-02 12:08:19 UTC  CROP  P11 P11_c01.jpg scan_box=794,321,1198,376 size=700x95
2026-12-02 12:08:19 UTC  CROP  P12 P12_c01.jpg scan_box=1319,319,1403,365 size=700x383
2026-12-02 12:08:19 UTC  CROP  P13 P13_c01.jpg scan_box=1410,318,1481,372 size=700x532
2026-12-02 12:08:19 UTC  CROP  P14 P14_c01.jpg scan_box=848,499,1047,581 size=700x288
2026-12-02 12:08:20 UTC  CROP  P15 P15_c01.jpg scan_box=683,591,767,646 size=700x458
2026-12-02 12:08:20 UTC  CROP  P17 P17_c01.jpg scan_box=1140,571,1292,629 size=700x267
2026-12-02 12:08:20 UTC  CROP  P18 P18_c01.jpg scan_box=401,640,533,712 size=700x382
2026-12-02 12:08:20 UTC  CROP  P21 P21_c01.jpg scan_box=1133,621,1408,687 size=700x168
2026-12-02 12:08:20 UTC  CROP  P22 P22_c01.jpg scan_box=521,728,660,793 size=700x327
2026-12-02 12:08:20 UTC  CROP  P23 P23_c01.jpg scan_box=788,716,905,781 size=700x389
2026-12-02 12:08:21 UTC  CROP  P24 P24_c01.jpg scan_box=492,890,578,950 size=700x488
2026-12-02 12:08:21 UTC  CROP  P25 P25_c01.jpg scan_box=1305,835,1404,914 size=700x559
2026-12-02 12:08:21 UTC  CROP  P28 P28_c01.jpg scan_box=1214,931,1330,1003 size=700x434
2026-12-02 12:08:21 UTC  CROP  P28 P28_c02.jpg scan_box=1409,991,1628,1072 size=700x259
2026-12-02 12:08:21 UTC  CROP  P29 P29_c01.jpg scan_box=448,1068,799,1143 size=700x150
2026-12-02 12:08:21 UTC  CROP  P29 P29_c02.jpg scan_box=1045,1137,1198,1252 size=700x526
2026-12-02 12:08:22 UTC  CROP  P30 P30_c01.jpg scan_box=460,1298,586,1365 size=700x372
2026-12-02 12:08:22 UTC  CROP  P34 P34_c01.jpg scan_box=1225,1337,1486,1417 size=700x215
2026-12-02 12:08:22 UTC  CROP  P38 P38_c01.jpg scan_box=577,1511,774,1572 size=700x217
2026-12-02 12:08:22 UTC  CROP  P39 P39_c01.jpg scan_box=1392,1633,1608,1698 size=700x211
2026-12-02 12:08:22 UTC  CROP  P40 P40_c01.jpg scan_box=1368,1727,1469,1787 size=700x416
2026-12-02 12:08:22 UTC  CROP  P41 P41_c01.jpg scan_box=405,1829,601,1887 size=700x207
2026-12-02 12:08:23 UTC  CROP  P42 P42_c01.jpg scan_box=853,1810,1112,1867 size=700x154
2026-12-02 12:08:23 UTC  CROP  P43 P43_c01.jpg scan_box=1189,1871,1326,1933 size=700x317
2026-12-02 12:08:23 UTC  CROP  P46 P46_c01.jpg scan_box=833,2015,1016,2076 size=700x233
2026-12-02 12:08:23 UTC  CROP  X01 X01_c01.jpg scan_box=685,1958,957,2039 size=700x208 on=G06
2026-12-02 12:09:14 UTC  CROP  P14 P14_c02.jpg scan_box=1383,444,1501,535 size=700x540
2026-12-02 12:09:14 UTC  CROP  X02 X02_c01.jpg scan_box=544,334,648,386 size=700x350 on=G01
2026-12-02 12:10:46 UTC  READINGS  places=33 letters=65 seen_sha256=f7fd2b9e7ee60a308cf24c8859b8eca10e2b8ee2e95c8c9bff8d778d201430cb
2026-12-02 12:13:05 UTC  CROP  P14 P14_c03.jpg scan_box=1559,465,1635,505 size=700x368 on=G02
2026-12-02 12:17:04 UTC  APPLY  places=33 changed=18 page_sha256=a5056fc9fbc8d896e2cfad3f470658a6fb9c7498e38cae692f3e765e9aab124d answers_sha256=5ecd65dcfea3fc65801f8747c1ada66c48043c1fbbdf948cf9d96ab911fea460 unknown_commands=1
2026-12-02 12:17:04 UTC  DONE  all conditions hold
2026-12-02 12:17:30 UTC  DONE  all conditions hold
2026-12-02 12:45:38 UTC  DONE  all conditions hold
```
