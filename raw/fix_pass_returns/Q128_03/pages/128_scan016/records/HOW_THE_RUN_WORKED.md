# How the run worked: Q128_03_128_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_03_128_016

Page: cote 128, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 13:17:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:55 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-02 12:59:10 UTC  CROP  P02 P02_c01.jpg scan_box=505,190,590,264 size=700x609
2026-12-02 12:59:10 UTC  CROP  P04 P04_c01.jpg scan_box=630,414,1032,484 size=700x122
2026-12-02 12:59:10 UTC  CROP  P04 P04_c02.jpg scan_box=628,486,1045,612 size=700x212
2026-12-02 12:59:11 UTC  CROP  P07 P07_c01.jpg scan_box=304,902,472,988 size=700x358
2026-12-02 12:59:11 UTC  CROP  P08 P08_c01.jpg scan_box=555,858,1029,961 size=700x152
2026-12-02 12:59:11 UTC  CROP  P08 P08_c02.jpg scan_box=1095,846,1665,947 size=700x124
2026-12-02 12:59:12 UTC  CROP  P08 P08_c03.jpg scan_box=1169,943,1655,1032 size=700x128
2026-12-02 12:59:12 UTC  CROP  P08 P08_c04.jpg scan_box=1094,1031,1673,1119 size=700x106
2026-12-02 12:59:12 UTC  CROP  P09 P09_c01.jpg scan_box=853,1136,1306,1236 size=700x155
2026-12-02 12:59:12 UTC  CROP  P09 P09_c02.jpg scan_box=1251,1129,1684,1235 size=700x171
2026-12-02 12:59:13 UTC  CROP  P10 P10_c01.jpg scan_box=1125,1242,1222,1327 size=700x613
2026-12-02 12:59:13 UTC  CROP  P16 P16_c01.jpg scan_box=1525,1437,1661,1538 size=700x520
2026-12-02 12:59:13 UTC  CROP  P17 P17_c01.jpg scan_box=991,1581,1444,1677 size=700x148
2026-12-02 12:59:14 UTC  CROP  P19 P19_c01.jpg scan_box=1477,1564,1631,1649 size=700x386
2026-12-02 12:59:14 UTC  CROP  P21 P21_c01.jpg scan_box=1496,1637,1661,1752 size=700x488
2026-12-02 12:59:14 UTC  CROP  P22 P22_c01.jpg scan_box=585,1801,952,1908 size=700x204
2026-12-02 12:59:14 UTC  CROP  P23 P23_c01.jpg scan_box=1189,1787,1306,1844 size=700x341
2026-12-02 12:59:15 UTC  CROP  P25 P25_c01.jpg scan_box=1241,1877,1355,1952 size=700x461
2026-12-02 12:59:15 UTC  CROP  P27 P27_c01.jpg scan_box=24,270,243,550 size=548x700 on=G02
2026-12-02 12:59:16 UTC  CROP  X01 X01_c01.jpg scan_box=594,1492,894,1579 size=700x203 on=G04
2026-12-02 13:02:23 UTC  READINGS  places=17 letters=33 seen_sha256=99c43540867b9b7d8d8a2bd70f7eff2f767f30c110269cb8c558caf9d77a88a3
2026-12-02 13:04:48 UTC  CROP  P01 P01_c01.jpg scan_box=681,104,783,157 size=700x364
2026-12-02 13:07:37 UTC  APPLY  places=17 changed=7 page_sha256=7d4ef89e91a063d44c0ab7f771bf346621590ba975a2e92653071514cc7f3a5e answers_sha256=87a01eeb344aa6576db91d4dc7007e7250e0debb23cac34626b2385870ec79ac unknown_commands=0
2026-12-02 13:07:38 UTC  DONE  all conditions hold
2026-12-02 13:11:30 UTC  DONE  all conditions hold
2026-12-02 13:17:17 UTC  DONE  all conditions hold
```
