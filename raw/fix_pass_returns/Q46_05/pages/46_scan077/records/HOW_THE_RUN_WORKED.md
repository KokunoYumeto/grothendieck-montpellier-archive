# How the run worked: Q46_05_46_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_05_46_077

Page: cote 46, scan 77. Written by tools/done.py from out/progress.log, 2026-12-03 14:28:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:21:31 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-03 14:22:34 UTC  CROP  P01 P01_c01.jpg scan_box=945,117,1371,206 size=700x146
2026-12-03 14:22:34 UTC  CROP  P01 P01_c02.jpg scan_box=1347,117,1659,235 size=700x265
2026-12-03 14:22:34 UTC  CROP  P02 P02_c01.jpg scan_box=848,206,1251,289 size=700x144
2026-12-03 14:22:34 UTC  CROP  P03 P03_c01.jpg scan_box=317,275,1212,367 size=700x72
2026-12-03 14:22:34 UTC  CROP  P04 P04_c01.jpg scan_box=616,413,804,507 size=700x350
2026-12-03 14:22:34 UTC  CROP  P04 P04_c02.jpg scan_box=819,442,1097,517 size=700x189
2026-12-03 14:22:35 UTC  CROP  P06 P06_c01.jpg scan_box=744,628,919,688 size=700x240
2026-12-03 14:22:35 UTC  CROP  P08 P08_c01.jpg scan_box=396,774,918,825 size=700x68
2026-12-03 14:22:35 UTC  CROP  P09 P09_c01.jpg scan_box=1189,888,1383,948 size=700x216
2026-12-03 14:22:35 UTC  CROP  P10 P10_c01.jpg scan_box=502,1054,824,1138 size=700x183
2026-12-03 14:22:35 UTC  CROP  P11 P11_c01.jpg scan_box=1032,1034,1346,1114 size=700x178
2026-12-03 14:22:35 UTC  CROP  P13 P13_c01.jpg scan_box=866,1408,1041,1467 size=700x236
2026-12-03 14:22:35 UTC  CROP  P15 P15_c01.jpg scan_box=1010,1482,1313,1551 size=700x159
2026-12-03 14:22:36 UTC  CROP  P15 P15_c02.jpg scan_box=1300,1460,1629,1538 size=700x166
2026-12-03 14:22:36 UTC  CROP  P16 P16_c01.jpg scan_box=960,1568,1128,1629 size=700x254
2026-12-03 14:22:36 UTC  CROP  P17 P17_c01.jpg scan_box=636,1642,937,1725 size=700x193
2026-12-03 14:22:36 UTC  CROP  P18 P18_c01.jpg scan_box=883,1739,1039,1801 size=700x278
2026-12-03 14:23:34 UTC  CROP  P03 P03_c02.jpg scan_box=737,269,912,320 size=700x204
2026-12-03 14:24:18 UTC  READINGS  places=14 letters=28 seen_sha256=1c31ad111ec3decfecbde5f7d59c0999cd396a7479287b8870d215f182b298fa
2026-12-03 14:27:00 UTC  CROP  X01 X01_c01.jpg scan_box=391,38,485,126 size=700x655 on=G01
2026-12-03 14:28:17 UTC  APPLY  places=14 changed=9 page_sha256=963a3309060df53aa4f878bacab13196f17c0b667fc64df492fb46abc59f1427 answers_sha256=95b511fa8149bbb0e9a09ab4fc61fee0c2d265146eb61bb8f96e2fd97ce2c6ca unknown_commands=0
2026-12-03 14:28:17 UTC  DONE  all conditions hold
```
