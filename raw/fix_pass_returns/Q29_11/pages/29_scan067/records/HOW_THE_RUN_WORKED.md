# How the run worked: Q29_11_29_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_11_29_067

Page: cote 29, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 15:22:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:08:27 UTC  PLACES  places=21 pictures=5 his=2 placed_by_map=26
2026-12-03 15:10:32 UTC  CROP  P02 P02_c01.jpg scan_box=856,233,1182,291 size=700x125
2026-12-03 15:10:33 UTC  CROP  P03 P03_c01.jpg scan_box=767,276,1039,350 size=700x190
2026-12-03 15:10:33 UTC  CROP  P03 P03_c02.jpg scan_box=1023,276,1311,343 size=700x163
2026-12-03 15:10:33 UTC  CROP  P04 P04_c01.jpg scan_box=489,642,626,729 size=700x445
2026-12-03 15:10:33 UTC  CROP  P05 P05_c01.jpg scan_box=1323,639,1527,735 size=700x329
2026-12-03 15:10:34 UTC  CROP  P06 P06_c01.jpg scan_box=383,725,572,830 size=700x389
2026-12-03 15:10:34 UTC  CROP  P07 P07_c01.jpg scan_box=739,750,1052,828 size=700x174
2026-12-03 15:10:34 UTC  CROP  P09 P09_c01.jpg scan_box=524,843,710,918 size=700x282
2026-12-03 15:10:34 UTC  CROP  P10 P10_c01.jpg scan_box=1207,929,1429,1061 size=700x416
2026-12-03 15:10:34 UTC  CROP  P12 P12_c01.jpg scan_box=1031,1148,1168,1243 size=700x485
2026-12-03 15:10:35 UTC  CROP  P13 P13_c01.jpg scan_box=1221,1135,1333,1254 size=659x700
2026-12-03 15:10:35 UTC  CROP  P14 P14_c01.jpg scan_box=1373,1148,1585,1241 size=700x307
2026-12-03 15:10:35 UTC  CROP  P15 P15_c01.jpg scan_box=821,1266,1145,1403 size=700x296
2026-12-03 15:10:35 UTC  CROP  P15 P15_c02.jpg scan_box=1135,1268,1581,1389 size=700x190
2026-12-03 15:10:35 UTC  CROP  P17 P17_c01.jpg scan_box=851,1489,1014,1580 size=700x391
2026-12-03 15:10:36 UTC  CROP  P21 P21_c01.jpg scan_box=805,1714,882,1791 size=700x700
2026-12-03 15:10:36 UTC  CROP  P22 P22_c01.jpg scan_box=875,1710,963,1790 size=700x636
2026-12-03 15:10:36 UTC  CROP  P23 P23_c01.jpg scan_box=1448,1709,1622,1782 size=700x294
2026-12-03 15:10:36 UTC  CROP  P27 P27_c01.jpg scan_box=7,1534,442,2106 size=532x700
2026-12-03 15:10:37 UTC  CROP  P28 P28_c01.jpg scan_box=3,715,316,1078 size=604x700 on=page.jpg
2026-12-03 15:10:37 UTC  CROP  P29 P29_c01.jpg scan_box=31,1312,359,1589 size=700x591 on=G03
2026-12-03 15:10:37 UTC  CROP  P30 P30_c01.jpg scan_box=26,1636,433,2085 size=635x700 on=G04
2026-12-03 15:10:37 UTC  CROP  X01 X01_c01.jpg scan_box=1293,243,1367,289 size=700x435 on=G01
2026-12-03 15:10:37 UTC  CROP  X02 X02_c01.jpg scan_box=1419,753,1619,854 size=700x354 on=G02
2026-12-03 15:11:58 UTC  CROP  P28 P28_c02.jpg scan_box=61,1015,147,1078 size=700x513
2026-12-03 15:11:58 UTC  CROP  P30 P30_c02.jpg scan_box=208,1610,534,1838 size=700x490 on=G03
2026-12-03 15:12:48 UTC  READINGS  places=21 letters=37 seen_sha256=799bf973aae8d0b201ef35df6a94ade7b3b99d73c9874afc8ea310a7a61aa870
2026-12-03 15:21:12 UTC  APPLY  places=21 changed=12 page_sha256=0cbcdc0801a029a6880e8a01fd206ecb2609651c2797197bd035a43d80d3caa2 answers_sha256=6c8b54985a0b82c9733da3a97dbbc5a41fa5502eed6e1d2e5a42a4289e8058e6 unknown_commands=0
2026-12-03 15:21:12 UTC  DONE-NOT-YET  1 missing
2026-12-03 15:21:22 UTC  CROP  X03 X03_c01.jpg scan_box=400,1879,753,1963 size=700x167 on=G04
2026-12-03 15:21:59 UTC  APPLY  places=21 changed=12 page_sha256=0cbcdc0801a029a6880e8a01fd206ecb2609651c2797197bd035a43d80d3caa2 answers_sha256=6c8b54985a0b82c9733da3a97dbbc5a41fa5502eed6e1d2e5a42a4289e8058e6 unknown_commands=0
2026-12-03 15:21:59 UTC  DONE  all conditions hold
2026-12-03 15:22:41 UTC  DONE  all conditions hold
```
