# How the run worked: FIXS12_34_091

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_091

Page: cote 34, scan 91. Written by tools/done.py from out/progress.log, 2026-12-01 15:21:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 34 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 14 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:30:55 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=23
2026-12-01 10:31:30 UTC  CROP  P01 P01_c01.jpg scan_box=273,62,405,125 size=700x334
2026-12-01 10:31:30 UTC  CROP  P02 P02_c01.jpg scan_box=1374,119,1640,210 size=700x239
2026-12-01 10:31:30 UTC  CROP  P03 P03_c01.jpg scan_box=314,314,586,425 size=700x286
2026-12-01 10:31:31 UTC  CROP  P04 P04_c01.jpg scan_box=598,435,861,519 size=700x224
2026-12-01 10:31:31 UTC  CROP  P05 P05_c01.jpg scan_box=1398,508,1514,566 size=700x350
2026-12-01 10:31:31 UTC  CROP  P06 P06_c01.jpg scan_box=644,587,781,687 size=700x511
2026-12-01 10:31:31 UTC  CROP  P07 P07_c01.jpg scan_box=1177,577,1416,672 size=700x278
2026-12-01 10:31:32 UTC  CROP  P08 P08_c01.jpg scan_box=1461,582,1559,661 size=700x564
2026-12-01 10:31:32 UTC  CROP  P09 P09_c01.jpg scan_box=318,722,994,822 size=700x104
2026-12-01 10:31:32 UTC  CROP  P09 P09_c02.jpg scan_box=319,823,562,876 size=700x153
2026-12-01 10:31:32 UTC  CROP  P10 P10_c01.jpg scan_box=873,779,1327,845 size=700x102
2026-12-01 10:31:33 UTC  CROP  P11 P11_c01.jpg scan_box=338,937,678,1024 size=700x179
2026-12-01 10:31:33 UTC  CROP  P12 P12_c01.jpg scan_box=705,887,953,970 size=700x234
2026-12-01 10:31:33 UTC  CROP  P13 P13_c01.jpg scan_box=496,1005,746,1117 size=700x314
2026-12-01 10:31:34 UTC  CROP  P13 P13_c02.jpg scan_box=891,988,978,1076 size=692x700
2026-12-01 10:31:34 UTC  CROP  P13 P13_c03.jpg scan_box=1030,967,1497,1059 size=700x138
2026-12-01 10:31:34 UTC  CROP  P14 P14_c01.jpg scan_box=744,1123,823,1186 size=700x558
2026-12-01 10:31:34 UTC  CROP  P15 P15_c01.jpg scan_box=1426,1089,1652,1162 size=700x226
2026-12-01 10:31:34 UTC  CROP  P16 P16_c01.jpg scan_box=648,1329,917,1439 size=700x286
2026-12-01 10:31:35 UTC  CROP  P16 P16_c02.jpg scan_box=951,1301,1251,1408 size=700x250
2026-12-01 10:31:35 UTC  CROP  P18 P18_c01.jpg scan_box=890,1540,1159,1595 size=700x143
2026-12-01 10:31:35 UTC  CROP  P19 P19_c01.jpg scan_box=493,1625,871,1739 size=700x211
2026-12-01 10:31:35 UTC  CROP  P20 P20_c01.jpg scan_box=1159,1621,1238,1680 size=700x523
2026-12-01 10:31:36 UTC  CROP  P21 P21_c01.jpg scan_box=1079,1692,1192,1776 size=700x520
2026-12-01 10:31:36 UTC  CROP  P22 P22_c01.jpg scan_box=1256,1701,1386,1749 size=700x258
2026-12-01 10:31:36 UTC  CROP  P23 P23_c01.jpg scan_box=950,1916,1053,1984 size=700x462
2026-12-01 10:32:12 UTC  CROP  P10 P10_c02.jpg scan_box=874,812,1361,889 size=700x111 on=G03
2026-12-01 10:32:13 UTC  CROP  P13 P13_c04.jpg scan_box=674,1038,754,1116 size=700x682
2026-12-01 10:32:13 UTC  CROP  P15 P15_c02.jpg scan_box=1488,1114,1644,1185 size=700x319
2026-12-01 10:32:13 UTC  CROP  P16 P16_c03.jpg scan_box=852,1334,928,1420 size=619x700
2026-12-01 10:32:13 UTC  CROP  P19 P19_c02.jpg scan_box=321,1682,436,1816 size=601x700
2026-12-01 10:32:14 UTC  CROP  P20 P20_c02.jpg scan_box=1156,1651,1228,1723 size=700x700
2026-12-01 10:32:14 UTC  CROP  P21 P21_c02.jpg scan_box=1083,1702,1183,1821 size=588x700
2026-12-01 10:32:14 UTC  CROP  P22 P22_c02.jpg scan_box=1256,1725,1613,1800 size=700x147
2026-12-01 10:32:44 UTC  READINGS  places=23 letters=38 seen_sha256=76f097be869fafad1e0406d97170279df7ab9631cd545f2b5ca1d08b68dd7623
2026-12-01 10:33:12 UTC  CROP  P03 P03_c02.jpg scan_box=362,360,427,422 size=700x668
2026-12-01 10:33:12 UTC  CROP  P17 P17_c01.jpg scan_box=1112,1409,1180,1483 size=643x700
2026-12-01 10:33:12 UTC  CROP  P22 P22_c03.jpg scan_box=1368,1732,1445,1781 size=700x445
2026-12-01 10:34:09 UTC  APPLY  places=23 changed=10 page_sha256=a969e4623b37bc612fd05375684f1833efd3c3e5c92cae859e43b569a6c9518a answers_sha256=66f3e505e0f2a341ee1726764867484773a216761bd2b134e4b52a2b127675fd unknown_commands=0
2026-12-01 10:34:09 UTC  DONE  all conditions hold
2026-12-01 15:21:59 UTC  DONE  all conditions hold
```
