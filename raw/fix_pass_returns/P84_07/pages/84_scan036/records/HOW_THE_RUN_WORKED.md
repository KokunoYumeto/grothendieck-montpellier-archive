# How the run worked: P84_07_84_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_07_84_036

Page: cote 84, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 08:15:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:44:07 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=20
2026-12-02 08:08:54 UTC  CROP  P01 P01_c01.jpg scan_box=250,43,559,151 size=700x245
2026-12-02 08:08:54 UTC  CROP  P05 P05_c01.jpg scan_box=312,466,447,562 size=700x498
2026-12-02 08:08:54 UTC  CROP  P07 P07_c01.jpg scan_box=603,873,877,979 size=700x271
2026-12-02 08:08:54 UTC  CROP  P09 P09_c01.jpg scan_box=687,1028,961,1129 size=700x258
2026-12-02 08:08:54 UTC  CROP  P11 P11_c01.jpg scan_box=730,1111,1007,1236 size=700x316
2026-12-02 08:08:55 UTC  CROP  P13 P13_c01.jpg scan_box=1431,1433,1565,1545 size=700x585
2026-12-02 08:08:55 UTC  CROP  P14 P14_c01.jpg scan_box=691,1538,846,1656 size=700x533
2026-12-02 08:08:55 UTC  CROP  P15 P15_c01.jpg scan_box=1149,1488,1649,1648 size=700x224
2026-12-02 08:08:55 UTC  CROP  P15 P15_c02.jpg scan_box=222,1620,815,1762 size=700x168
2026-12-02 08:08:55 UTC  CROP  P16 P16_c01.jpg scan_box=807,1627,1604,1741 size=700x100
2026-12-02 08:08:55 UTC  CROP  P18 P18_c01.jpg scan_box=1071,2008,1261,2107 size=700x365
2026-12-02 08:08:55 UTC  CROP  P20 P20_c01.jpg scan_box=1003,1870,1654,1974 size=700x112
2026-12-02 08:08:56 UTC  CROP  P21 P21_c01.jpg scan_box=11,1313,299,1948 size=317x700
2026-12-02 08:09:47 UTC  CROP  P16 P16_c02.jpg scan_box=219,1671,856,1769 size=700x108
2026-12-02 08:09:47 UTC  CROP  P20 P20_c02.jpg scan_box=439,2190,1023,2295 size=700x126
2026-12-02 08:09:47 UTC  CROP  P15 P15_c03.jpg scan_box=805,1515,1233,1665 size=700x245
2026-12-02 08:10:36 UTC  READINGS  places=12 letters=24 seen_sha256=abd3e0e73af62c8f5c4d279867345f3afcb4e017c460ffc2d607f6b6eb10faf4
2026-12-02 08:14:44 UTC  APPLY  places=12 changed=8 page_sha256=702ec6609fe2ab0307791b9e86b88218c3a8c972922606e2ce2709379228ae79 answers_sha256=b4d71b291696668987bfa9d89e4b1bdfb3a7b5502644cc00c8494f6d904d30b4 unknown_commands=0
2026-12-02 08:14:44 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:15:46 UTC  APPLY  places=12 changed=8 page_sha256=702ec6609fe2ab0307791b9e86b88218c3a8c972922606e2ce2709379228ae79 answers_sha256=b4d71b291696668987bfa9d89e4b1bdfb3a7b5502644cc00c8494f6d904d30b4 unknown_commands=0
2026-12-02 08:15:46 UTC  DONE  all conditions hold
```
