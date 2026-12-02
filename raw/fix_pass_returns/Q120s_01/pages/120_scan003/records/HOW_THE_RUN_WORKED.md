# How the run worked: Q120s_01_120_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q120s_01_120_003

Page: cote 120, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:11 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=37
2026-12-02 15:43:59 UTC  CROP  P02 P02_c01.jpg scan_box=134,228,242,327 size=700x642
2026-12-02 15:44:00 UTC  CROP  P05 P05_c01.jpg scan_box=151,409,247,505 size=700x700
2026-12-02 15:44:00 UTC  CROP  P07 P07_c01.jpg scan_box=1450,530,1582,607 size=700x408
2026-12-02 15:44:00 UTC  CROP  P08 P08_c01.jpg scan_box=821,617,1125,693 size=700x175
2026-12-02 15:44:00 UTC  CROP  P16 P16_c01.jpg scan_box=1372,1036,1489,1112 size=700x455
2026-12-02 15:44:00 UTC  CROP  P21 P21_c01.jpg scan_box=485,1423,660,1496 size=700x292
2026-12-02 15:44:00 UTC  CROP  P23 P23_c01.jpg scan_box=883,1540,1100,1622 size=700x265
2026-12-02 15:44:01 UTC  CROP  P25 P25_c01.jpg scan_box=879,1615,1291,1689 size=700x126
2026-12-02 15:44:01 UTC  CROP  P27 P27_c01.jpg scan_box=475,1673,1216,1732 size=700x56
2026-12-02 15:44:01 UTC  CROP  P29 P29_c01.jpg scan_box=378,1816,847,1902 size=700x128
2026-12-02 15:44:01 UTC  CROP  P30 P30_c01.jpg scan_box=1250,1748,1623,1830 size=700x154
2026-12-02 15:44:01 UTC  CROP  P32 P32_c01.jpg scan_box=1291,1909,1621,1986 size=700x163
2026-12-02 15:44:02 UTC  CROP  P35 P35_c01.jpg scan_box=901,2235,1000,2281 size=700x325
2026-12-02 15:44:02 UTC  CROP  P36 P36_c01.jpg scan_box=1339,2203,1444,2273 size=700x467
2026-12-02 15:44:02 UTC  CROP  P38 P38_c01.jpg scan_box=18,8,329,323 size=691x700 on=G01
2026-12-02 15:44:02 UTC  CROP  P39 P39_c01.jpg scan_box=7,478,447,703 size=700x358 on=page.jpg
2026-12-02 15:44:02 UTC  CROP  P40 P40_c01.jpg scan_box=8,1511,402,1786 size=700x489 on=G04
2026-12-02 15:44:03 UTC  CROP  P41 P41_c01.jpg scan_box=1,1780,279,1993 size=700x536 on=G04
2026-12-02 15:44:03 UTC  CROP  P17 P17_c01.jpg scan_box=734,1123,1017,1195 size=700x178 on=G03
2026-12-02 15:44:03 UTC  CROP  X01 X01_c01.jpg scan_box=603,2284,807,2334 size=700x172 on=G05
2026-12-02 15:46:41 UTC  READINGS  places=18 letters=20 seen_sha256=da9101d18b9adbf30bf04ed899c3a53836290536b32476ec47eb9ad2841dbc9b
2026-12-02 15:48:06 UTC  CROP  P31 P31_c01.jpg scan_box=753,1896,914,1979 size=700x361 on=G04
2026-12-02 15:48:06 UTC  CROP  P33 P33_c01.jpg scan_box=707,2039,855,2120 size=700x383 on=G05
2026-12-02 15:48:06 UTC  CROP  P37 P37_c01.jpg scan_box=572,2217,815,2331 size=700x328 on=G05
2026-12-02 15:48:07 UTC  CROP  X02 X02_c01.jpg scan_box=301,1292,506,1347 size=700x188 on=G03
2026-12-02 15:48:07 UTC  CROP  X03 X03_c01.jpg scan_box=1008,2110,1542,2204 size=700x123 on=G05
2026-12-02 15:50:18 UTC  CROP  X04 X04_c01.jpg scan_box=1020,2143,1215,2207 size=700x230 on=G05
2026-12-02 15:52:26 UTC  APPLY  places=18 changed=12 page_sha256=8eeb8100643b9893444187d3176c40ca07c7ae4275c53f55732c80e5e097632d answers_sha256=9fe8e237d9a64b167122c9a04ff44be2a093d61dc120ecd686583c5610e91cd4 unknown_commands=0
2026-12-02 15:52:26 UTC  DONE  all conditions hold
```
