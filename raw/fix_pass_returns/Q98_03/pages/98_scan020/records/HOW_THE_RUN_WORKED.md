# How the run worked: Q98_03_98_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_03_98_020

Page: cote 98, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: X01 (none (G01 x0.89)).

## The log

```
2026-12-02 11:47:32 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-02 11:49:13 UTC  CROP  P01 P01_c01.jpg scan_box=668,87,806,141 size=700x274
2026-12-02 11:49:13 UTC  CROP  P02 P02_c01.jpg scan_box=428,161,613,244 size=700x314
2026-12-02 11:49:13 UTC  CROP  P03 P03_c01.jpg scan_box=784,254,1216,390 size=700x220
2026-12-02 11:49:14 UTC  CROP  P03 P03_c02.jpg scan_box=1163,293,1619,396 size=700x158
2026-12-02 11:49:14 UTC  CROP  P04 P04_c01.jpg scan_box=464,379,639,453 size=700x296
2026-12-02 11:49:14 UTC  CROP  P05 P05_c01.jpg scan_box=275,445,587,541 size=700x215
2026-12-02 11:49:14 UTC  CROP  P07 P07_c01.jpg scan_box=468,555,659,662 size=700x392
2026-12-02 11:49:14 UTC  CROP  P09 P09_c01.jpg scan_box=365,873,482,943 size=700x419
2026-12-02 11:49:15 UTC  CROP  P09 P09_c02.jpg scan_box=179,862,282,1000 size=522x700 on=page.jpg
2026-12-02 11:49:15 UTC  CROP  P12 P12_c01.jpg scan_box=811,1329,1133,1431 size=700x222
2026-12-02 11:49:15 UTC  CROP  P12 P12_c02.jpg scan_box=370,1327,626,1424 size=700x265
2026-12-02 11:49:15 UTC  CROP  P13 P13_c01.jpg scan_box=380,1652,913,1729 size=700x101
2026-12-02 11:49:15 UTC  CROP  P14 P14_c01.jpg scan_box=1377,1614,1680,1710 size=700x222 on=page.jpg
2026-12-02 11:49:15 UTC  CROP  P15 P15_c01.jpg scan_box=45,170,378,303 size=700x280 on=G01
2026-12-02 11:49:16 UTC  CROP  P16 P16_c01.jpg scan_box=1413,862,1657,1061 size=700x571 on=G03
2026-12-02 11:50:32 UTC  CROP  P02 P02_c02.jpg scan_box=1172,127,1649,288 size=700x236
2026-12-02 11:50:32 UTC  CROP  P03 P03_c03.jpg scan_box=839,372,1318,416 size=700x64
2026-12-02 11:51:29 UTC  READINGS  places=12 letters=24 seen_sha256=9d40b5ee5626b9d21b3bd5a13e8a240613d8b522a0bd08c3dcf007264be7e96f
2026-12-02 11:55:24 UTC  CROP  X02 X02_c01.jpg scan_box=998,1449,1255,1517 size=700x185 on=G05
2026-12-02 11:56:46 UTC  APPLY  places=12 changed=7 page_sha256=92cc3531d51794cd571921b32a069e6e38f1144fce4dd6bed7380671958a909c answers_sha256=5206d9e87c3bbc6d1651094ecfc642f1042b0579b7f3dcea377ed21fcaa66d36 unknown_commands=0
2026-12-02 11:56:46 UTC  DONE  all conditions hold
2026-12-02 12:40:29 UTC  DONE  all conditions hold
2026-12-02 12:44:11 UTC  DONE  all conditions hold
```
