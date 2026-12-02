# How the run worked: Q23_13_23_094

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_13_23_094

Page: cote 23, scan 94. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 5 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:13:40 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=39
2026-12-02 09:14:41 UTC  CROP  P01 P01_c01.jpg scan_box=895,31,1258,167 size=700x262
2026-12-02 09:14:42 UTC  CROP  P02 P02_c01.jpg scan_box=243,140,704,270 size=700x197
2026-12-02 09:14:42 UTC  CROP  P04 P04_c01.jpg scan_box=923,165,1432,274 size=700x150
2026-12-02 09:14:42 UTC  CROP  P05 P05_c01.jpg scan_box=306,377,932,471 size=700x105
2026-12-02 09:14:42 UTC  CROP  P06 P06_c01.jpg scan_box=429,480,576,555 size=700x357
2026-12-02 09:14:42 UTC  CROP  P08 P08_c01.jpg scan_box=1374,548,1492,624 size=700x451
2026-12-02 09:14:42 UTC  CROP  P09 P09_c01.jpg scan_box=1501,557,1593,629 size=700x548
2026-12-02 09:14:42 UTC  CROP  P12 P12_c01.jpg scan_box=780,666,1412,745 size=700x87
2026-12-02 09:14:43 UTC  CROP  P13 P13_c01.jpg scan_box=630,774,705,835 size=700x569
2026-12-02 09:14:43 UTC  CROP  P16 P16_c01.jpg scan_box=619,857,790,939 size=700x336
2026-12-02 09:14:43 UTC  CROP  P17 P17_c01.jpg scan_box=791,840,1027,944 size=700x308
2026-12-02 09:14:43 UTC  CROP  P19 P19_c01.jpg scan_box=920,984,1198,1079 size=700x239
2026-12-02 09:14:43 UTC  CROP  P20 P20_c01.jpg scan_box=825,1072,1142,1178 size=700x234
2026-12-02 09:14:43 UTC  CROP  P21 P21_c01.jpg scan_box=1458,1106,1659,1208 size=700x355
2026-12-02 09:14:43 UTC  CROP  P25 P25_c01.jpg scan_box=1222,1606,1327,1677 size=700x473
2026-12-02 09:14:44 UTC  CROP  P26 P26_c01.jpg scan_box=1487,1579,1629,1697 size=700x582
2026-12-02 09:14:44 UTC  CROP  P28 P28_c01.jpg scan_box=752,1717,952,1812 size=700x332
2026-12-02 09:14:44 UTC  CROP  P32 P32_c01.jpg scan_box=1384,1808,1455,1880 size=690x700
2026-12-02 09:14:44 UTC  CROP  P34 P34_c01.jpg scan_box=1182,1901,1567,1985 size=700x153
2026-12-02 09:14:44 UTC  CROP  P39 P39_c01.jpg scan_box=1200,2081,1359,2130 size=700x216
2026-12-02 09:14:44 UTC  CROP  X01 X01_c01.jpg scan_box=759,612,1145,681 size=700x125 on=G02
2026-12-02 09:15:55 UTC  READINGS  places=20 letters=39 seen_sha256=90162cf14ce24ad3048b3380463a79020f53e417eef9c21ab600c8cfa542aaa4
2026-12-02 09:17:36 UTC  CROP  X01 X01_c02.jpg scan_box=1160,617,1392,682 size=700x196 on=G02
2026-12-02 09:17:36 UTC  CROP  X02 X02_c01.jpg scan_box=1213,94,1461,168 size=700x209 on=G01
2026-12-02 09:21:20 UTC  APPLY-STOPPED  out/extra.tsv, row 2: the text under `before` stands 2 times in sealed/base.tex; give a stretch that stands there once, copied exactly (a word or two beside it as they stand, in both columns).
2026-12-02 09:22:13 UTC  APPLY  places=20 changed=8 page_sha256=0f1c7ea663701460a1324230730f0d6420d1119a70bfd164f2d55214ad47ee0a answers_sha256=b47b9e82aa2ee3b8ca21e9bcbae97a32e2a27a5d26be04289f7efb655a02e6c3 unknown_commands=0
2026-12-02 09:22:13 UTC  DONE  all conditions hold
2026-12-02 09:39:46 UTC  DONE  all conditions hold
2026-12-02 09:40:11 UTC  DONE  all conditions hold
```
