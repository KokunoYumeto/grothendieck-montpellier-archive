# How the run worked: Q161x2_11_161-2_095

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_11_161-2_095

Page: cote 161-2, scan 95. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 21 |
| low | 5 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 13 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:35 UTC  PLACES  places=28 pictures=7 his=0 placed_by_map=28
2026-12-02 08:35:02 UTC  CROP  P01 P01_c01.jpg scan_box=218,390,685,588 size=700x297
2026-12-02 08:35:02 UTC  CROP  P02 P02_c01.jpg scan_box=460,601,960,811 size=700x294
2026-12-02 08:35:02 UTC  CROP  P02 P02_c02.jpg scan_box=1286,794,1617,866 size=700x152
2026-12-02 08:35:02 UTC  CROP  P03 P03_c01.jpg scan_box=576,854,1267,933 size=700x80
2026-12-02 08:35:03 UTC  CROP  P04 P04_c01.jpg scan_box=769,907,1030,1012 size=700x282
2026-12-02 08:35:03 UTC  CROP  P09 P09_c01.jpg scan_box=816,1147,1016,1221 size=700x259
2026-12-02 08:35:03 UTC  CROP  P10 P10_c01.jpg scan_box=544,1246,809,1295 size=700x129
2026-12-02 08:35:03 UTC  CROP  P11 P11_c01.jpg scan_box=1170,1229,1505,1290 size=700x127
2026-12-02 08:35:03 UTC  CROP  P15 P15_c01.jpg scan_box=584,1436,890,1490 size=700x124
2026-12-02 08:35:03 UTC  CROP  P16 P16_c01.jpg scan_box=229,1481,327,1565 size=700x600
2026-12-02 08:35:04 UTC  CROP  P17 P17_c01.jpg scan_box=251,1496,451,1564 size=700x238
2026-12-02 08:35:04 UTC  CROP  P18 P18_c01.jpg scan_box=854,1501,1250,1563 size=700x110
2026-12-02 08:35:04 UTC  CROP  P19 P19_c01.jpg scan_box=1135,1570,1422,1633 size=700x154
2026-12-02 08:35:04 UTC  CROP  P20 P20_c01.jpg scan_box=560,1632,802,1779 size=700x425
2026-12-02 08:35:04 UTC  CROP  P21 P21_c01.jpg scan_box=1167,1633,1600,1737 size=700x168
2026-12-02 08:35:04 UTC  CROP  P21 P21_c02.jpg scan_box=848,1759,1037,1854 size=700x352
2026-12-02 08:36:31 UTC  CROP  P23 P23_c01.jpg scan_box=1002,1911,1278,1976 size=700x165
2026-12-02 08:36:31 UTC  CROP  P24 P24_c01.jpg scan_box=1246,1996,1491,2042 size=700x131
2026-12-02 08:36:31 UTC  CROP  P25 P25_c01.jpg scan_box=300,2026,984,2086 size=700x61
2026-12-02 08:36:31 UTC  CROP  P26 P26_c01.jpg scan_box=340,2126,587,2185 size=700x167
2026-12-02 08:36:32 UTC  CROP  P27 P27_c01.jpg scan_box=698,2112,1019,2180 size=700x148
2026-12-02 08:36:32 UTC  CROP  P28 P28_c01.jpg scan_box=432,2167,1285,2212 size=700x37
2026-12-02 08:36:32 UTC  CROP  P29 P29_c01.jpg scan_box=15,920,263,1103 size=700x517 on=page.jpg
2026-12-02 08:36:32 UTC  CROP  P31 P31_c01.jpg scan_box=0,1304,325,1556 size=700x543 on=page.jpg
2026-12-02 08:36:32 UTC  CROP  P33 P33_c01.jpg scan_box=1483,2159,1588,2210 size=700x340 on=G06
2026-12-02 08:36:32 UTC  CROP  P16 P16_c02.jpg scan_box=224,1447,433,1590 size=700x479 on=page.jpg
2026-12-02 08:38:18 UTC  READINGS  places=28 letters=53 seen_sha256=90be2fc942855c57005031d2f8141a7488f8d70a6cdd69a749deae5218499e8f
2026-12-02 08:40:33 UTC  CROP  P02 P02_c03.jpg scan_box=555,609,637,668 size=700x504
2026-12-02 08:40:33 UTC  CROP  P15 P15_c02.jpg scan_box=668,1430,748,1484 size=700x472
2026-12-02 08:40:33 UTC  CROP  P19 P19_c02.jpg scan_box=416,1573,618,1633 size=700x208
2026-12-02 08:40:34 UTC  CROP  X01 X01_c01.jpg scan_box=1129,1570,1439,1633 size=700x142 on=G04
2026-12-02 08:40:34 UTC  CROP  P31 P31_c02.jpg scan_box=154,1342,309,1439 size=700x438 on=page.jpg
2026-12-02 08:41:28 UTC  CROP  X02 X02_c01.jpg scan_box=15,944,232,1087 size=700x461 on=page.jpg
2026-12-02 08:44:04 UTC  APPLY  places=28 changed=12 page_sha256=3632b6a6d73860b7dcdf95d343e51caebff4795a6f7810e4607cc408e35a34bd answers_sha256=06afb7892bffde8152a683034bfb000d0bd6f8b48eb99e1768455acf0ff06821 unknown_commands=0
2026-12-02 08:44:04 UTC  DONE  all conditions hold
2026-12-02 08:54:17 UTC  APPLY  places=28 changed=12 page_sha256=afbc4d467f7a3549982b1f2904e0a86e87447230825c57ad48f4bdff0650481d answers_sha256=95855162f781157ecf1f19b1888afbfa3b543e10aabd65fb081c66bca21b9288 unknown_commands=0
2026-12-02 08:54:17 UTC  DONE  all conditions hold
2026-12-02 08:55:46 UTC  DONE  all conditions hold
```
