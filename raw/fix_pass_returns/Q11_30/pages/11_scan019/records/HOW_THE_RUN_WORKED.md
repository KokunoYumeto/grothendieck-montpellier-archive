# How the run worked: Q11_30_11_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_30_11_019

Page: cote 11, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 17 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:59:52 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=30
2026-12-02 09:01:51 UTC  CROP  P01 P01_c01.jpg scan_box=1051,317,1287,384 size=700x199
2026-12-02 09:01:51 UTC  CROP  P02 P02_c01.jpg scan_box=621,496,694,554 size=700x556
2026-12-02 09:01:51 UTC  CROP  P03 P03_c01.jpg scan_box=691,491,903,555 size=700x211
2026-12-02 09:01:52 UTC  CROP  P04 P04_c01.jpg scan_box=936,462,1318,574 size=700x205
2026-12-02 09:01:52 UTC  CROP  P05 P05_c01.jpg scan_box=1228,575,1614,649 size=700x134
2026-12-02 09:01:52 UTC  CROP  P06 P06_c01.jpg scan_box=1407,822,1652,890 size=700x194
2026-12-02 09:01:52 UTC  CROP  P07 P07_c01.jpg scan_box=866,890,1113,972 size=700x232
2026-12-02 09:01:52 UTC  CROP  P08 P08_c01.jpg scan_box=452,966,773,1054 size=700x192
2026-12-02 09:01:53 UTC  CROP  P09 P09_c01.jpg scan_box=1493,1026,1676,1107 size=700x310
2026-12-02 09:01:53 UTC  CROP  P11 P11_c01.jpg scan_box=1137,1210,1506,1306 size=700x182
2026-12-02 09:01:53 UTC  CROP  P13 P13_c01.jpg scan_box=1283,1323,1389,1405 size=700x542
2026-12-02 09:01:53 UTC  CROP  P14 P14_c01.jpg scan_box=1014,1371,1678,1470 size=700x104
2026-12-02 09:01:53 UTC  CROP  P15 P15_c01.jpg scan_box=240,1504,540,1616 size=700x261
2026-12-02 09:01:53 UTC  CROP  P16 P16_c01.jpg scan_box=908,1479,1122,1584 size=700x343
2026-12-02 09:01:54 UTC  CROP  P18 P18_c01.jpg scan_box=227,1619,358,1708 size=700x476
2026-12-02 09:01:54 UTC  CROP  P20 P20_c01.jpg scan_box=1411,1523,1591,1633 size=700x428
2026-12-02 09:01:54 UTC  CROP  P21 P21_c01.jpg scan_box=1114,1644,1211,1739 size=700x686
2026-12-02 09:01:54 UTC  CROP  P22 P22_c01.jpg scan_box=1213,1654,1329,1739 size=700x513
2026-12-02 09:01:54 UTC  CROP  P23 P23_c01.jpg scan_box=1347,1624,1709,1744 size=700x232
2026-12-02 09:01:55 UTC  CROP  P24 P24_c01.jpg scan_box=578,1749,955,1857 size=700x201
2026-12-02 09:01:55 UTC  CROP  P25 P25_c01.jpg scan_box=1378,1727,1624,1816 size=700x253
2026-12-02 09:01:55 UTC  CROP  P26 P26_c01.jpg scan_box=1239,1805,1460,1893 size=700x279
2026-12-02 09:01:55 UTC  CROP  P27 P27_c01.jpg scan_box=229,1945,521,2044 size=700x237
2026-12-02 09:01:55 UTC  CROP  P28 P28_c01.jpg scan_box=1213,1902,1380,1981 size=700x331
2026-12-02 09:01:56 UTC  CROP  P29 P29_c01.jpg scan_box=1377,1903,1490,1983 size=700x496
2026-12-02 09:01:56 UTC  CROP  P30 P30_c01.jpg scan_box=659,2013,848,2105 size=700x341
2026-12-02 09:04:19 UTC  READINGS  places=26 letters=47 seen_sha256=8e1c704851ba4ad78a786aa0c0f2fba3b9bfbac179590181ddcae54dea31d93e
2026-12-02 09:06:08 UTC  CROP  P08 P08_c02.jpg scan_box=240,1010,457,1096 size=700x277
2026-12-02 09:06:08 UTC  CROP  P08 P08_c03.jpg scan_box=669,1927,876,2019 size=700x311 on=G04
2026-12-02 09:07:40 UTC  APPLY  places=26 changed=12 page_sha256=05944bd8eafb3b10e5291e75d2c86468b16ba54d5beecd34dac3a500fd9e29d4 answers_sha256=580c62ebe574cc84d6a93ffb3e2f1dd06f7d609caa863346c4a533bcfdf40526 unknown_commands=0
2026-12-02 09:07:40 UTC  DONE  all conditions hold
2026-12-02 09:28:00 UTC  DONE  all conditions hold
```
