# How the run worked: Q29_09_29_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_09_29_050

Page: cote 29, scan 50. Written by tools/done.py from out/progress.log, 2026-12-03 14:29:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 30 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

30 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 11 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 10 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 21 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: P14 (none (G03 x0.80)).

## The log

```
2026-12-03 14:17:49 UTC  PLACES  places=30 pictures=6 his=0 placed_by_map=30
2026-12-03 14:20:16 UTC  CROP  P02 P02_c01.jpg scan_box=569,36,870,106 size=700x163
2026-12-03 14:20:17 UTC  CROP  P03 P03_c01.jpg scan_box=1237,20,1664,137 size=700x192
2026-12-03 14:20:17 UTC  CROP  P03 P03_c02.jpg scan_box=163,82,485,164 size=700x178
2026-12-03 14:20:17 UTC  CROP  P04 P04_c01.jpg scan_box=630,157,988,218 size=700x119
2026-12-03 14:20:17 UTC  CROP  P05 P05_c01.jpg scan_box=625,199,1075,326 size=700x198
2026-12-03 14:20:17 UTC  CROP  P06 P06_c01.jpg scan_box=935,328,1042,394 size=700x432
2026-12-03 14:20:18 UTC  CROP  P07 P07_c01.jpg scan_box=1147,327,1275,422 size=700x520
2026-12-03 14:20:18 UTC  CROP  P08 P08_c01.jpg scan_box=1343,418,1571,482 size=700x196
2026-12-03 14:20:18 UTC  CROP  P09 P09_c01.jpg scan_box=1259,451,1350,509 size=700x446
2026-12-03 14:20:18 UTC  CROP  P10 P10_c01.jpg scan_box=188,306,348,604 size=376x700 on=G01
2026-12-03 14:20:18 UTC  CROP  P11 P11_c01.jpg scan_box=1020,478,1596,604 size=700x153
2026-12-03 14:20:19 UTC  CROP  P12 P12_c01.jpg scan_box=1021,592,1387,657 size=700x124
2026-12-03 14:20:19 UTC  CROP  P13 P13_c01.jpg scan_box=249,697,614,792 size=700x182
2026-12-03 14:20:19 UTC  CROP  P15 P15_c01.jpg scan_box=604,724,1350,845 size=700x114
2026-12-03 14:20:19 UTC  CROP  P16 P16_c01.jpg scan_box=1377,714,1569,808 size=700x343
2026-12-03 14:20:19 UTC  CROP  P18 P18_c01.jpg scan_box=733,848,881,941 size=700x440
2026-12-03 14:20:19 UTC  CROP  P19 P19_c01.jpg scan_box=1019,788,1587,909 size=700x149
2026-12-03 14:20:20 UTC  CROP  P20 P20_c01.jpg scan_box=381,951,736,1061 size=700x217
2026-12-03 14:20:20 UTC  CROP  P21 P21_c01.jpg scan_box=519,1030,761,1126 size=700x278
2026-12-03 14:20:20 UTC  CROP  P22 P22_c01.jpg scan_box=393,1171,1023,1264 size=700x103
2026-12-03 14:20:20 UTC  CROP  P23 P23_c01.jpg scan_box=355,1442,612,1540 size=700x267
2026-12-03 14:20:20 UTC  CROP  P23 P23_c02.jpg scan_box=609,1418,1016,1528 size=700x189
2026-12-03 14:20:20 UTC  CROP  P23 P23_c03.jpg scan_box=1013,1414,1340,1506 size=700x197
2026-12-03 14:20:20 UTC  CROP  P24 P24_c01.jpg scan_box=312,1581,425,1665 size=700x520
2026-12-03 14:20:21 UTC  CROP  P25 P25_c01.jpg scan_box=741,1570,1036,1644 size=700x176
2026-12-03 14:20:21 UTC  CROP  P26 P26_c01.jpg scan_box=799,1791,984,1932 size=700x534
2026-12-03 14:20:21 UTC  CROP  P27 P27_c01.jpg scan_box=918,1833,1169,1915 size=700x229
2026-12-03 14:20:21 UTC  CROP  P29 P29_c01.jpg scan_box=546,1931,750,2031 size=700x343
2026-12-03 14:20:21 UTC  CROP  P30 P30_c01.jpg scan_box=923,1905,1103,1995 size=700x350
2026-12-03 14:20:21 UTC  CROP  P31 P31_c01.jpg scan_box=38,38,145,145 size=700x700
2026-12-03 14:20:21 UTC  CROP  P33 P33_c01.jpg scan_box=131,1233,226,1320 size=700x641 on=G04
2026-12-03 14:22:25 UTC  CROP  X01 X01_c01.jpg scan_box=1174,43,1293,110 size=700x394 on=G01
2026-12-03 14:22:25 UTC  CROP  P03 P03_c03.jpg scan_box=463,85,1131,167 size=700x86
2026-12-03 14:23:07 UTC  CROP  P11 P11_c02.jpg scan_box=401,652,535,722 size=700x366
2026-12-03 14:24:11 UTC  READINGS  places=30 letters=58 seen_sha256=b3108a4eaa793eb018f2ccc33250f48be57b3b35183dd47adf2894c823eeeab0
2026-12-03 14:27:01 UTC  CROP  X02 X02_c01.jpg scan_box=518,1362,607,1403 size=700x322 on=G05
2026-12-03 14:29:16 UTC  APPLY  places=30 changed=22 page_sha256=3666c5b23c2acd428e6c3746eb77702f6ac9201b1e99f6b2d8fd73ccd8047422 answers_sha256=f8785e51ee0d2b87a952f9e966b1d946edf1417f1d7147ea2e702f3d032ab8bb unknown_commands=0
2026-12-03 14:29:16 UTC  DONE  all conditions hold
```
