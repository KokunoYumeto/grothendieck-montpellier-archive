# How the run worked: Q156x7_19_156-7_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_19_156-7_103

Page: cote 156-7, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 19:49:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 8 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |

Changed without a close-up: P33 (none (G06 x0.91)).

## The log

```
2026-12-03 19:36:44 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=36
2026-12-03 19:37:35 UTC  CROP  P01 P01_c01.jpg scan_box=443,225,538,298 size=700x538
2026-12-03 19:37:35 UTC  CROP  P02 P02_c01.jpg scan_box=1129,367,1205,433 size=700x608
2026-12-03 19:37:35 UTC  CROP  P03 P03_c01.jpg scan_box=512,474,758,555 size=700x230
2026-12-03 19:37:35 UTC  CROP  P04 P04_c01.jpg scan_box=1051,450,1323,515 size=700x167
2026-12-03 19:37:35 UTC  CROP  P07 P07_c01.jpg scan_box=809,722,1094,812 size=700x221
2026-12-03 19:37:35 UTC  CROP  P07 P07_c02.jpg scan_box=1115,721,1348,801 size=700x240
2026-12-03 19:37:35 UTC  CROP  P08 P08_c01.jpg scan_box=557,874,660,955 size=700x550
2026-12-03 19:37:36 UTC  CROP  P09 P09_c01.jpg scan_box=1172,884,1329,962 size=700x348
2026-12-03 19:37:36 UTC  CROP  P10 P10_c01.jpg scan_box=1344,973,1662,1078 size=700x231
2026-12-03 19:37:36 UTC  CROP  P11 P11_c01.jpg scan_box=865,1123,1046,1213 size=700x348
2026-12-03 19:37:36 UTC  CROP  P13 P13_c01.jpg scan_box=1045,1348,1224,1435 size=700x340
2026-12-03 19:37:36 UTC  CROP  P13 P13_c02.jpg scan_box=1295,1366,1525,1452 size=700x262
2026-12-03 19:37:36 UTC  CROP  P14 P14_c01.jpg scan_box=190,1522,440,1791 size=651x700 on=G05
2026-12-03 19:37:36 UTC  CROP  P14 P14_c02.jpg scan_box=470,1522,695,1778 size=615x700 on=G05
2026-12-03 19:37:37 UTC  CROP  P15 P15_c01.jpg scan_box=1020,1496,1170,1564 size=700x317
2026-12-03 19:37:37 UTC  CROP  P16 P16_c01.jpg scan_box=1327,1484,1498,1563 size=700x323
2026-12-03 19:37:37 UTC  CROP  P18 P18_c01.jpg scan_box=1047,1563,1244,1625 size=700x220
2026-12-03 19:37:37 UTC  CROP  P19 P19_c01.jpg scan_box=734,1611,1044,1724 size=700x255
2026-12-03 19:37:37 UTC  CROP  P19 P19_c02.jpg scan_box=1311,1603,1660,1693 size=700x181
2026-12-03 19:37:37 UTC  CROP  P21 P21_c01.jpg scan_box=1172,1770,1425,1849 size=700x219 on=G06
2026-12-03 19:37:37 UTC  CROP  P24 P24_c01.jpg scan_box=1416,1826,1615,1901 size=700x264
2026-12-03 19:37:38 UTC  CROP  P25 P25_c01.jpg scan_box=846,1890,1013,1969 size=700x331
2026-12-03 19:37:38 UTC  CROP  P27 P27_c01.jpg scan_box=1416,1898,1597,1983 size=700x329
2026-12-03 19:37:38 UTC  CROP  P29 P29_c01.jpg scan_box=279,1967,658,2041 size=700x137
2026-12-03 19:37:38 UTC  CROP  P34 P34_c01.jpg scan_box=1418,2094,1644,2180 size=700x266
2026-12-03 19:37:38 UTC  CROP  P36 P36_c01.jpg scan_box=1402,2194,1506,2257 size=700x424
2026-12-03 19:39:16 UTC  READINGS  places=22 letters=43 seen_sha256=5b149989623b3cf368ce27f8fc0651aab21cd535032bb423ae455b9870416463
2026-12-03 19:41:23 UTC  APPLY  places=22 changed=16 page_sha256=0ca9f2bdd3c7ecc3fb73d89f854b64b5cc26e88d9858d684c8c43213dfded758 answers_sha256=a48b4b36a0695badbcfda6d10052499c344a5161a6cb906fde653dc32e374308 unknown_commands=0
2026-12-03 19:41:23 UTC  DONE  all conditions hold
2026-12-03 19:49:24 UTC  DONE  all conditions hold
```
