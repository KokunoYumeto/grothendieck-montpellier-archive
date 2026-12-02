# How the run worked: Q105_02_105_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_02_105_034

Page: cote 105, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 09:13:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 4 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 16 |
| low | 6 |
| medium | 9 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:20:45 UTC  PLACES  places=31 pictures=6 his=0 placed_by_map=41
2026-12-02 08:22:53 UTC  CROP  P02 P02_c01.jpg scan_box=870,110,1042,216 size=700x431
2026-12-02 08:22:53 UTC  CROP  P03 P03_c01.jpg scan_box=1188,116,1525,202 size=700x179
2026-12-02 08:22:54 UTC  CROP  P05 P05_c01.jpg scan_box=250,310,532,385 size=700x186
2026-12-02 08:22:54 UTC  CROP  P06 P06_c01.jpg scan_box=677,365,1042,494 size=700x247
2026-12-02 08:22:54 UTC  CROP  P07 P07_c01.jpg scan_box=383,485,639,660 size=700x479
2026-12-02 08:22:54 UTC  CROP  P09 P09_c01.jpg scan_box=1387,466,1825,762 size=700x473
2026-12-02 08:22:54 UTC  CROP  P10 P10_c01.jpg scan_box=688,723,1305,881 size=700x179
2026-12-02 08:22:54 UTC  CROP  P11 P11_c01.jpg scan_box=747,924,1056,1204 size=700x634
2026-12-02 08:22:55 UTC  CROP  P12 P12_c01.jpg scan_box=1117,942,1287,1026 size=700x346
2026-12-02 08:22:55 UTC  CROP  P16 P16_c01.jpg scan_box=1712,1213,2183,1560 size=700x516
2026-12-02 08:22:55 UTC  CROP  P17 P17_c01.jpg scan_box=346,1481,490,1589 size=700x525
2026-12-02 08:22:55 UTC  CROP  P18 P18_c01.jpg scan_box=657,1407,1071,1517 size=700x186
2026-12-02 08:22:55 UTC  CROP  P19 P19_c01.jpg scan_box=1248,1449,1397,1530 size=700x381
2026-12-02 08:22:55 UTC  CROP  P20 P20_c01.jpg scan_box=2082,1496,2181,1575 size=700x559
2026-12-02 08:22:55 UTC  CROP  P21 P21_c01.jpg scan_box=1435,1563,1811,1657 size=700x175
2026-12-02 08:22:56 UTC  CROP  P22 P22_c01.jpg scan_box=1569,1615,1794,1693 size=700x243
2026-12-02 08:22:56 UTC  CROP  P27 P27_c01.jpg scan_box=876,1967,969,2054 size=700x655
2026-12-02 08:22:56 UTC  CROP  P30 P30_c01.jpg scan_box=1623,1891,2170,2030 size=700x178
2026-12-02 08:22:56 UTC  CROP  P31 P31_c01.jpg scan_box=954,2454,1137,2520 size=700x252
2026-12-02 08:22:56 UTC  CROP  P32 P32_c01.jpg scan_box=1887,2193,2025,2282 size=700x451
2026-12-02 08:22:56 UTC  CROP  P33 P33_c01.jpg scan_box=243,2558,347,2646 size=700x592
2026-12-02 08:22:57 UTC  CROP  P34 P34_c01.jpg scan_box=1272,2512,1447,2637 size=700x500
2026-12-02 08:22:57 UTC  CROP  P35 P35_c01.jpg scan_box=267,2689,677,2764 size=700x128
2026-12-02 08:22:57 UTC  CROP  P36 P36_c01.jpg scan_box=920,2661,1151,2725 size=700x194
2026-12-02 08:22:57 UTC  CROP  P38 P38_c01.jpg scan_box=1804,2769,2111,2839 size=700x160
2026-12-02 08:22:57 UTC  CROP  P39 P39_c01.jpg scan_box=807,2821,952,2880 size=700x285
2026-12-02 08:22:58 UTC  CROP  P40 P40_c01.jpg scan_box=612,2876,878,2936 size=700x158
2026-12-02 08:22:58 UTC  CROP  P42 P42_c01.jpg scan_box=15,10,322,415 size=531x700
2026-12-02 08:22:58 UTC  CROP  P43 P43_c01.jpg scan_box=1172,10,1696,125 size=700x154
2026-12-02 08:22:58 UTC  CROP  P44 P44_c01.jpg scan_box=10,300,244,893 size=276x700
2026-12-02 08:22:58 UTC  CROP  P45 P45_c01.jpg scan_box=5,1572,223,1801 size=666x700
2026-12-02 08:24:26 UTC  CROP  P42 P42_c02.jpg scan_box=15,10,534,431 size=700x568
2026-12-02 08:24:26 UTC  CROP  P32 P32_c02.jpg scan_box=1739,2173,1931,2238 size=700x237
2026-12-02 08:24:26 UTC  CROP  P20 P20_c02.jpg scan_box=1673,1525,2174,1689 size=700x229
2026-12-02 08:25:54 UTC  READINGS  places=31 letters=60 seen_sha256=145bafd7c58fcb811d6fba21210173618a237bc4928d5ce2a1359c3e4098fde3
2026-12-02 08:27:15 UTC  CROP  P43 P43_c02.jpg scan_box=36,57,524,503 size=700x640
2026-12-02 08:27:15 UTC  CROP  P44 P44_c02.jpg scan_box=1197,32,1680,125 size=700x135 on=G01
2026-12-02 08:27:15 UTC  CROP  P22 P22_c02.jpg scan_box=1621,1642,1779,1718 size=700x337
2026-12-02 08:29:29 UTC  CROP  P45 P45_c02.jpg scan_box=0,1530,264,1801 size=682x700
2026-12-02 08:32:13 UTC  APPLY  places=31 changed=17 page_sha256=b11827f85755dd4af784d8cc45d32a4e7bf90dfdefb5c1652ef79667230fae3b answers_sha256=e223f9b22b41dd6e6e5ba1ef223f8db1aa906dc3163ba4e484405b1b41c32911 unknown_commands=0
2026-12-02 08:32:13 UTC  DONE  all conditions hold
2026-12-02 09:13:27 UTC  APPLY  places=31 changed=17 page_sha256=b11827f85755dd4af784d8cc45d32a4e7bf90dfdefb5c1652ef79667230fae3b answers_sha256=09e78dfcabd23208936511efbaf4715c42af0838333567d57a5f602a7a5a37fc unknown_commands=0
2026-12-02 09:13:27 UTC  DONE  all conditions hold
2026-12-02 09:13:59 UTC  DONE  all conditions hold
```
