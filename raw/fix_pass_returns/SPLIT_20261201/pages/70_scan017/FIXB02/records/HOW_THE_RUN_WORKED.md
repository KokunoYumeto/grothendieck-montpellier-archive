# How the run worked: FIXB02_70_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXB02_70_017

Page: cote 70, scan 17. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 8 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:13:13 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=17
2026-12-01 15:13:37 UTC  CROP  P01 P01_c01.jpg scan_box=706,26,897,171 size=700x531
2026-12-01 15:13:37 UTC  CROP  P01 P01_c02.jpg scan_box=897,39,1315,125 size=700x144
2026-12-01 15:13:37 UTC  CROP  P02 P02_c01.jpg scan_box=354,161,546,228 size=700x244
2026-12-01 15:13:37 UTC  CROP  P02 P02_c02.jpg scan_box=335,209,686,329 size=700x239
2026-12-01 15:13:37 UTC  CROP  P03 P03_c01.jpg scan_box=297,345,439,467 size=700x601
2026-12-01 15:13:37 UTC  CROP  P03 P03_c02.jpg scan_box=277,479,558,582 size=700x257
2026-12-01 15:13:37 UTC  CROP  P03 P03_c03.jpg scan_box=1021,575,1349,681 size=700x226
2026-12-01 15:13:37 UTC  CROP  P03 P03_c04.jpg scan_box=880,1334,1126,1375 size=700x117 on=G03
2026-12-01 15:13:37 UTC  CROP  P04 P04_c01.jpg scan_box=340,844,671,924 size=700x169
2026-12-01 15:13:37 UTC  CROP  P04 P04_c02.jpg scan_box=1216,858,1668,945 size=700x135
2026-12-01 15:13:37 UTC  CROP  P04 P04_c03.jpg scan_box=339,916,946,1002 size=700x99
2026-12-01 15:13:37 UTC  CROP  P04 P04_c04.jpg scan_box=452,988,878,1060 size=700x118
2026-12-01 15:13:37 UTC  CROP  P04 P04_c05.jpg scan_box=353,1051,739,1123 size=700x131
2026-12-01 15:13:37 UTC  CROP  P05 P05_c01.jpg scan_box=1232,1138,1348,1225 size=700x525
2026-12-01 15:13:37 UTC  CROP  P06 P06_c01.jpg scan_box=1393,1150,1473,1215 size=700x569
2026-12-01 15:13:37 UTC  CROP  P08 P08_c01.jpg scan_box=614,1270,815,1338 size=700x237
2026-12-01 15:13:37 UTC  CROP  P09 P09_c01.jpg scan_box=258,1375,334,1451 size=700x700
2026-12-01 15:13:37 UTC  CROP  P10 P10_c01.jpg scan_box=1141,1350,1363,1427 size=700x243
2026-12-01 15:13:38 UTC  CROP  P11 P11_c01.jpg scan_box=233,1461,532,1555 size=700x220
2026-12-01 15:13:38 UTC  CROP  P12 P12_c01.jpg scan_box=1044,1448,1467,1519 size=700x117
2026-12-01 15:13:38 UTC  CROP  P13 P13_c01.jpg scan_box=246,1606,374,1667 size=700x334
2026-12-01 15:13:38 UTC  CROP  P14 P14_c01.jpg scan_box=1297,1554,1391,1628 size=700x551
2026-12-01 15:13:38 UTC  CROP  P15 P15_c01.jpg scan_box=377,1748,781,1814 size=700x114
2026-12-01 15:13:38 UTC  CROP  P15 P15_c02.jpg scan_box=868,1726,1209,1797 size=700x146
2026-12-01 15:13:38 UTC  CROP  P15 P15_c03.jpg scan_box=1365,1713,1673,1815 size=700x232
2026-12-01 15:13:38 UTC  CROP  P15 P15_c04.jpg scan_box=384,1812,880,1931 size=700x168
2026-12-01 15:13:38 UTC  CROP  P16 P16_c01.jpg scan_box=273,1949,810,2030 size=700x106
2026-12-01 15:13:38 UTC  CROP  P16 P16_c02.jpg scan_box=990,1936,1629,2009 size=700x80
2026-12-01 15:13:39 UTC  CROP  P18 P18_c01.jpg scan_box=1008,2155,1212,2226 size=700x244
2026-12-01 15:13:39 UTC  CROP  P19 P19_c01.jpg scan_box=471,2269,553,2337 size=700x580
2026-12-01 15:13:53 UTC  CROP  P03 P03_c05.jpg scan_box=173,796,1153,874 size=700x56 on=G02
2026-12-01 15:13:53 UTC  CROP  P03 P03_c06.jpg scan_box=1542,546,1670,671 size=700x684 on=page.jpg
2026-12-01 15:13:53 UTC  CROP  P04 P04_c06.jpg scan_box=891,921,1105,997 size=700x249
2026-12-01 15:13:53 UTC  CROP  P06 P06_c02.jpg scan_box=1408,1134,1452,1211 size=400x700 on=G03
2026-12-01 15:13:53 UTC  CROP  P15 P15_c05.jpg scan_box=592,1800,864,1874 size=700x190
2026-12-01 15:13:53 UTC  CROP  P15 P15_c06.jpg scan_box=393,1882,859,1942 size=700x90
2026-12-01 15:13:53 UTC  CROP  P16 P16_c03.jpg scan_box=534,1947,1001,2021 size=700x111
2026-12-01 15:13:53 UTC  CROP  P01 P01_c03.jpg scan_box=947,12,1150,96 size=700x290 on=G01
2026-12-01 15:14:29 UTC  READINGS  places=17 letters=26 seen_sha256=de1d41e56b3816dad2e1c1ccb6051e5f2602a1e953f530d0cddccedd7f4fac23
2026-12-01 15:14:44 UTC  CROP  P03 P03_c07.jpg scan_box=864,797,1112,868 size=700x200
2026-12-01 15:14:44 UTC  CROP  P03 P03_c08.jpg scan_box=1461,570,1645,675 size=700x399
2026-12-01 15:14:44 UTC  CROP  P03 P03_c09.jpg scan_box=1017,582,1230,671 size=700x292
2026-12-01 15:14:44 UTC  CROP  P04 P04_c07.jpg scan_box=337,926,454,993 size=700x401
2026-12-01 15:14:44 UTC  CROP  P15 P15_c07.jpg scan_box=499,1818,555,1867 size=700x612
2026-12-01 15:14:44 UTC  CROP  P15 P15_c08.jpg scan_box=533,1877,589,1930 size=700x662
2026-12-01 15:14:44 UTC  CROP  P15 P15_c09.jpg scan_box=1267,1741,1313,1786 size=700x685
2026-12-01 15:14:44 UTC  CROP  P16 P16_c04.jpg scan_box=385,1968,590,2026 size=700x198
2026-12-01 15:15:52 UTC  APPLY  places=17 changed=7 page_sha256=51b9a2763358787e0b40b86e9473f2c007e162ec6895f0c2882fc9eb08d363fb answers_sha256=057e80d38d351ea9528cad2633158c8d5f34897bc48ec5f1095e014efd5c7671 unknown_commands=0
2026-12-01 15:15:52 UTC  DONE  all conditions hold
2026-12-01 15:38:32 UTC  DONE  all conditions hold
```
