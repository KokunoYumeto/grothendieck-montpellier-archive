# How the run worked: Q62_05_62_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_05_62_076

Page: cote 62, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 7 |
| SKELETON | 6 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 10 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 17 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:36 UTC  PLACES  places=29 pictures=7 his=0 placed_by_map=33
2026-12-02 09:24:25 UTC  CROP  P01 P01_c01.jpg scan_box=906,55,964,142 size=467x700
2026-12-02 09:24:25 UTC  CROP  P02 P02_c01.jpg scan_box=1393,60,1492,111 size=700x361
2026-12-02 09:24:25 UTC  CROP  P03 P03_c01.jpg scan_box=726,113,1128,170 size=700x99
2026-12-02 09:24:26 UTC  CROP  P04 P04_c01.jpg scan_box=1519,137,1612,190 size=700x399
2026-12-02 09:24:26 UTC  CROP  P05 P05_c01.jpg scan_box=826,179,942,234 size=700x332
2026-12-02 09:24:26 UTC  CROP  P06 P06_c01.jpg scan_box=1088,176,1225,232 size=700x286
2026-12-02 09:24:27 UTC  CROP  P07 P07_c01.jpg scan_box=971,241,1136,319 size=700x331
2026-12-02 09:24:27 UTC  CROP  P08 P08_c01.jpg scan_box=1469,236,1578,318 size=700x527
2026-12-02 09:24:27 UTC  CROP  P09 P09_c01.jpg scan_box=1255,301,1465,365 size=700x213
2026-12-02 09:24:27 UTC  CROP  P12 P12_c01.jpg scan_box=1529,451,1640,522 size=700x448
2026-12-02 09:24:27 UTC  CROP  P13 P13_c01.jpg scan_box=341,494,504,586 size=700x395
2026-12-02 09:24:28 UTC  CROP  P14 P14_c01.jpg scan_box=565,492,956,580 size=700x158
2026-12-02 09:24:28 UTC  CROP  P15 P15_c01.jpg scan_box=1389,651,1647,736 size=700x231
2026-12-02 09:24:28 UTC  CROP  P16 P16_c01.jpg scan_box=970,705,1321,780 size=700x150
2026-12-02 09:25:21 UTC  CROP  P18 P18_c01.jpg scan_box=1090,874,1276,980 size=700x399
2026-12-02 09:25:21 UTC  CROP  P19 P19_c01.jpg scan_box=449,1383,775,1481 size=700x210
2026-12-02 09:25:21 UTC  CROP  P20 P20_c01.jpg scan_box=945,1368,1054,1457 size=700x572
2026-12-02 09:25:22 UTC  CROP  P21 P21_c01.jpg scan_box=1375,1390,1529,1445 size=700x250
2026-12-02 09:25:22 UTC  CROP  P22 P22_c01.jpg scan_box=448,1442,808,1534 size=700x179
2026-12-02 09:25:22 UTC  CROP  P23 P23_c01.jpg scan_box=711,1483,1405,1555 size=700x73
2026-12-02 09:25:22 UTC  CROP  P24 P24_c01.jpg scan_box=444,1532,865,1598 size=700x110
2026-12-02 09:25:22 UTC  CROP  P25 P25_c01.jpg scan_box=903,1529,1238,1591 size=700x130
2026-12-02 09:25:22 UTC  CROP  P26 P26_c01.jpg scan_box=467,1698,581,1757 size=700x362
2026-12-02 09:25:22 UTC  CROP  P27 P27_c01.jpg scan_box=930,1687,1049,1744 size=700x335
2026-12-02 09:25:23 UTC  CROP  P28 P28_c01.jpg scan_box=1165,1915,1361,1974 size=700x211
2026-12-02 09:25:23 UTC  CROP  P29 P29_c01.jpg scan_box=1474,1902,1541,2001 size=474x700
2026-12-02 09:25:23 UTC  CROP  P30 P30_c01.jpg scan_box=672,1981,870,2033 size=700x184
2026-12-02 09:25:23 UTC  CROP  P31 P31_c01.jpg scan_box=924,1964,1506,2026 size=700x75
2026-12-02 09:25:23 UTC  CROP  P33 P33_c01.jpg scan_box=1257,2042,1624,2122 size=700x153
2026-12-02 09:26:31 UTC  CROP  P27 P27_c02.jpg scan_box=1089,1703,1166,1745 size=700x382
2026-12-02 09:27:34 UTC  READINGS  places=29 letters=57 seen_sha256=ae938fb516f54b4a1456910287314788034b0154c76089588a3915dade6e029c
2026-12-02 09:31:48 UTC  APPLY  places=29 changed=12 page_sha256=286f93661fb194df487e49fbd38957beeb2428648ac0b5a048033e4f3892faf5 answers_sha256=b0f2619ce6dda6a3905bc1367b66cfbe3ad9ab9e9b4bb9757fc885883a79b9e5 unknown_commands=0
2026-12-02 09:31:48 UTC  DONE  all conditions hold
2026-12-02 10:05:28 UTC  DONE  all conditions hold
2026-12-02 10:07:10 UTC  DONE  all conditions hold
```
