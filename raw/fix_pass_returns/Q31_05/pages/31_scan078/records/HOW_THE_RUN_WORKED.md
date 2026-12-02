# How the run worked: Q31_05_31_078

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_05_31_078

Page: cote 31, scan 78. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:24:20 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=21
2026-12-02 08:25:32 UTC  CROP  P01 P01_c01.jpg scan_box=678,102,860,189 size=700x335
2026-12-02 08:25:32 UTC  CROP  P02 P02_c01.jpg scan_box=885,216,1264,320 size=700x192
2026-12-02 08:25:32 UTC  CROP  P03 P03_c01.jpg scan_box=303,319,450,401 size=700x390
2026-12-02 08:25:33 UTC  CROP  P04 P04_c01.jpg scan_box=550,335,637,386 size=700x410
2026-12-02 08:25:33 UTC  CROP  P05 P05_c01.jpg scan_box=835,326,1054,403 size=700x246
2026-12-02 08:25:33 UTC  CROP  P07 P07_c01.jpg scan_box=295,440,531,534 size=700x279
2026-12-02 08:25:33 UTC  CROP  P08 P08_c01.jpg scan_box=955,773,1425,859 size=700x128
2026-12-02 08:25:33 UTC  CROP  P08 P08_c02.jpg scan_box=317,868,830,998 size=700x177
2026-12-02 08:25:33 UTC  CROP  P09 P09_c01.jpg scan_box=503,1039,745,1111 size=700x208
2026-12-02 08:25:34 UTC  CROP  P10 P10_c01.jpg scan_box=1419,1012,1600,1084 size=700x278
2026-12-02 08:25:34 UTC  CROP  P11 P11_c01.jpg scan_box=380,1296,568,1396 size=700x372
2026-12-02 08:25:34 UTC  CROP  P12 P12_c01.jpg scan_box=399,1418,820,1507 size=700x148
2026-12-02 08:25:34 UTC  CROP  P13 P13_c01.jpg scan_box=565,1463,789,1601 size=700x431
2026-12-02 08:25:34 UTC  CROP  P16 P16_c01.jpg scan_box=672,1626,1011,1749 size=700x254
2026-12-02 08:25:34 UTC  CROP  P17 P17_c01.jpg scan_box=1316,1638,1449,1739 size=700x532
2026-12-02 08:25:35 UTC  CROP  P18 P18_c01.jpg scan_box=1126,1754,1297,1832 size=700x319
2026-12-02 08:25:35 UTC  CROP  P19 P19_c01.jpg scan_box=529,1976,725,2048 size=700x257
2026-12-02 08:25:35 UTC  CROP  P20 P20_c01.jpg scan_box=405,2024,782,2150 size=700x234
2026-12-02 08:25:35 UTC  CROP  P21 P21_c01.jpg scan_box=1064,2036,1632,2138 size=700x126
2026-12-02 08:25:35 UTC  CROP  P23 P23_c01.jpg scan_box=50,964,220,1239 size=433x700 on=page.jpg
2026-12-02 08:25:35 UTC  CROP  P26 P26_c01.jpg scan_box=19,2068,120,2169 size=700x700 on=page.jpg
2026-12-02 08:26:41 UTC  CROP  P20 P20_c02.jpg scan_box=821,2050,1038,2136 size=700x277 on=G04
2026-12-02 08:26:41 UTC  CROP  P16 P16_c02.jpg scan_box=836,1629,1274,1757 size=700x205 on=G03
2026-12-02 08:26:41 UTC  CROP  P08 P08_c03.jpg scan_box=394,874,818,938 size=700x106 on=G02
2026-12-02 08:27:50 UTC  READINGS  places=21 letters=41 seen_sha256=35746193d6a8092d61aad34727a02c0231c7327e55cbef026f11a1d771850f73
2026-12-02 08:29:21 UTC  CROP  X01 X01_c01.jpg scan_box=667,1623,893,1751 size=700x396 on=G03
2026-12-02 08:29:57 UTC  CROP  X02 X02_c01.jpg scan_box=839,1631,1273,1762 size=700x211 on=G03
2026-12-02 08:31:01 UTC  APPLY  places=21 changed=9 page_sha256=b26c256b09e556a6fbcd22ce33f8718fa922d07d9a56f6b26de3e149be47b667 answers_sha256=367b675efad59f62bcbcc4b107e47843af7ab817abbb031b4d396647c4ad5b4e unknown_commands=0
2026-12-02 08:31:01 UTC  DONE  all conditions hold
2026-12-02 09:03:05 UTC  DONE  all conditions hold
```
