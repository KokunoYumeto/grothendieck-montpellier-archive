# How the run worked: Q56_07_56_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_07_56_016

Page: cote 56, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 18 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:32:41 UTC  PLACES  places=23 pictures=7 his=0 placed_by_map=29
2026-12-02 12:36:19 UTC  CROP  P01 P01_c01.jpg scan_box=1605,22,1670,75 size=700x571
2026-12-02 12:36:19 UTC  CROP  P05 P05_c01.jpg scan_box=941,302,1284,403 size=700x206
2026-12-02 12:36:19 UTC  CROP  P06 P06_c01.jpg scan_box=1485,338,1540,384 size=700x585
2026-12-02 12:36:20 UTC  CROP  P07 P07_c01.jpg scan_box=745,409,1194,461 size=700x81
2026-12-02 12:36:20 UTC  CROP  P08 P08_c01.jpg scan_box=254,478,310,526 size=700x600
2026-12-02 12:36:20 UTC  CROP  P09 P09_c01.jpg scan_box=315,479,391,529 size=700x461
2026-12-02 12:36:20 UTC  CROP  P10 P10_c01.jpg scan_box=837,480,915,530 size=700x449
2026-12-02 12:36:21 UTC  CROP  P11 P11_c01.jpg scan_box=1467,551,1531,610 size=700x645
2026-12-02 12:36:21 UTC  CROP  P12 P12_c01.jpg scan_box=257,618,416,674 size=700x247
2026-12-02 12:36:21 UTC  CROP  P13 P13_c01.jpg scan_box=1116,619,1369,670 size=700x141
2026-12-02 12:36:21 UTC  CROP  P14 P14_c01.jpg scan_box=1426,656,1673,741 size=700x241
2026-12-02 12:36:22 UTC  CROP  P15 P15_c01.jpg scan_box=912,900,1053,957 size=700x283
2026-12-02 12:36:22 UTC  CROP  P16 P16_c01.jpg scan_box=353,1041,502,1093 size=700x244
2026-12-02 12:36:22 UTC  CROP  P17 P17_c01.jpg scan_box=875,1048,939,1096 size=700x525
2026-12-02 12:36:22 UTC  CROP  P18 P18_c01.jpg scan_box=958,1040,1096,1100 size=700x304
2026-12-02 12:36:23 UTC  CROP  P19 P19_c01.jpg scan_box=1466,1043,1540,1094 size=700x482
2026-12-02 12:36:23 UTC  CROP  P20 P20_c01.jpg scan_box=468,1117,566,1165 size=700x343
2026-12-02 12:36:23 UTC  CROP  P21 P21_c01.jpg scan_box=1504,1114,1604,1175 size=700x427
2026-12-02 12:36:23 UTC  CROP  P22 P22_c01.jpg scan_box=1390,1157,1526,1242 size=700x438
2026-12-02 12:36:24 UTC  CROP  P23 P23_c01.jpg scan_box=1577,1183,1669,1237 size=700x411
2026-12-02 12:36:24 UTC  CROP  P24 P24_c01.jpg scan_box=396,1221,582,1315 size=700x354
2026-12-02 12:36:24 UTC  CROP  P26 P26_c01.jpg scan_box=257,1323,333,1380 size=700x525
2026-12-02 12:36:25 UTC  CROP  P29 P29_c01.jpg scan_box=245,1992,541,2101 size=700x258
2026-12-02 12:40:09 UTC  READINGS  places=23 letters=46 seen_sha256=bc94c9219a9a5571b97509bd98daac566b01c2b63fa95a0e5f80af065283747a
2026-12-02 12:44:53 UTC  CROP  X01 X01_c01.jpg scan_box=248,1483,474,1541 size=700x180 on=page.jpg
2026-12-02 12:44:53 UTC  CROP  X02 X02_c01.jpg scan_box=1292,1635,1416,1679 size=700x248 on=G06
2026-12-02 12:44:53 UTC  CROP  P25 P25_c01.jpg scan_box=879,1199,1074,1331 size=700x474
2026-12-02 12:49:51 UTC  APPLY  places=23 changed=8 page_sha256=9c6f747f8f742007f48a129ce368ae16319e2fa382de6f718239b1665ac967ba answers_sha256=55a87d0538e43caabac8442003f6d480bf812725f5d4f55460393732ca5f4be5 unknown_commands=1
2026-12-02 12:49:51 UTC  DONE  all conditions hold
2026-12-02 12:52:19 UTC  DONE  all conditions hold
```
