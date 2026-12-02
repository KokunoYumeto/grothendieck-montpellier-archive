# How the run worked: Q98_05_98_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_05_98_035

Page: cote 98, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:51 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=30
2026-12-02 11:43:18 UTC  CROP  P01 P01_c01.jpg scan_box=482,63,642,144 size=700x354
2026-12-02 11:43:18 UTC  CROP  P04 P04_c01.jpg scan_box=332,235,456,311 size=700x429
2026-12-02 11:43:19 UTC  CROP  P05 P05_c01.jpg scan_box=845,233,1185,387 size=700x317
2026-12-02 11:43:19 UTC  CROP  P05 P05_c02.jpg scan_box=1456,241,1654,413 size=700x608
2026-12-02 11:43:19 UTC  CROP  P06 P06_c01.jpg scan_box=189,419,416,506 size=700x268
2026-12-02 11:43:19 UTC  CROP  P08 P08_c01.jpg scan_box=1443,619,1634,707 size=700x323
2026-12-02 11:43:20 UTC  CROP  P09 P09_c01.jpg scan_box=1599,603,1683,688 size=692x700 on=page.jpg
2026-12-02 11:43:20 UTC  CROP  P12 P12_c01.jpg scan_box=679,784,821,873 size=700x439
2026-12-02 11:43:20 UTC  CROP  P13 P13_c01.jpg scan_box=837,794,973,876 size=700x422
2026-12-02 11:43:20 UTC  CROP  P17 P17_c01.jpg scan_box=1323,901,1468,988 size=700x420
2026-12-02 11:43:20 UTC  CROP  P18 P18_c01.jpg scan_box=1476,903,1652,991 size=700x350
2026-12-02 11:43:21 UTC  CROP  P19 P19_c01.jpg scan_box=673,1020,909,1151 size=700x389
2026-12-02 11:43:21 UTC  CROP  P19 P19_c02.jpg scan_box=903,1050,1132,1166 size=700x355
2026-12-02 11:43:21 UTC  CROP  P19 P19_c03.jpg scan_box=1118,1015,1522,1151 size=700x236
2026-12-02 11:43:21 UTC  CROP  P21 P21_c01.jpg scan_box=579,1392,968,1483 size=700x164
2026-12-02 11:43:22 UTC  CROP  P22 P22_c01.jpg scan_box=623,1482,800,1587 size=700x415
2026-12-02 11:43:22 UTC  CROP  P22 P22_c02.jpg scan_box=798,1475,1254,1587 size=700x172
2026-12-02 11:43:22 UTC  CROP  P23 P23_c01.jpg scan_box=1118,1604,1619,1730 size=700x176
2026-12-02 11:43:22 UTC  CROP  P24 P24_c01.jpg scan_box=608,1672,887,1774 size=700x256
2026-12-02 11:43:22 UTC  CROP  P24 P24_c02.jpg scan_box=975,1678,1331,1783 size=700x206
2026-12-02 11:43:23 UTC  CROP  P25 P25_c01.jpg scan_box=508,1897,773,1979 size=700x217
2026-12-02 11:43:23 UTC  CROP  P27 P27_c01.jpg scan_box=1162,1861,1542,1972 size=700x204
2026-12-02 11:43:23 UTC  CROP  P28 P28_c01.jpg scan_box=1425,1918,1500,1985 size=700x625
2026-12-02 11:43:24 UTC  CROP  P29 P29_c01.jpg scan_box=699,1996,1153,2080 size=700x130
2026-12-02 11:43:24 UTC  CROP  P29 P29_c02.jpg scan_box=1231,2000,1660,2086 size=700x140
2026-12-02 11:43:24 UTC  CROP  P30 P30_c01.jpg scan_box=320,2071,842,2134 size=700x84
2026-12-02 11:43:24 UTC  CROP  P31 P31_c01.jpg scan_box=38,19,207,237 size=543x700
2026-12-02 11:44:35 UTC  CROP  P30 P30_c02.jpg scan_box=326,2073,396,2133 size=700x600
2026-12-02 11:45:31 UTC  READINGS  places=21 letters=39 seen_sha256=1363e525d86412d07e45bc6c2b1f20fac6e27f3f2c64494221a933d2e1b7600d
2026-12-02 11:47:38 UTC  CROP  X01 X01_c01.jpg scan_box=217,460,606,510 size=700x90 on=G01
2026-12-02 11:49:06 UTC  APPLY  places=21 changed=12 page_sha256=9b11ca47a5df44594efeeec5efbf4583f9724fb9e0eb1a65ca3a45fd8a77919f answers_sha256=3b9ec9f17e40a826aa2cba66da7856c04321c29bf400d90a2940e14ab80d2402 unknown_commands=0
2026-12-02 11:49:06 UTC  DONE  all conditions hold
2026-12-02 12:08:24 UTC  APPLY  places=21 changed=12 page_sha256=9b11ca47a5df44594efeeec5efbf4583f9724fb9e0eb1a65ca3a45fd8a77919f answers_sha256=c347b559558eeadbd4315f9632d838cc1d99b0b4f9901fa81c2f033b91c7d05d unknown_commands=0
2026-12-02 12:08:24 UTC  DONE  all conditions hold
2026-12-02 12:09:11 UTC  DONE  all conditions hold
```
