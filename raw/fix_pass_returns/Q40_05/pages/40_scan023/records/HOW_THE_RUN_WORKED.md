# How the run worked: Q40_05_40_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_05_40_023

Page: cote 40, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:33:58 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=31
2026-12-02 11:34:41 UTC  CROP  P01 P01_c01.jpg scan_box=503,145,690,232 size=700x326
2026-12-02 11:34:41 UTC  CROP  P03 P03_c01.jpg scan_box=1504,171,1675,246 size=700x307
2026-12-02 11:34:41 UTC  CROP  P07 P07_c01.jpg scan_box=339,339,482,412 size=700x357
2026-12-02 11:34:41 UTC  CROP  P08 P08_c01.jpg scan_box=538,335,703,409 size=700x314
2026-12-02 11:34:41 UTC  CROP  P10 P10_c01.jpg scan_box=1315,449,1523,534 size=700x286
2026-12-02 11:34:41 UTC  CROP  P14 P14_c01.jpg scan_box=719,607,908,691 size=700x311
2026-12-02 11:34:42 UTC  CROP  P15 P15_c01.jpg scan_box=1112,611,1475,687 size=700x147
2026-12-02 11:34:42 UTC  CROP  P16 P16_c01.jpg scan_box=1136,835,1191,897 size=621x700
2026-12-02 11:34:42 UTC  CROP  P17 P17_c01.jpg scan_box=1188,834,1295,887 size=700x347
2026-12-02 11:34:42 UTC  CROP  P18 P18_c01.jpg scan_box=659,930,1133,997 size=700x99
2026-12-02 11:34:42 UTC  CROP  P21 P21_c01.jpg scan_box=632,1021,752,1091 size=700x408
2026-12-02 11:34:42 UTC  CROP  P23 P23_c01.jpg scan_box=710,1329,936,1406 size=700x238
2026-12-02 11:34:43 UTC  CROP  P25 P25_c01.jpg scan_box=1263,1422,1371,1497 size=700x486
2026-12-02 11:34:43 UTC  CROP  P26 P26_c01.jpg scan_box=274,1598,597,1697 size=700x215
2026-12-02 11:34:43 UTC  CROP  P27 P27_c01.jpg scan_box=811,1618,937,1677 size=700x328
2026-12-02 11:34:43 UTC  CROP  P28 P28_c01.jpg scan_box=544,1677,721,1771 size=700x372
2026-12-02 11:34:44 UTC  CROP  P29 P29_c01.jpg scan_box=1027,1895,1110,1958 size=700x531
2026-12-02 11:34:44 UTC  CROP  P31 P31_c01.jpg scan_box=1153,2124,1281,2187 size=700x345
2026-12-02 11:35:59 UTC  READINGS  places=18 letters=35 seen_sha256=7368cca10f408887b0d38d244782e80f8c60292d2244bea6d0713a702b1760c1
2026-12-02 11:38:22 UTC  APPLY  places=18 changed=4 page_sha256=7a990f78f1bd952f6f2172303144a37dbb7f4f86e54f3db2a385f6ed82bda1ea answers_sha256=e2c39215df67e8bb57ce608afa57a7ff59bc1de418292d23ab8cdd015dfa1899 unknown_commands=0
2026-12-02 11:38:22 UTC  DONE  all conditions hold
2026-12-02 11:59:58 UTC  DONE  all conditions hold
```
