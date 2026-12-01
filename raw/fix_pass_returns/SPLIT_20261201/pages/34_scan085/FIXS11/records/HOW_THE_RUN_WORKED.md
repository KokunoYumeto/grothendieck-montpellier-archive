# How the run worked: FIXS11_34_085

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_085

Page: cote 34, scan 85. Written by tools/done.py from out/progress.log, 2026-12-01 10:46:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 40 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 10:42:47 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=0
2026-12-01 10:43:34 UTC  CROP  P01 P01_c01.jpg scan_box=262,49,850,160 size=700x132 on=page.jpg
2026-12-01 10:43:35 UTC  CROP  P01 P01_c02.jpg scan_box=758,45,1040,141 size=700x238 on=page.jpg
2026-12-01 10:43:35 UTC  CROP  P02 P02_c01.jpg scan_box=572,135,759,215 size=700x299 on=G01
2026-12-01 10:43:35 UTC  CROP  P02 P02_c02.jpg scan_box=766,136,1000,211 size=700x224 on=G01
2026-12-01 10:43:35 UTC  CROP  P03 P03_c01.jpg scan_box=412,236,606,302 size=700x238
2026-12-01 10:43:37 UTC  CROP  P04 P04_c01.jpg scan_box=589,196,681,281 size=700x647
2026-12-01 10:43:37 UTC  CROP  P05 P05_c01.jpg scan_box=649,234,820,302 size=700x278
2026-12-01 10:43:38 UTC  CROP  P06 P06_c01.jpg scan_box=1178,181,1409,252 size=700x215
2026-12-01 10:43:38 UTC  CROP  P07 P07_c01.jpg scan_box=682,311,930,396 size=700x240
2026-12-01 10:43:38 UTC  CROP  P08 P08_c01.jpg scan_box=614,421,885,495 size=700x191
2026-12-01 10:43:38 UTC  CROP  P08 P08_c02.jpg scan_box=979,423,1356,510 size=700x162
2026-12-01 10:43:39 UTC  CROP  P09 P09_c01.jpg scan_box=17,315,277,521 size=700x555
2026-12-01 10:43:39 UTC  CROP  P10 P10_c01.jpg scan_box=712,532,892,587 size=700x214 on=G02
2026-12-01 10:43:39 UTC  CROP  P11 P11_c01.jpg scan_box=476,605,850,879 size=700x513 on=page.jpg
2026-12-01 10:43:39 UTC  CROP  P11 P11_c02.jpg scan_box=815,605,1204,875 size=700x486 on=page.jpg
2026-12-01 10:43:40 UTC  CROP  P11 P11_c03.jpg scan_box=561,709,747,864 size=700x583
2026-12-01 10:43:40 UTC  CROP  P11 P11_c04.jpg scan_box=938,709,1182,864 size=700x445
2026-12-01 10:43:40 UTC  CROP  P12 P12_c01.jpg scan_box=922,904,1107,992 size=700x333
2026-12-01 10:43:44 UTC  CROP  P13 P13_c01.jpg scan_box=628,994,743,1045 size=700x310
2026-12-01 10:43:44 UTC  CROP  P14 P14_c01.jpg scan_box=806,967,962,1044 size=700x346
2026-12-01 10:43:45 UTC  CROP  P15 P15_c01.jpg scan_box=1017,992,1196,1055 size=700x246
2026-12-01 10:43:45 UTC  CROP  P16 P16_c01.jpg scan_box=585,1082,1069,1165 size=700x120
2026-12-01 10:43:45 UTC  CROP  P17 P17_c01.jpg scan_box=946,1041,1063,1113 size=700x431
2026-12-01 10:43:45 UTC  CROP  P19 P19_c01.jpg scan_box=1330,1149,1662,1302 size=700x323 on=page.jpg
2026-12-01 10:43:46 UTC  CROP  P20 P20_c01.jpg scan_box=325,1418,499,1515 size=700x390
2026-12-01 10:43:46 UTC  CROP  P20 P20_c02.jpg scan_box=527,1409,745,1480 size=700x228
2026-12-01 10:43:46 UTC  CROP  P20 P20_c03.jpg scan_box=799,1395,1047,1469 size=700x209
2026-12-01 10:43:47 UTC  CROP  P20 P20_c04.jpg scan_box=1105,1395,1392,1506 size=700x271
2026-12-01 10:43:47 UTC  CROP  P21 P21_c01.jpg scan_box=532,1683,685,1767 size=700x384
2026-12-01 10:43:47 UTC  CROP  P21 P21_c02.jpg scan_box=690,1673,905,1748 size=700x244
2026-12-01 10:43:48 UTC  CROP  P21 P21_c03.jpg scan_box=962,1658,1277,1735 size=700x171
2026-12-01 10:43:48 UTC  CROP  P21 P21_c04.jpg scan_box=1082,1648,1437,1778 size=700x256 on=page.jpg
2026-12-01 10:43:48 UTC  CROP  P22 P22_c01.jpg scan_box=524,1885,801,2019 size=700x339
2026-12-01 10:43:49 UTC  CROP  P22 P22_c02.jpg scan_box=840,1876,1180,1998 size=700x251
2026-12-01 10:44:33 UTC  CROP  P17 P17_c02.jpg scan_box=946,1284,1064,1373 size=700x528
2026-12-01 10:44:33 UTC  CROP  P19 P19_c02.jpg scan_box=1486,1297,1662,1388 size=700x362 on=G03
2026-12-01 10:44:36 UTC  CROP  P08 P08_c03.jpg scan_box=871,417,982,485 size=700x429
2026-12-01 10:44:36 UTC  CROP  P20 P20_c05.jpg scan_box=202,1427,324,1490 size=700x361
2026-12-01 10:44:36 UTC  CROP  P21 P21_c05.jpg scan_box=380,1700,530,1776 size=700x355
2026-12-01 10:44:37 UTC  CROP  P11 P11_c05.jpg scan_box=752,798,923,846 size=700x196
2026-12-01 10:45:16 UTC  READINGS  places=22 letters=38 seen_sha256=623879aab26d9532e90a2654ac0b68abe1ba223d8fd8dc022e559667ad9b7aae
2026-12-01 10:46:39 UTC  APPLY  places=22 changed=10 page_sha256=792c18aedcef456c84f085441e3b4a46f244cb08441395e755bc662a5793ee19 answers_sha256=709a17f6b88acc8db9495150ba36bfe6d588b41eb47c0b4108b7c7181e45fb61 unknown_commands=0
2026-12-01 10:46:40 UTC  DONE  all conditions hold
```
