# How the run worked: Q134x2_19_134-2_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_19_134-2_014

Page: cote 134-2, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 13:24:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:11 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=17
2026-12-02 12:49:10 UTC  CROP  P01 P01_c01.jpg scan_box=829,260,1190,416 size=700x302
2026-12-02 12:49:10 UTC  CROP  P02 P02_c01.jpg scan_box=888,429,1334,518 size=700x140
2026-12-02 12:49:11 UTC  CROP  P03 P03_c01.jpg scan_box=920,502,1311,579 size=700x138
2026-12-02 12:49:11 UTC  CROP  P04 P04_c01.jpg scan_box=913,580,1242,668 size=700x187
2026-12-02 12:49:11 UTC  CROP  P05 P05_c01.jpg scan_box=791,707,930,813 size=700x534
2026-12-02 12:49:12 UTC  CROP  P07 P07_c01.jpg scan_box=1450,836,1673,916 size=700x251
2026-12-02 12:49:12 UTC  CROP  P09 P09_c01.jpg scan_box=1219,969,1465,1073 size=700x296 on=G02
2026-12-02 12:49:12 UTC  CROP  P11 P11_c01.jpg scan_box=1529,1278,1628,1353 size=700x530
2026-12-02 12:49:12 UTC  CROP  P14 P14_c01.jpg scan_box=1081,1498,1162,1562 size=700x553
2026-12-02 12:49:12 UTC  CROP  P15 P15_c01.jpg scan_box=1461,1481,1666,1564 size=700x283
2026-12-02 12:49:13 UTC  CROP  P16 P16_c01.jpg scan_box=880,1556,1123,1628 size=700x207
2026-12-02 12:49:13 UTC  CROP  P17 P17_c01.jpg scan_box=1178,1607,1426,1702 size=700x268
2026-12-02 12:49:13 UTC  CROP  X01 X01_c01.jpg scan_box=1213,932,1465,1072 size=700x389 on=G02
2026-12-02 12:49:28 UTC  CROP  P17 P17_c02.jpg scan_box=930,1563,1035,1680 size=628x700
2026-12-02 12:50:23 UTC  READINGS  places=12 letters=22 seen_sha256=b7f3acccdaf8e3b2bbeac9fd704446b7d089795d1f409445f2ee92c072a4148e
2026-12-02 12:52:01 UTC  APPLY  places=12 changed=6 page_sha256=3310ed46630ef2ecf87eba6bca0cde609898a304bca4988e745f5697f302c023 answers_sha256=f130db58a4fa580d996350f325c1ce91706ed1353cd9fc3c6a2cf2ac821798bf unknown_commands=0
2026-12-02 12:52:01 UTC  DONE  all conditions hold
2026-12-02 13:24:50 UTC  DONE  all conditions hold
```
