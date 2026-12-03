# How the run worked: Q156x7_10_156-7_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_10_156-7_058

Page: cote 156-7, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 09:32:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 13 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 22 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 10 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:10:10 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=28
2026-12-03 09:11:48 UTC  CROP  P01 P01_c01.jpg scan_box=691,119,950,188 size=700x186
2026-12-03 09:11:48 UTC  CROP  P02 P02_c01.jpg scan_box=576,187,1069,269 size=700x116
2026-12-03 09:11:48 UTC  CROP  P03 P03_c01.jpg scan_box=722,336,915,412 size=700x276
2026-12-03 09:11:48 UTC  CROP  P05 P05_c01.jpg scan_box=1398,417,1492,505 size=700x655
2026-12-03 09:11:48 UTC  CROP  P06 P06_c01.jpg scan_box=1088,562,1422,648 size=700x180
2026-12-03 09:11:48 UTC  CROP  P07 P07_c01.jpg scan_box=395,707,689,806 size=700x236
2026-12-03 09:11:48 UTC  CROP  P08 P08_c01.jpg scan_box=1374,646,1659,730 size=700x206
2026-12-03 09:11:49 UTC  CROP  P11 P11_c01.jpg scan_box=1160,819,1293,913 size=700x495
2026-12-03 09:11:49 UTC  CROP  P12 P12_c01.jpg scan_box=1383,810,1498,893 size=700x505
2026-12-03 09:11:49 UTC  CROP  P13 P13_c01.jpg scan_box=824,922,963,1016 size=700x473
2026-12-03 09:11:49 UTC  CROP  P14 P14_c01.jpg scan_box=494,1019,710,1137 size=700x382
2026-12-03 09:11:49 UTC  CROP  P15 P15_c01.jpg scan_box=605,1193,934,1323 size=700x277
2026-12-03 09:11:49 UTC  CROP  P17 P17_c01.jpg scan_box=1454,1158,1592,1248 size=700x457
2026-12-03 09:11:49 UTC  CROP  P18 P18_c01.jpg scan_box=450,1313,702,1457 size=700x400
2026-12-03 09:11:50 UTC  CROP  P19 P19_c01.jpg scan_box=894,1262,1536,1376 size=700x124
2026-12-03 09:11:50 UTC  CROP  P20 P20_c01.jpg scan_box=319,1503,739,1603 size=700x167
2026-12-03 09:11:50 UTC  CROP  P21 P21_c01.jpg scan_box=849,1453,1046,1564 size=700x394
2026-12-03 09:11:50 UTC  CROP  P22 P22_c01.jpg scan_box=1042,1570,1375,1694 size=700x261
2026-12-03 09:11:50 UTC  CROP  P23 P23_c01.jpg scan_box=335,1730,822,1842 size=700x161
2026-12-03 09:11:50 UTC  CROP  P24 P24_c01.jpg scan_box=858,1654,1490,1799 size=700x161
2026-12-03 09:11:50 UTC  CROP  P25 P25_c01.jpg scan_box=997,1944,1632,2039 size=700x105
2026-12-03 09:11:50 UTC  CROP  P26 P26_c01.jpg scan_box=324,2104,517,2191 size=700x316
2026-12-03 09:11:51 UTC  CROP  P29 P29_c01.jpg scan_box=11,1570,323,1953 size=570x700 on=page.jpg
2026-12-03 09:11:51 UTC  CROP  P29 P29_c02.jpg scan_box=243,1275,630,1678 size=672x700 on=page.jpg
2026-12-03 09:13:41 UTC  CROP  P29 P29_c03.jpg scan_box=11,1283,662,1957 size=676x700 on=page.jpg
2026-12-03 09:13:41 UTC  CROP  P18 P18_c02.jpg scan_box=338,1255,670,1511 size=700x540 on=page.jpg
2026-12-03 09:13:41 UTC  CROP  P16 P16_c01.jpg scan_box=1170,1175,1311,1267 size=700x457
2026-12-03 09:13:42 UTC  CROP  P10 P10_c01.jpg scan_box=781,856,1060,933 size=700x193
2026-12-03 09:14:44 UTC  READINGS  places=28 letters=55 seen_sha256=61e86ebfa79192d2f71b3df630948600580f77d2ddeabdc1400919a281738a9b
2026-12-03 09:15:52 UTC  CROP  P12 P12_c02.jpg scan_box=303,975,681,1077 size=700x189
2026-12-03 09:15:52 UTC  CROP  P19 P19_c02.jpg scan_box=728,1378,1065,1491 size=700x235
2026-12-03 09:15:52 UTC  CROP  P23 P23_c02.jpg scan_box=270,1721,624,1846 size=700x247 on=G04
2026-12-03 09:15:52 UTC  CROP  X01 X01_c01.jpg scan_box=309,2089,567,2210 size=700x328 on=G04
2026-12-03 09:16:52 UTC  CROP  P23 P23_c03.jpg scan_box=1123,1861,1447,1970 size=700x235 on=G04
2026-12-03 09:18:33 UTC  CROP  X02 X02_c01.jpg scan_box=290,1439,589,1555 size=700x272 on=G03
2026-12-03 09:21:22 UTC  APPLY  places=28 changed=17 page_sha256=3df69c4d63ee3ca21c431cfa26cc8f5ed57b141ba60a591c15b5cb8bf364a123 answers_sha256=a087a0b6b33d32a7d635806c5a619ea090e4a6e108b83c047214981ffd846980 unknown_commands=0
2026-12-03 09:21:22 UTC  DONE  all conditions hold
2026-12-03 09:32:45 UTC  DONE  all conditions hold
```
