# How the run worked: Q67_01_67_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_01_67_004

Page: cote 67, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:29:30 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=31
2026-12-02 09:31:16 UTC  CROP  P01 P01_c01.jpg scan_box=361,41,682,140 size=700x216
2026-12-02 09:31:17 UTC  CROP  P03 P03_c01.jpg scan_box=813,234,1100,304 size=700x171
2026-12-02 09:31:17 UTC  CROP  P04 P04_c01.jpg scan_box=1454,314,1671,402 size=700x284
2026-12-02 09:31:17 UTC  CROP  P06 P06_c01.jpg scan_box=1034,345,1541,414 size=700x95
2026-12-02 09:31:17 UTC  CROP  P09 P09_c01.jpg scan_box=1301,516,1551,593 size=700x216
2026-12-02 09:31:17 UTC  CROP  P09 P09_c02.jpg scan_box=801,598,1280,685 size=700x127 on=G02
2026-12-02 09:31:17 UTC  CROP  P11 P11_c01.jpg scan_box=1054,656,1303,739 size=700x233
2026-12-02 09:31:18 UTC  CROP  P12 P12_c01.jpg scan_box=1306,675,1664,748 size=700x143
2026-12-02 09:31:18 UTC  CROP  P12 P12_c02.jpg scan_box=838,764,1074,847 size=700x246
2026-12-02 09:31:18 UTC  CROP  P15 P15_c01.jpg scan_box=835,966,1069,1091 size=700x374
2026-12-02 09:31:18 UTC  CROP  P18 P18_c01.jpg scan_box=281,653,342,726 size=585x700 on=G01
2026-12-02 09:31:18 UTC  CROP  P19 P19_c01.jpg scan_box=327,1093,403,1183 size=591x700
2026-12-02 09:31:18 UTC  CROP  P20 P20_c01.jpg scan_box=613,1105,1039,1199 size=700x154
2026-12-02 09:31:19 UTC  CROP  P21 P21_c01.jpg scan_box=596,1193,924,1297 size=700x222
2026-12-02 09:31:19 UTC  CROP  P22 P22_c01.jpg scan_box=1098,1383,1176,1501 size=463x700
2026-12-02 09:31:19 UTC  CROP  P23 P23_c01.jpg scan_box=520,1474,1050,1581 size=700x141
2026-12-02 09:31:19 UTC  CROP  P24 P24_c01.jpg scan_box=1051,1542,1347,1625 size=700x196
2026-12-02 09:31:19 UTC  CROP  P25 P25_c01.jpg scan_box=579,1609,703,1697 size=700x497
2026-12-02 09:31:19 UTC  CROP  P27 P27_c01.jpg scan_box=1222,1652,1512,1722 size=700x169
2026-12-02 09:31:19 UTC  CROP  P28 P28_c01.jpg scan_box=1339,1851,1652,1959 size=700x242
2026-12-02 09:31:20 UTC  CROP  P29 P29_c01.jpg scan_box=1099,2021,1406,2116 size=700x217
2026-12-02 09:31:20 UTC  CROP  P30 P30_c01.jpg scan_box=926,2138,1228,2196 size=700x134
2026-12-02 09:31:20 UTC  CROP  P31 P31_c01.jpg scan_box=895,2163,1348,2279 size=700x179
2026-12-02 09:31:20 UTC  CROP  P32 P32_c01.jpg scan_box=69,844,365,1022 size=700x421
2026-12-02 09:31:20 UTC  CROP  P32 P32_c02.jpg scan_box=289,692,724,913 size=700x356
2026-12-02 09:32:34 UTC  READINGS  places=23 letters=44 seen_sha256=d71f4741e9f8bfc3e6acc24ebdbdb69c96dd08b73fca4ebfb77c5b519e1791a6
2026-12-02 09:34:35 UTC  CROP  P18 P18_c02.jpg scan_box=294,424,399,507 size=700x553 on=G01
2026-12-02 09:36:05 UTC  APPLY  places=23 changed=13 page_sha256=2b4be99b07a5cc694522a27e10d05bea40f6b855869658c1bf58a0b38cfa390d answers_sha256=d7cc052c6f2f659b6d5aa62700de7c9cc47c09cf378a207bb396fe86e279dddb unknown_commands=0
2026-12-02 09:36:05 UTC  DONE  all conditions hold
2026-12-02 10:05:18 UTC  DONE  all conditions hold
2026-12-02 10:06:21 UTC  DONE  all conditions hold
2026-12-02 10:07:15 UTC  DONE  all conditions hold
```
