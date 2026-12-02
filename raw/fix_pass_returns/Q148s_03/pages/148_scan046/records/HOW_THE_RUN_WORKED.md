# How the run worked: Q148s_03_148_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_03_148_046

Page: cote 148, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:26:17 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=22
2026-12-02 16:26:56 UTC  CROP  P01 P01_c01.jpg scan_box=735,18,917,138 size=700x462
2026-12-02 16:26:56 UTC  CROP  P02 P02_c01.jpg scan_box=952,21,1082,132 size=700x598
2026-12-02 16:26:56 UTC  CROP  P04 P04_c01.jpg scan_box=1197,216,1322,303 size=700x487
2026-12-02 16:26:57 UTC  CROP  P06 P06_c01.jpg scan_box=424,291,734,382 size=700x205
2026-12-02 16:26:57 UTC  CROP  P07 P07_c01.jpg scan_box=256,498,545,604 size=700x257
2026-12-02 16:26:57 UTC  CROP  P10 P10_c01.jpg scan_box=1198,546,1338,653 size=700x535
2026-12-02 16:26:57 UTC  CROP  P11 P11_c01.jpg scan_box=246,695,536,810 size=700x278
2026-12-02 16:26:57 UTC  CROP  P14 P14_c01.jpg scan_box=250,788,971,899 size=700x108
2026-12-02 16:26:57 UTC  CROP  P18 P18_c01.jpg scan_box=346,1580,618,1830 size=700x643
2026-12-02 16:26:58 UTC  CROP  P18 P18_c02.jpg scan_box=633,1597,1092,1915 size=700x485
2026-12-02 16:26:58 UTC  CROP  P18 P18_c03.jpg scan_box=1180,1677,1658,1812 size=700x198
2026-12-02 16:26:58 UTC  CROP  P19 P19_c01.jpg scan_box=1333,1888,1495,1998 size=700x475
2026-12-02 16:26:58 UTC  CROP  P20 P20_c01.jpg scan_box=274,2091,358,2179 size=668x700
2026-12-02 16:26:58 UTC  CROP  P22 P22_c01.jpg scan_box=1350,2177,1464,2260 size=700x510
2026-12-02 16:26:58 UTC  CROP  P24 P24_c01.jpg scan_box=3,243,467,670 size=700x644 on=page.jpg
2026-12-02 16:26:59 UTC  CROP  P25 P25_c01.jpg scan_box=3,1850,343,2217 size=649x700 on=page.jpg
2026-12-02 16:26:59 UTC  CROP  P27 P27_c01.jpg scan_box=1479,75,1679,207 size=700x462 on=page.jpg
2026-12-02 16:28:05 UTC  CROP  X01 X01_c01.jpg scan_box=714,994,959,1117 size=700x351 on=G03
2026-12-02 16:28:06 UTC  CROP  X02 X02_c01.jpg scan_box=521,1190,1085,1322 size=700x164 on=G03
2026-12-02 16:28:06 UTC  CROP  X03 X03_c01.jpg scan_box=1376,2042,1606,2181 size=700x423 on=G04
2026-12-02 16:30:32 UTC  READINGS  places=15 letters=16 seen_sha256=47aa5a38af31577d9ae25eddc75ba9c8dbfb4041cfc5faf13e305ee709baf869
2026-12-02 16:35:04 UTC  APPLY  places=15 changed=13 page_sha256=8e29a81dc29a5a0de19e8d053a920ec8802a0166caaf6e9af2b54a3cbf93d90d answers_sha256=158f1382c14170286db17626e1ec393281d1c53d89117ad3e73215aaadc6e419 unknown_commands=0
2026-12-02 16:35:04 UTC  DONE  all conditions hold
2026-12-02 16:35:57 UTC  DONE  all conditions hold
```
