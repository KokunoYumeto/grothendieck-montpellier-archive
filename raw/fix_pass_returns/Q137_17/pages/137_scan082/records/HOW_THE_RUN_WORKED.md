# How the run worked: Q137_17_137_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_17_137_082

Page: cote 137, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 12:17:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 9 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:11:54 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=24
2026-12-03 12:12:59 UTC  CROP  P01 P01_c01.jpg scan_box=798,47,867,117 size=690x700
2026-12-03 12:12:59 UTC  CROP  P02 P02_c01.jpg scan_box=873,26,978,96 size=700x467
2026-12-03 12:12:59 UTC  CROP  P03 P03_c01.jpg scan_box=1249,15,1409,136 size=700x529
2026-12-03 12:13:00 UTC  CROP  P04 P04_c01.jpg scan_box=655,100,1071,190 size=700x151
2026-12-03 12:13:00 UTC  CROP  P05 P05_c01.jpg scan_box=1048,111,1235,180 size=700x258
2026-12-03 12:13:00 UTC  CROP  P06 P06_c01.jpg scan_box=495,181,751,261 size=700x219
2026-12-03 12:13:00 UTC  CROP  P07 P07_c01.jpg scan_box=791,187,1100,264 size=700x174
2026-12-03 12:13:00 UTC  CROP  P08 P08_c01.jpg scan_box=990,249,1199,341 size=700x308
2026-12-03 12:13:00 UTC  CROP  P09 P09_c01.jpg scan_box=258,362,376,410 size=700x285 on=G01
2026-12-03 12:13:01 UTC  CROP  P10 P10_c01.jpg scan_box=538,386,766,470 size=700x258
2026-12-03 12:13:01 UTC  CROP  P10 P10_c02.jpg scan_box=974,364,1377,468 size=700x181
2026-12-03 12:13:01 UTC  CROP  P11 P11_c01.jpg scan_box=915,453,1224,519 size=700x150
2026-12-03 12:13:01 UTC  CROP  P13 P13_c01.jpg scan_box=418,605,672,669 size=700x176
2026-12-03 12:13:01 UTC  CROP  P14 P14_c01.jpg scan_box=703,586,1059,673 size=700x171
2026-12-03 12:13:01 UTC  CROP  P15 P15_c01.jpg scan_box=251,693,419,760 size=700x279
2026-12-03 12:13:01 UTC  CROP  P19 P19_c01.jpg scan_box=461,1357,664,1425 size=700x234
2026-12-03 12:13:02 UTC  CROP  P20 P20_c01.jpg scan_box=796,1439,916,1509 size=700x408
2026-12-03 12:13:02 UTC  CROP  P21 P21_c01.jpg scan_box=734,1523,851,1600 size=700x461
2026-12-03 12:13:02 UTC  CROP  P22 P22_c01.jpg scan_box=1132,1507,1267,1575 size=700x353
2026-12-03 12:13:02 UTC  CROP  P23 P23_c01.jpg scan_box=566,1655,709,1726 size=700x348
2026-12-03 12:13:02 UTC  CROP  P23 P23_c02.jpg scan_box=554,1750,715,1818 size=700x296
2026-12-03 12:13:02 UTC  CROP  P24 P24_c01.jpg scan_box=558,1850,725,1916 size=700x277
2026-12-03 12:13:02 UTC  CROP  P24 P24_c02.jpg scan_box=547,1951,751,2022 size=700x244
2026-12-03 12:13:03 UTC  CROP  P24 P24_c03.jpg scan_box=439,1891,528,1959 size=700x535
2026-12-03 12:13:03 UTC  CROP  P17 P17_c01.jpg scan_box=460,1060,1013,1200 size=700x177 on=page.jpg
2026-12-03 12:13:03 UTC  CROP  P12 P12_c01.jpg scan_box=860,505,1205,575 size=700x142
2026-12-03 12:13:03 UTC  CROP  P16 P16_c01.jpg scan_box=562,782,1024,916 size=700x203
2026-12-03 12:14:52 UTC  READINGS  places=20 letters=36 seen_sha256=8f6af4ca07041f7d0a43bb9b730fda4fb1a7d966360365a95935237c22aa67e5
2026-12-03 12:17:25 UTC  APPLY  places=20 changed=18 page_sha256=e610f44e46a7863138d56c006c3d4db01914e4d1478350288eaf0da81c2a58b7 answers_sha256=567ca07c89c1c2f1fa49a65a7f43f86e8b4c1ad13170f0f38995be93e6bd3fbb unknown_commands=0
2026-12-03 12:17:25 UTC  DONE  all conditions hold
```
