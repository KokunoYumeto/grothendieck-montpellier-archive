# How the run worked: Q161x2_05_161-2_052

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_05_161-2_052

Page: cote 161-2, scan 52. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:28:30 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 08:29:16 UTC  CROP  P01 P01_c01.jpg scan_box=1291,67,1489,132 size=700x230
2026-12-02 08:29:16 UTC  CROP  P02 P02_c01.jpg scan_box=205,221,368,290 size=700x296
2026-12-02 08:29:16 UTC  CROP  P03 P03_c01.jpg scan_box=337,232,402,279 size=700x506
2026-12-02 08:29:16 UTC  CROP  P04 P04_c01.jpg scan_box=390,222,452,298 size=571x700
2026-12-02 08:29:16 UTC  CROP  P06 P06_c01.jpg scan_box=614,359,740,420 size=700x339
2026-12-02 08:29:16 UTC  CROP  P07 P07_c01.jpg scan_box=759,333,1116,399 size=700x129
2026-12-02 08:29:17 UTC  CROP  P08 P08_c01.jpg scan_box=1109,337,1274,397 size=700x255
2026-12-02 08:29:17 UTC  CROP  P11 P11_c01.jpg scan_box=567,493,760,613 size=700x435
2026-12-02 08:29:17 UTC  CROP  P11 P11_c02.jpg scan_box=590,564,785,712 size=700x531
2026-12-02 08:29:17 UTC  CROP  P12 P12_c01.jpg scan_box=817,492,1134,695 size=700x448
2026-12-02 08:29:17 UTC  CROP  P13 P13_c01.jpg scan_box=538,743,794,851 size=700x295
2026-12-02 08:29:17 UTC  CROP  P13 P13_c02.jpg scan_box=864,728,1447,808 size=700x96
2026-12-02 08:29:17 UTC  CROP  P14 P14_c01.jpg scan_box=376,982,599,1083 size=700x317
2026-12-02 08:29:18 UTC  CROP  P15 P15_c01.jpg scan_box=628,1046,1176,1133 size=700x111
2026-12-02 08:29:18 UTC  CROP  P15 P15_c02.jpg scan_box=1188,1027,1587,1136 size=700x191
2026-12-02 08:29:18 UTC  CROP  P16 P16_c01.jpg scan_box=467,1140,670,1216 size=700x262
2026-12-02 08:29:18 UTC  CROP  P17 P17_c01.jpg scan_box=366,1211,519,1298 size=700x398
2026-12-02 08:29:18 UTC  CROP  P19 P19_c01.jpg scan_box=706,1341,808,1436 size=700x652 on=G03
2026-12-02 08:29:18 UTC  CROP  P20 P20_c01.jpg scan_box=614,1472,1036,1727 size=700x423
2026-12-02 08:29:19 UTC  CROP  P21 P21_c01.jpg scan_box=205,1745,654,1890 size=700x226
2026-12-02 08:29:19 UTC  CROP  P21 P21_c02.jpg scan_box=686,1749,928,1843 size=700x272
2026-12-02 08:29:19 UTC  CROP  P22 P22_c01.jpg scan_box=986,1466,1692,1791 size=700x322 on=page.jpg
2026-12-02 08:29:19 UTC  CROP  P23 P23_c01.jpg scan_box=643,1506,994,1724 size=700x435 on=G05
2026-12-02 08:30:39 UTC  READINGS  places=19 letters=35 seen_sha256=de5b530ef490312c5e32b197d953e52568094a215d3a6752ba4360b548e1979a
2026-12-02 08:31:14 UTC  CROP  P13 P13_c03.jpg scan_box=220,792,384,867 size=700x320 on=G02
2026-12-02 08:31:14 UTC  CROP  P15 P15_c03.jpg scan_box=996,1032,1157,1123 size=700x396 on=G03
2026-12-02 08:31:15 UTC  CROP  P22 P22_c02.jpg scan_box=1077,1521,1500,1626 size=700x174 on=G04
2026-12-02 08:33:26 UTC  APPLY  places=19 changed=9 page_sha256=df6476d81e986d66095ca205ad2ce20851fa6087f3fe99ece5d7d3ec740f87d3 answers_sha256=f90a84a62398f776df40f782be8aa18db85a1e8ea7b98d416b111f8f5e72c4c6 unknown_commands=0
2026-12-02 08:33:26 UTC  DONE  all conditions hold
2026-12-02 08:49:37 UTC  DONE  all conditions hold
```
