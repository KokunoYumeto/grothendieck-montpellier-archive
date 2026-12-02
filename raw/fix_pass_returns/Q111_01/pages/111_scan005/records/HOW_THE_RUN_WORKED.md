# How the run worked: Q111_01_111_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_01_111_005

Page: cote 111, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:44:57 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=41
2026-12-02 08:46:17 UTC  CROP  P01 P01_c01.jpg scan_box=203,106,695,165 size=700x84
2026-12-02 08:46:17 UTC  CROP  P02 P02_c01.jpg scan_box=351,177,597,230 size=700x151
2026-12-02 08:46:17 UTC  CROP  P04 P04_c01.jpg scan_box=1253,168,1386,225 size=700x300
2026-12-02 08:46:18 UTC  CROP  P05 P05_c01.jpg scan_box=203,229,1036,297 size=700x57
2026-12-02 08:46:18 UTC  CROP  P06 P06_c01.jpg scan_box=915,243,1187,300 size=700x147
2026-12-02 08:46:18 UTC  CROP  P08 P08_c01.jpg scan_box=867,283,1403,367 size=700x110
2026-12-02 08:46:18 UTC  CROP  P09 P09_c01.jpg scan_box=1139,460,1357,513 size=700x170
2026-12-02 08:46:18 UTC  CROP  P10 P10_c01.jpg scan_box=717,604,784,672 size=690x700
2026-12-02 08:46:18 UTC  CROP  P12 P12_c01.jpg scan_box=344,678,449,733 size=700x367
2026-12-02 08:46:18 UTC  CROP  P13 P13_c01.jpg scan_box=639,711,960,799 size=700x192
2026-12-02 08:46:19 UTC  CROP  P17 P17_c01.jpg scan_box=442,880,502,942 size=677x700
2026-12-02 08:46:19 UTC  CROP  P20 P20_c01.jpg scan_box=544,1091,617,1156 size=700x623
2026-12-02 08:46:19 UTC  CROP  P21 P21_c01.jpg scan_box=680,1106,908,1157 size=700x157
2026-12-02 08:46:19 UTC  CROP  P22 P22_c01.jpg scan_box=908,1175,1283,1236 size=700x114
2026-12-02 08:46:19 UTC  CROP  P23 P23_c01.jpg scan_box=1192,1162,1301,1234 size=700x462
2026-12-02 08:46:19 UTC  CROP  P25 P25_c01.jpg scan_box=352,1245,828,1307 size=700x91
2026-12-02 08:46:20 UTC  CROP  P29 P29_c01.jpg scan_box=771,1309,914,1397 size=700x431
2026-12-02 08:46:20 UTC  CROP  P30 P30_c01.jpg scan_box=1267,1460,1418,1524 size=700x297
2026-12-02 08:46:20 UTC  CROP  P32 P32_c01.jpg scan_box=1124,1525,1371,1588 size=700x179
2026-12-02 08:46:20 UTC  CROP  P33 P33_c01.jpg scan_box=367,1607,661,1660 size=700x126
2026-12-02 08:46:20 UTC  CROP  P35 P35_c01.jpg scan_box=1301,1683,1480,1741 size=700x227
2026-12-02 08:46:20 UTC  CROP  P38 P38_c01.jpg scan_box=1587,1747,1687,1806 size=700x413
2026-12-02 08:46:21 UTC  CROP  P39 P39_c01.jpg scan_box=1127,1914,1303,1960 size=700x183
2026-12-02 08:46:21 UTC  CROP  P40 P40_c01.jpg scan_box=214,1974,405,2035 size=700x224
2026-12-02 08:46:21 UTC  CROP  P43 P43_c01.jpg scan_box=80,1892,160,2005 size=496x700
2026-12-02 08:47:51 UTC  READINGS  places=25 letters=47 seen_sha256=8d0ef78180264324a148105af9d5eab4dc7414c4d3ff827eae7f28b9cdb75815
2026-12-02 08:49:47 UTC  CROP  P05 P05_c02.jpg scan_box=1564,169,1659,229 size=700x442
2026-12-02 08:49:47 UTC  CROP  X01 X01_c01.jpg scan_box=600,175,755,229 size=700x244 on=G01
2026-12-02 08:51:24 UTC  APPLY  places=25 changed=12 page_sha256=ad8afc714f5d6cb3e6a003d8b8c9b068de3bc3c850fb56c381f6470886c49165 answers_sha256=844b29de7b492f210a982ce43266bc8e7be4b89c2c62000b32803f44d1ece119 unknown_commands=0
2026-12-02 08:51:24 UTC  DONE  all conditions hold
2026-12-02 09:03:33 UTC  DONE  all conditions hold
```
