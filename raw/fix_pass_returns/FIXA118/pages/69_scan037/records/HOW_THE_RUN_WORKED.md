# How the run worked: FIXA118_69_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA118_69_037

Page: cote 69, scan 37. Written by tools/done.py from out/progress.log, 2026-12-01 11:50:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 23 |
| mine | 6 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 16 |

| confidence | places |
|---|---|
| high | 21 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 11:12:28 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=0
2026-12-01 11:13:01 UTC  CROP  P02 P02_c01.jpg scan_box=1199,49,1298,121 size=700x509
2026-12-01 11:13:01 UTC  CROP  P04 P04_c01.jpg scan_box=1050,200,1440,296 size=700x172
2026-12-01 11:13:02 UTC  CROP  P05 P05_c01.jpg scan_box=92,396,538,517 size=700x190
2026-12-01 11:13:02 UTC  CROP  P06 P06_c01.jpg scan_box=236,487,477,573 size=700x250
2026-12-01 11:13:02 UTC  CROP  P07 P07_c01.jpg scan_box=704,490,779,561 size=700x663
2026-12-01 11:13:02 UTC  CROP  P08 P08_c01.jpg scan_box=527,574,755,661 size=700x267
2026-12-01 11:13:02 UTC  CROP  P09 P09_c01.jpg scan_box=893,569,1001,638 size=700x447
2026-12-01 11:13:17 UTC  CROP  P10 P10_c01.jpg scan_box=995,560,1181,644 size=700x316
2026-12-01 11:13:17 UTC  CROP  P11 P11_c01.jpg scan_box=248,658,387,748 size=700x453
2026-12-01 11:13:18 UTC  CROP  P12 P12_c01.jpg scan_box=357,634,553,743 size=700x389
2026-12-01 11:13:18 UTC  CROP  P13 P13_c01.jpg scan_box=933,618,1012,689 size=700x629
2026-12-01 11:13:18 UTC  CROP  P14 P14_c01.jpg scan_box=1183,669,1285,729 size=700x412
2026-12-01 11:13:18 UTC  CROP  P15 P15_c01.jpg scan_box=986,820,1084,895 size=700x536
2026-12-01 11:13:18 UTC  CROP  P20 P20_c01.jpg scan_box=1359,972,1485,1041 size=700x383
2026-12-01 11:14:47 UTC  CROP  P21 P21_c01.jpg scan_box=722,1099,932,1190 size=700x303
2026-12-01 11:14:47 UTC  CROP  P23 P23_c01.jpg scan_box=1158,1362,1372,1457 size=700x311
2026-12-01 11:14:47 UTC  CROP  P25 P25_c01.jpg scan_box=463,1570,814,1700 size=700x259
2026-12-01 11:14:47 UTC  CROP  P26 P26_c01.jpg scan_box=854,1674,1044,1748 size=700x273 on=G04
2026-12-01 11:14:47 UTC  CROP  P27 P27_c01.jpg scan_box=579,1919,773,2004 size=700x307 on=G06
2026-12-01 11:14:47 UTC  CROP  P28 P28_c01.jpg scan_box=998,1915,1139,1995 size=700x397 on=G06
2026-12-01 11:14:47 UTC  CROP  P29 P29_c01.jpg scan_box=785,1973,988,2038 size=700x224 on=G06
2026-12-01 11:15:01 UTC  CROP  P26 P26_c02.jpg scan_box=482,1706,600,1784 size=700x463 on=G05
2026-12-01 11:15:01 UTC  CROP  P26 P26_c03.jpg scan_box=768,1682,1007,1768 size=700x252 on=G05
2026-12-01 11:15:01 UTC  CROP  P16 P16_c01.jpg scan_box=270,946,499,1010 size=700x196 on=G03
2026-12-01 11:15:01 UTC  CROP  P22 P22_c01.jpg scan_box=277,1415,576,1507 size=700x215 on=G04
2026-12-01 11:15:02 UTC  CROP  P18 P18_c01.jpg scan_box=733,907,1004,978 size=700x183 on=G03
2026-12-01 11:15:32 UTC  READINGS  places=29 letters=48 seen_sha256=7308f5b9964b65cfd962c1fe862cec36aed1c3d1d1ff7af5ff2a9aba70ec0044
2026-12-01 11:15:48 UTC  CROP  P04 P04_c02.jpg scan_box=1341,220,1454,291 size=700x440
2026-12-01 11:15:48 UTC  CROP  P05 P05_c02.jpg scan_box=325,393,445,476 size=700x484
2026-12-01 11:15:48 UTC  CROP  P19 P19_c01.jpg scan_box=964,990,1026,1064 size=586x700
2026-12-01 11:15:48 UTC  CROP  P25 P25_c02.jpg scan_box=562,1634,665,1694 size=700x408
2026-12-01 11:16:45 UTC  APPLY  places=29 changed=11 page_sha256=942712a7efde120f855cbc789d25e4578ec8bea4b75cab6bb6a09feecd8717f8 answers_sha256=a801c092daf268ead808bd768b115221c68840b5ad05b42e9725c9333bf5d2c9 unknown_commands=0
2026-12-01 11:17:17 UTC  APPLY  places=29 changed=10 page_sha256=18406df478f1bdf4a47066275788d0eb36e1835a52c1dd1368c48bad4bb72c54 answers_sha256=b8ad6404b47a6a16f70583941fefd82b233fd02d0d88591e6b24a1b734ba4d9f unknown_commands=0
2026-12-01 11:17:18 UTC  DONE  all conditions hold
2026-12-01 11:50:18 UTC  APPLY  places=29 changed=10 page_sha256=18406df478f1bdf4a47066275788d0eb36e1835a52c1dd1368c48bad4bb72c54 answers_sha256=ff6aeb36f88c96eb2cbc7c3bea1da9645573c05f1d95f975cfa5ec96a893a85e unknown_commands=0
2026-12-01 11:50:18 UTC  DONE  all conditions hold
2026-12-01 11:50:22 UTC  DONE  all conditions hold
```
