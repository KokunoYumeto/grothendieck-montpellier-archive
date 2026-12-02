# How the run worked: Q93_08_93_178

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_08_93_178

Page: cote 93, scan 178. Written by tools/done.py from out/progress.log, 2026-12-02 12:11:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:25:50 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=29
2026-12-02 11:27:38 UTC  CROP  P01 P01_c01.jpg scan_box=545,49,823,128 size=700x199
2026-12-02 11:27:38 UTC  CROP  P02 P02_c01.jpg scan_box=914,49,1352,107 size=700x93
2026-12-02 11:27:38 UTC  CROP  P03 P03_c01.jpg scan_box=702,99,996,146 size=700x112
2026-12-02 11:27:38 UTC  CROP  P03 P03_c02.jpg scan_box=991,100,1538,148 size=700x61
2026-12-02 11:27:39 UTC  CROP  P04 P04_c01.jpg scan_box=431,293,544,367 size=700x458
2026-12-02 11:27:39 UTC  CROP  P05 P05_c01.jpg scan_box=598,295,828,370 size=700x228
2026-12-02 11:27:39 UTC  CROP  P06 P06_c01.jpg scan_box=978,383,1207,457 size=700x226
2026-12-02 11:27:39 UTC  CROP  P08 P08_c01.jpg scan_box=512,622,812,729 size=700x250
2026-12-02 11:27:39 UTC  CROP  P08 P08_c02.jpg scan_box=814,617,1099,717 size=700x246
2026-12-02 11:27:39 UTC  CROP  P09 P09_c01.jpg scan_box=707,844,987,1112 size=700x670
2026-12-02 11:27:40 UTC  CROP  P09 P09_c02.jpg scan_box=1068,840,1220,1002 size=657x700
2026-12-02 11:27:40 UTC  CROP  P10 P10_c01.jpg scan_box=267,1104,519,1209 size=700x292
2026-12-02 11:27:40 UTC  CROP  P11 P11_c01.jpg scan_box=909,1202,1033,1305 size=700x581
2026-12-02 11:27:40 UTC  CROP  P12 P12_c01.jpg scan_box=298,1325,416,1427 size=700x605
2026-12-02 11:27:40 UTC  CROP  P13 P13_c01.jpg scan_box=339,1445,537,1528 size=700x293
2026-12-02 11:27:41 UTC  CROP  P16 P16_c01.jpg scan_box=1016,1465,1263,1571 size=700x300
2026-12-02 11:27:41 UTC  CROP  P17 P17_c01.jpg scan_box=1414,1444,1672,1560 size=700x315
2026-12-02 11:27:41 UTC  CROP  P20 P20_c01.jpg scan_box=984,1565,1085,1645 size=700x554
2026-12-02 11:27:41 UTC  CROP  P21 P21_c01.jpg scan_box=783,1667,867,1728 size=700x508
2026-12-02 11:27:41 UTC  CROP  P22 P22_c01.jpg scan_box=980,1649,1127,1732 size=700x395
2026-12-02 11:27:41 UTC  CROP  P23 P23_c01.jpg scan_box=1190,1633,1373,1719 size=700x329
2026-12-02 11:27:42 UTC  CROP  P23 P23_c02.jpg scan_box=1353,1626,1630,1745 size=700x301
2026-12-02 11:27:42 UTC  CROP  P24 P24_c01.jpg scan_box=683,1756,866,1839 size=700x317
2026-12-02 11:27:42 UTC  CROP  P27 P27_c01.jpg scan_box=874,1902,962,1969 size=700x533
2026-12-02 11:27:42 UTC  CROP  P29 P29_c01.jpg scan_box=1314,1969,1446,2054 size=700x451
2026-12-02 11:29:40 UTC  READINGS  places=21 letters=42 seen_sha256=9bab179979c319bb245c6e5ae5f4663f203612b65988a2ecd9533ac9cf5207f1
2026-12-02 11:34:36 UTC  APPLY  places=21 changed=5 page_sha256=c8681eda1ebed87a252e1af22dd99ee9f85601ed085b498ed57d19c441a8cbb7 answers_sha256=a78de6725009f87ac8f58f8bbe0b487456234ef7dca286713b273c30571484a4 unknown_commands=0
2026-12-02 11:34:36 UTC  DONE  all conditions hold
2026-12-02 12:11:02 UTC  DONE  all conditions hold
```
