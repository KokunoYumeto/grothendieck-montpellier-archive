# How the run worked: Q156x9_21_156-9_103

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_21_156-9_103

Page: cote 156-9, scan 103. Written by tools/done.py from out/progress.log, 2026-12-03 11:55:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:51:22 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=19
2026-12-03 11:51:53 UTC  CROP  P01 P01_c01.jpg scan_box=377,155,541,269 size=700x487
2026-12-03 11:51:53 UTC  CROP  P01 P01_c02.jpg scan_box=1076,156,1380,272 size=700x267
2026-12-03 11:51:53 UTC  CROP  P02 P02_c01.jpg scan_box=266,457,441,571 size=700x456
2026-12-03 11:51:53 UTC  CROP  P03 P03_c01.jpg scan_box=273,619,402,704 size=700x461
2026-12-03 11:51:54 UTC  CROP  P04 P04_c01.jpg scan_box=541,570,806,666 size=700x254
2026-12-03 11:51:54 UTC  CROP  P05 P05_c01.jpg scan_box=444,637,981,769 size=700x172
2026-12-03 11:51:54 UTC  CROP  P05 P05_c02.jpg scan_box=491,770,1248,919 size=700x138
2026-12-03 11:51:54 UTC  CROP  P06 P06_c01.jpg scan_box=617,1094,709,1177 size=700x632
2026-12-03 11:51:54 UTC  CROP  P08 P08_c01.jpg scan_box=1050,1173,1167,1245 size=700x431
2026-12-03 11:51:54 UTC  CROP  P09 P09_c01.jpg scan_box=273,1354,627,1438 size=700x166
2026-12-03 11:51:55 UTC  CROP  P10 P10_c01.jpg scan_box=1332,1266,1466,1339 size=700x381
2026-12-03 11:51:55 UTC  CROP  P13 P13_c01.jpg scan_box=1404,1606,1638,1688 size=700x245
2026-12-03 11:51:55 UTC  CROP  P14 P14_c01.jpg scan_box=303,2028,672,2139 size=700x211
2026-12-03 11:51:55 UTC  CROP  P15 P15_c01.jpg scan_box=971,2074,1105,2157 size=700x434
2026-12-03 11:51:55 UTC  CROP  P16 P16_c01.jpg scan_box=1139,2052,1355,2126 size=700x240
2026-12-03 11:51:55 UTC  CROP  P17 P17_c01.jpg scan_box=1454,2039,1668,2128 size=700x291
2026-12-03 11:51:56 UTC  CROP  P18 P18_c01.jpg scan_box=739,2116,1012,2246 size=700x333
2026-12-03 11:52:20 UTC  CROP  P05 P05_c03.jpg scan_box=1323,637,1670,809 size=700x347 on=page.jpg
2026-12-03 11:52:57 UTC  READINGS  places=15 letters=26 seen_sha256=91308ab1b7600f6705e11a86838978a9568edcbdc2b55e7755042e882b97577f
2026-12-03 11:55:00 UTC  APPLY  places=15 changed=9 page_sha256=88bc5c0446b8b4df346b888e09019c8872df3af89e8c19c96e152244c6fd8334 answers_sha256=13dc8c264251e57c94070661c8a10bc97b629132ca06eb59ad434da1912b1540 unknown_commands=0
2026-12-03 11:55:00 UTC  DONE  all conditions hold
```
