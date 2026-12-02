# How the run worked: Q22_04_22_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q22_04_22_024

Page: cote 22, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:53:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 17 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:18 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 09:20:03 UTC  CROP  P03 P03_c01.jpg scan_box=1523,341,1630,421 size=700x523
2026-12-02 09:20:04 UTC  CROP  P04 P04_c01.jpg scan_box=1260,432,1364,523 size=700x612
2026-12-02 09:20:04 UTC  CROP  P05 P05_c01.jpg scan_box=295,555,494,629 size=700x260
2026-12-02 09:20:04 UTC  CROP  P06 P06_c01.jpg scan_box=754,550,824,617 size=700x670
2026-12-02 09:20:04 UTC  CROP  P07 P07_c01.jpg scan_box=1375,538,1465,636 size=643x700
2026-12-02 09:20:04 UTC  CROP  P09 P09_c01.jpg scan_box=570,784,834,884 size=700x265
2026-12-02 09:20:04 UTC  CROP  P09 P09_c02.jpg scan_box=887,782,1171,873 size=700x224
2026-12-02 09:20:04 UTC  CROP  P10 P10_c01.jpg scan_box=712,1073,1087,1172 size=700x185
2026-12-02 09:20:05 UTC  CROP  P11 P11_c01.jpg scan_box=1090,1190,1457,1309 size=700x227
2026-12-02 09:20:05 UTC  CROP  P12 P12_c01.jpg scan_box=1447,1196,1551,1280 size=700x565
2026-12-02 09:20:05 UTC  CROP  P14 P14_c01.jpg scan_box=509,1452,679,1517 size=700x268
2026-12-02 09:20:05 UTC  CROP  P17 P17_c01.jpg scan_box=790,1606,1233,1693 size=700x137
2026-12-02 09:20:05 UTC  CROP  P18 P18_c01.jpg scan_box=363,1725,447,1793 size=700x567
2026-12-02 09:20:05 UTC  CROP  P20 P20_c01.jpg scan_box=547,1809,716,1902 size=700x385
2026-12-02 09:20:06 UTC  CROP  P20 P20_c02.jpg scan_box=696,1800,839,1901 size=700x494
2026-12-02 09:20:06 UTC  CROP  P21 P21_c01.jpg scan_box=395,1905,723,2006 size=700x216
2026-12-02 09:20:06 UTC  CROP  P22 P22_c01.jpg scan_box=759,1908,913,1974 size=700x300
2026-12-02 09:20:06 UTC  CROP  P23 P23_c01.jpg scan_box=1133,1874,1523,1963 size=700x160
2026-12-02 09:20:06 UTC  CROP  P24 P24_c01.jpg scan_box=786,1972,1022,2064 size=700x273
2026-12-02 09:20:06 UTC  CROP  P25 P25_c01.jpg scan_box=908,2042,1146,2138 size=700x282
2026-12-02 09:20:06 UTC  CROP  P26 P26_c01.jpg scan_box=1297,1864,1448,1911 size=700x218
2026-12-02 09:21:40 UTC  CROP  X01 X01_c01.jpg scan_box=349,1538,520,1642 size=700x426 on=G04
2026-12-02 09:21:40 UTC  CROP  P08 P08_c01.jpg scan_box=308,688,558,791 size=700x288
2026-12-02 09:21:41 UTC  CROP  P20 P20_c03.jpg scan_box=362,1808,545,1901 size=700x356
2026-12-02 09:22:42 UTC  READINGS  places=20 letters=39 seen_sha256=5fc9f38547011f2c49a8149971a4073b524000312259cb9598749fbd872611e0
2026-12-02 09:25:03 UTC  APPLY  places=20 changed=11 page_sha256=3453ce8aa78af20ca2e37e9d3689c1f53c3a84d9a0fbea2defd2160c2a05b5b2 answers_sha256=03c7facd297613c110c670e8483c914100097f2a04a7840a47d5ae909ebfc8dd unknown_commands=0
2026-12-02 09:25:03 UTC  DONE  all conditions hold
2026-12-02 09:53:41 UTC  DONE  all conditions hold
```
