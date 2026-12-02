# How the run worked: Q14_12_14_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_12_14_044

Page: cote 14, scan 44. Written by tools/done.py from out/progress.log, 2026-12-02 13:05:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 16 |

| decided by | places |
|---|---|
| PAGE | 1 |
| PLAIN | 3 |
| SKELETON | 3 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:39 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=20
2026-12-02 13:02:35 UTC  CROP  P01 P01_c01.jpg scan_box=1407,551,1598,604 size=700x194
2026-12-02 13:02:35 UTC  CROP  P02 P02_c01.jpg scan_box=495,707,770,748 size=700x104
2026-12-02 13:02:35 UTC  CROP  P03 P03_c01.jpg scan_box=979,752,1117,798 size=700x233
2026-12-02 13:02:36 UTC  CROP  P04 P04_c01.jpg scan_box=252,803,348,854 size=700x372
2026-12-02 13:02:36 UTC  CROP  P06 P06_c01.jpg scan_box=447,802,642,852 size=700x179
2026-12-02 13:02:36 UTC  CROP  P07 P07_c01.jpg scan_box=947,848,1180,908 size=700x180
2026-12-02 13:02:36 UTC  CROP  P09 P09_c01.jpg scan_box=253,987,486,1042 size=700x165
2026-12-02 13:02:36 UTC  CROP  P12 P12_c01.jpg scan_box=1103,1231,1164,1285 size=700x620
2026-12-02 13:02:37 UTC  CROP  P13 P13_c01.jpg scan_box=909,1380,969,1443 size=667x700
2026-12-02 13:02:37 UTC  CROP  P14 P14_c01.jpg scan_box=1138,1378,1220,1440 size=700x529
2026-12-02 13:02:37 UTC  CROP  P15 P15_c01.jpg scan_box=1317,1477,1429,1565 size=700x550
2026-12-02 13:02:37 UTC  CROP  P16 P16_c01.jpg scan_box=606,1531,666,1588 size=700x665
2026-12-02 13:02:38 UTC  CROP  P17 P17_c01.jpg scan_box=745,1526,856,1589 size=700x397
2026-12-02 13:02:38 UTC  CROP  P18 P18_c01.jpg scan_box=1508,1541,1575,1602 size=700x637
2026-12-02 13:02:38 UTC  CROP  P19 P19_c01.jpg scan_box=674,1780,967,1844 size=700x153
2026-12-02 13:02:38 UTC  CROP  P20 P20_c01.jpg scan_box=866,1838,1176,1902 size=700x145
2026-12-02 13:03:06 UTC  READINGS  places=16 letters=32 seen_sha256=c5ecd313a821776b5055209c61cbf30a10bf4106c6ea07660bd087574468c999
2026-12-02 13:03:31 UTC  CROP  X01 X01_c01.jpg scan_box=15,18,186,148 size=700x532 on=page.jpg
2026-12-02 13:03:31 UTC  CROP  X02 X02_c01.jpg scan_box=249,1442,541,1500 size=700x139 on=G06
2026-12-02 13:05:05 UTC  APPLY  places=16 changed=0 page_sha256=b29dd0e16b39387370a64f96420ebff7ce0204f268d49efd6f00c15c103e1b9b answers_sha256=47abdc95c8ddfae43808e8cef54f78b9f41655d5017ff8782bd9d81886c9305e unknown_commands=0
2026-12-02 13:05:05 UTC  DONE  all conditions hold
2026-12-02 13:05:54 UTC  DONE  all conditions hold
```
