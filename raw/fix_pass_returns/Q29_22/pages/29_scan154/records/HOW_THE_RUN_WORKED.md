# How the run worked: Q29_22_29_154

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_22_29_154

Page: cote 29, scan 154. Written by tools/done.py from out/progress.log, 2026-12-03 20:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 33 place pictures, 8 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

33 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 12 |
| PAGE | 8 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 21 |
| low | 5 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 23 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:45:28 UTC  PLACES  places=33 pictures=5 his=8 placed_by_map=33
2026-12-03 20:45:49 UTC  CROP  P01 P01_c01.jpg scan_box=241,33,448,127 size=700x318
2026-12-03 20:45:49 UTC  CROP  P02 P02_c01.jpg scan_box=1292,65,1475,153 size=700x337
2026-12-03 20:45:49 UTC  CROP  P03 P03_c01.jpg scan_box=1152,108,1576,235 size=700x210
2026-12-03 20:45:49 UTC  CROP  P04 P04_c01.jpg scan_box=1411,185,1551,248 size=700x315
2026-12-03 20:45:49 UTC  CROP  P06 P06_c01.jpg scan_box=691,238,1048,333 size=700x186
2026-12-03 20:45:49 UTC  CROP  P07 P07_c01.jpg scan_box=290,334,553,443 size=700x290
2026-12-03 20:45:49 UTC  CROP  P08 P08_c01.jpg scan_box=586,297,984,422 size=700x220
2026-12-03 20:45:49 UTC  CROP  P08 P08_c02.jpg scan_box=1000,355,1216,436 size=700x262
2026-12-03 20:45:49 UTC  CROP  P09 P09_c01.jpg scan_box=1271,443,1736,550 size=700x161
2026-12-03 20:45:50 UTC  CROP  P10 P10_c01.jpg scan_box=451,519,614,638 size=700x511
2026-12-03 20:45:50 UTC  CROP  P11 P11_c01.jpg scan_box=1185,560,1364,639 size=700x309
2026-12-03 20:45:50 UTC  CROP  P12 P12_c01.jpg scan_box=1513,565,1669,646 size=700x363
2026-12-03 20:45:50 UTC  CROP  P13 P13_c01.jpg scan_box=457,649,606,736 size=700x409
2026-12-03 20:45:50 UTC  CROP  P14 P14_c01.jpg scan_box=723,619,1031,738 size=700x270
2026-12-03 20:45:50 UTC  CROP  P15 P15_c01.jpg scan_box=794,724,1094,827 size=700x240
2026-12-03 20:45:50 UTC  CROP  P16 P16_c01.jpg scan_box=297,850,511,927 size=700x252
2026-12-03 20:45:50 UTC  CROP  P18 P18_c01.jpg scan_box=1460,943,1630,1032 size=700x366
2026-12-03 20:45:50 UTC  CROP  P19 P19_c01.jpg scan_box=489,1027,651,1112 size=700x367
2026-12-03 20:45:50 UTC  CROP  P20 P20_c01.jpg scan_box=706,1028,1404,1116 size=700x88
2026-12-03 20:45:50 UTC  CROP  P20 P20_c02.jpg scan_box=395,1097,840,1158 size=700x96
2026-12-03 20:45:50 UTC  CROP  P22 P22_c01.jpg scan_box=1185,1122,1507,1227 size=700x228
2026-12-03 20:47:31 UTC  CROP  P24 P24_c01.jpg scan_box=715,1368,986,1456 size=700x227
2026-12-03 20:47:31 UTC  CROP  P25 P25_c01.jpg scan_box=1087,1349,1369,1459 size=700x273
2026-12-03 20:47:31 UTC  CROP  P26 P26_c01.jpg scan_box=353,1477,733,1584 size=700x197
2026-12-03 20:47:31 UTC  CROP  P27 P27_c01.jpg scan_box=759,1489,1008,1571 size=700x231
2026-12-03 20:47:31 UTC  CROP  P29 P29_c01.jpg scan_box=1403,1602,1588,1696 size=700x356
2026-12-03 20:47:31 UTC  CROP  P29 P29_c02.jpg scan_box=352,1707,687,1801 size=700x196
2026-12-03 20:47:32 UTC  CROP  P30 P30_c01.jpg scan_box=532,1877,865,1976 size=700x208
2026-12-03 20:47:32 UTC  CROP  P31 P31_c01.jpg scan_box=847,1865,1059,1974 size=700x360
2026-12-03 20:47:32 UTC  CROP  P32 P32_c01.jpg scan_box=1072,2071,1193,2169 size=700x567
2026-12-03 20:47:32 UTC  CROP  P33 P33_c01.jpg scan_box=1227,2007,1688,2167 size=700x243
2026-12-03 20:47:32 UTC  CROP  P34 P34_c01.jpg scan_box=191,2070,339,2226 size=664x700 on=page.jpg
2026-12-03 20:47:59 UTC  READINGS  places=33 letters=65 seen_sha256=c22fc382d4a1e931a9e7b34f724f4a5bbec40f48d376b3694acacdc61c3fd713
2026-12-03 20:48:03 UTC  CROP  P10 P10_c02.jpg scan_box=523,527,617,581 size=700x402
2026-12-03 20:48:04 UTC  CROP  P33 P33_c02.jpg scan_box=1281,2007,1670,2105 size=700x176
2026-12-03 20:48:04 UTC  CROP  P35 P35_c01.jpg scan_box=1157,119,1572,204 size=700x143 on=G01
2026-12-03 20:48:04 UTC  CROP  P36 P36_c01.jpg scan_box=584,298,970,417 size=700x216 on=G01
2026-12-03 20:48:04 UTC  CROP  P37 P37_c01.jpg scan_box=383,1092,842,1151 size=700x90 on=G03
2026-12-03 20:49:35 UTC  APPLY  places=33 changed=10 page_sha256=b0ad45f952d4eabe6942d6bdf8617399d774afcdaa4711b6311a3f2d1abe4684 answers_sha256=46f39978ffe873eee76773e7b77bdf2e5abaf0a8b046523f524bdb6c954b0ecd unknown_commands=0
2026-12-03 20:49:35 UTC  DONE  all conditions hold
2026-12-03 20:49:43 UTC  DONE  all conditions hold
```
