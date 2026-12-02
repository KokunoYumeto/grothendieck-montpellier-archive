# How the run worked: Q1_38_1_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_38_1_016

Page: cote 1, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:22:50 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=14
2026-12-02 09:23:21 UTC  CROP  P03 P03_c01.jpg scan_box=1240,53,1514,162 size=700x278
2026-12-02 09:23:21 UTC  CROP  P04 P04_c01.jpg scan_box=204,151,372,249 size=700x408
2026-12-02 09:23:21 UTC  CROP  P05 P05_c01.jpg scan_box=536,177,737,242 size=700x226
2026-12-02 09:23:21 UTC  CROP  P06 P06_c01.jpg scan_box=1003,179,1382,248 size=700x127
2026-12-02 09:23:21 UTC  CROP  P07 P07_c01.jpg scan_box=221,242,397,313 size=700x282
2026-12-02 09:23:21 UTC  CROP  P08 P08_c01.jpg scan_box=572,246,774,315 size=700x239
2026-12-02 09:23:22 UTC  CROP  P11 P11_c01.jpg scan_box=240,464,340,549 size=700x595
2026-12-02 09:23:22 UTC  CROP  P12 P12_c01.jpg scan_box=401,476,784,556 size=700x146
2026-12-02 09:23:22 UTC  CROP  P14 P14_c01.jpg scan_box=616,1020,1390,1182 size=700x147
2026-12-02 09:23:22 UTC  CROP  P14 P14_c02.jpg scan_box=516,1520,1032,1643 size=700x167
2026-12-02 09:23:22 UTC  CROP  P14 P14_c03.jpg scan_box=1054,1730,1370,1869 size=700x308
2026-12-02 09:23:22 UTC  CROP  P15 P15_c01.jpg scan_box=10,21,336,588 size=402x700 on=page.jpg
2026-12-02 09:23:23 UTC  CROP  P15 P15_c02.jpg scan_box=7,573,339,1194 size=374x700 on=page.jpg
2026-12-02 09:23:23 UTC  CROP  P16 P16_c01.jpg scan_box=3,1204,372,1712 size=508x700 on=page.jpg
2026-12-02 09:23:37 UTC  CROP  P16 P16_c02.jpg scan_box=3,1595,379,1840 size=700x456 on=page.jpg
2026-12-02 09:25:46 UTC  READINGS  places=13 letters=26 seen_sha256=dbc028ecaf71e6e12da2ca3cd2ac5bee15b01de96882242351ff4571e9451c9b
2026-12-02 09:27:39 UTC  APPLY  places=13 changed=4 page_sha256=72c32222a846c136e220e397d21b0e1489b137946bc912fc19ab524c899a2295 answers_sha256=d44ef6cdc56a213d341400d9ffd6101a3307d043a64b1bceb6ffa49653849af9 unknown_commands=0
2026-12-02 09:27:39 UTC  DONE  all conditions hold
2026-12-02 09:35:29 UTC  DONE  all conditions hold
```
