# How the run worked: Q93_30_93_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_30_93_116

Page: cote 93, scan 116. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 10 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 11 |

Changed without a close-up: P01 (none (G01 x1.00)).

## The log

```
2026-12-02 08:48:07 UTC  PLACES  places=24 pictures=7 his=0 placed_by_map=34
2026-12-02 08:48:33 UTC  CROP  P02 P02_c01.jpg scan_box=177,242,661,327 size=700x123
2026-12-02 08:48:33 UTC  CROP  P03 P03_c01.jpg scan_box=666,248,858,314 size=700x241
2026-12-02 08:48:34 UTC  CROP  P06 P06_c01.jpg scan_box=306,390,676,481 size=700x172
2026-12-02 08:48:34 UTC  CROP  P09 P09_c01.jpg scan_box=1109,458,1388,530 size=700x181
2026-12-02 08:48:34 UTC  CROP  P10 P10_c01.jpg scan_box=464,541,815,611 size=700x140
2026-12-02 08:48:34 UTC  CROP  P11 P11_c01.jpg scan_box=516,611,915,693 size=700x144
2026-12-02 08:48:34 UTC  CROP  P11 P11_c02.jpg scan_box=917,598,1460,696 size=700x126
2026-12-02 08:48:34 UTC  CROP  P15 P15_c01.jpg scan_box=979,697,1119,742 size=700x225
2026-12-02 08:48:35 UTC  CROP  P16 P16_c01.jpg scan_box=190,748,599,817 size=700x118
2026-12-02 08:48:35 UTC  CROP  P16 P16_c02.jpg scan_box=591,759,1080,812 size=700x76
2026-12-02 08:48:35 UTC  CROP  P17 P17_c01.jpg scan_box=567,859,649,916 size=700x487
2026-12-02 08:48:35 UTC  CROP  P18 P18_c01.jpg scan_box=1174,1032,1242,1108 size=626x700
2026-12-02 08:48:35 UTC  CROP  P19 P19_c01.jpg scan_box=1301,1036,1409,1090 size=700x350
2026-12-02 08:48:35 UTC  CROP  P20 P20_c01.jpg scan_box=1166,1159,1460,1241 size=700x195
2026-12-02 08:48:36 UTC  CROP  P21 P21_c01.jpg scan_box=364,1237,480,1300 size=700x380
2026-12-02 08:48:36 UTC  CROP  P22 P22_c01.jpg scan_box=194,1387,324,1466 size=700x425
2026-12-02 08:48:36 UTC  CROP  P23 P23_c01.jpg scan_box=303,1355,406,1458 size=700x700
2026-12-02 08:48:36 UTC  CROP  P24 P24_c01.jpg scan_box=612,1443,697,1499 size=700x461
2026-12-02 08:48:37 UTC  CROP  P25 P25_c01.jpg scan_box=353,1488,455,1557 size=700x474
2026-12-02 08:48:37 UTC  CROP  P26 P26_c01.jpg scan_box=1158,1563,1416,1627 size=700x174
2026-12-02 08:48:37 UTC  CROP  P29 P29_c01.jpg scan_box=195,1955,502,2040 size=700x194
2026-12-02 08:48:37 UTC  CROP  P30 P30_c01.jpg scan_box=1065,1970,1131,2020 size=700x530
2026-12-02 08:48:37 UTC  CROP  P31 P31_c01.jpg scan_box=365,2014,999,2081 size=700x74
2026-12-02 08:48:37 UTC  CROP  P32 P32_c01.jpg scan_box=207,2055,440,2107 size=700x156
2026-12-02 08:48:38 UTC  CROP  P33 P33_c01.jpg scan_box=774,2018,1294,2107 size=700x120
2026-12-02 08:48:38 UTC  CROP  P34 P34_c01.jpg scan_box=413,2097,727,2173 size=700x169
2026-12-02 08:48:38 UTC  CROP  P34 P34_c02.jpg scan_box=1082,2098,1352,2186 size=700x228
2026-12-02 08:49:33 UTC  CROP  P06 P06_c02.jpg scan_box=536,393,675,506 size=700x569
2026-12-02 08:49:33 UTC  CROP  P20 P20_c02.jpg scan_box=188,1253,369,1295 size=700x162
2026-12-02 08:49:34 UTC  CROP  P26 P26_c02.jpg scan_box=1004,1554,1442,1625 size=700x113
2026-12-02 08:50:35 UTC  READINGS  places=24 letters=46 seen_sha256=29232ca1bacc3c7f738070e6fcf58171f2d3b8fb79ae3306685d5fa1a9babb1b
2026-12-02 08:52:32 UTC  CROP  X02 X02_c01.jpg scan_box=1185,335,1281,400 size=700x474 on=G02
2026-12-02 08:52:32 UTC  CROP  X03 X03_c01.jpg scan_box=413,455,565,539 size=700x387 on=G02
2026-12-02 08:52:32 UTC  CROP  X04 X04_c01.jpg scan_box=940,461,1022,528 size=700x572 on=G02
2026-12-02 08:53:32 UTC  CROP  X05 X05_c01.jpg scan_box=791,537,858,613 size=617x700 on=G02
2026-12-02 08:58:06 UTC  APPLY  places=24 changed=18 page_sha256=ea56062fe11e1286d54f762bc1fc410f36dfaf2d20708fc1ba5c52e4e2317e12 answers_sha256=2fe8d4535b3a30eef01edd3e42f0fa32dc24f2d38a494278cfcd2839639ad503 unknown_commands=1
2026-12-02 08:58:06 UTC  DONE  all conditions hold
2026-12-02 08:58:12 UTC  DONE  all conditions hold
2026-12-02 08:58:32 UTC  DONE  all conditions hold
2026-12-02 09:02:33 UTC  DONE  all conditions hold
```
