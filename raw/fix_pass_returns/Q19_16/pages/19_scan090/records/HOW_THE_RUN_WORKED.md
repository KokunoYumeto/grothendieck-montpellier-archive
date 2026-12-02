# How the run worked: Q19_16_19_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_16_19_090

Page: cote 19, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 11:58:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:32:47 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=23
2026-12-02 11:34:01 UTC  CROP  P01 P01_c01.jpg scan_box=343,47,526,187 size=700x536
2026-12-02 11:34:01 UTC  CROP  P02 P02_c01.jpg scan_box=690,48,845,176 size=700x578
2026-12-02 11:34:01 UTC  CROP  P04 P04_c01.jpg scan_box=1533,166,1665,262 size=700x509
2026-12-02 11:34:02 UTC  CROP  P07 P07_c01.jpg scan_box=484,446,711,577 size=700x404
2026-12-02 11:34:02 UTC  CROP  P07 P07_c02.jpg scan_box=709,470,976,592 size=700x320
2026-12-02 11:34:03 UTC  CROP  P08 P08_c01.jpg scan_box=771,700,1085,812 size=700x250
2026-12-02 11:34:03 UTC  CROP  P10 P10_c01.jpg scan_box=459,1035,633,1108 size=700x294
2026-12-02 11:34:04 UTC  CROP  P12 P12_c01.jpg scan_box=985,1077,1196,1165 size=700x292
2026-12-02 11:34:04 UTC  CROP  P16 P16_c01.jpg scan_box=1505,1410,1625,1487 size=700x449
2026-12-02 11:34:05 UTC  CROP  P17 P17_c01.jpg scan_box=1254,1492,1485,1568 size=700x230
2026-12-02 11:34:05 UTC  CROP  P18 P18_c01.jpg scan_box=414,1710,623,1798 size=700x295
2026-12-02 11:34:06 UTC  CROP  P19 P19_c01.jpg scan_box=663,1678,796,1745 size=700x353
2026-12-02 11:34:06 UTC  CROP  P20 P20_c01.jpg scan_box=1138,1623,1295,1715 size=700x410
2026-12-02 11:34:06 UTC  CROP  P22 P22_c01.jpg scan_box=732,1899,852,1980 size=700x472
2026-12-02 11:34:07 UTC  CROP  P23 P23_c01.jpg scan_box=1189,1923,1276,2000 size=700x620
2026-12-02 11:34:07 UTC  CROP  P23 P23_c02.jpg scan_box=430,1975,683,2110 size=700x374
2026-12-02 11:35:24 UTC  READINGS  places=14 letters=28 seen_sha256=715dfa961057ed6680e370da17a0d9fd0198d172cedd6c23a5666e2c954b3269
2026-12-02 11:36:54 UTC  CROP  P08 P08_c02.jpg scan_box=582,696,744,804 size=700x467
2026-12-02 11:36:54 UTC  CROP  P19 P19_c02.jpg scan_box=631,1648,903,1776 size=700x329
2026-12-02 11:36:55 UTC  CROP  P16 P16_c02.jpg scan_box=1494,1391,1646,1504 size=700x520
2026-12-02 11:38:06 UTC  CROP  P20 P20_c02.jpg scan_box=292,1787,573,1867 size=700x199 on=G04
2026-12-02 11:39:04 UTC  APPLY  places=14 changed=6 page_sha256=635885a97acc455e5b09aec92054a0212ffa1c05194e5f14bca0325fca1968cc answers_sha256=6db0f2f06e65adcc97019717b5cf68d7dfe9942ff9a7c36ff647d74e88b8900e unknown_commands=0
2026-12-02 11:39:04 UTC  DONE  all conditions hold
2026-12-02 11:58:40 UTC  DONE  all conditions hold
```
