# How the run worked: FIXA11_43_069

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA11_43_069

Page: cote 43, scan 69. Written by tools/done.py from out/progress.log, 2026-12-01 11:06:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 13 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 10:19:33 UTC  PLACES  places=25 pictures=7 his=0 placed_by_map=0
2026-12-01 10:20:33 UTC  CROP  P01 P01_c01.jpg scan_box=417,90,543,142 size=700x289
2026-12-01 10:20:33 UTC  CROP  P01 P01_c02.jpg scan_box=215,178,265,240 size=565x700 on=G02
2026-12-01 10:20:34 UTC  CROP  P01 P01_c03.jpg scan_box=785,219,846,275 size=700x643 on=G02
2026-12-01 10:20:34 UTC  CROP  P02 P02_c01.jpg scan_box=274,226,670,319 size=700x164
2026-12-01 10:20:35 UTC  CROP  P03 P03_c01.jpg scan_box=609,358,780,435 size=700x315 on=G03
2026-12-01 10:20:35 UTC  CROP  P05 P05_c01.jpg scan_box=849,504,923,549 size=700x426
2026-12-01 10:20:35 UTC  CROP  P07 P07_c01.jpg scan_box=738,572,816,638 size=700x592
2026-12-01 10:20:36 UTC  CROP  P08 P08_c01.jpg scan_box=238,729,392,802 size=700x332
2026-12-01 10:20:37 UTC  CROP  P08 P08_c02.jpg scan_box=533,728,677,794 size=700x321
2026-12-01 10:20:37 UTC  CROP  P10 P10_c01.jpg scan_box=580,842,1105,911 size=700x92
2026-12-01 10:20:37 UTC  CROP  P11 P11_c01.jpg scan_box=640,906,922,997 size=700x226 on=G04
2026-12-01 10:20:38 UTC  CROP  P12 P12_c01.jpg scan_box=1221,918,1357,974 size=700x288 on=G04
2026-12-01 10:20:38 UTC  CROP  P13 P13_c01.jpg scan_box=447,990,661,1071 size=700x265 on=G04
2026-12-01 10:20:57 UTC  CROP  P14 P14_c01.jpg scan_box=1007,972,1268,1038 size=700x177 on=G04
2026-12-01 10:20:57 UTC  CROP  P14 P14_c02.jpg scan_box=805,1025,902,1106 size=700x585 on=G04
2026-12-01 10:20:58 UTC  CROP  P14 P14_c03.jpg scan_box=1125,1022,1399,1095 size=700x186 on=G04
2026-12-01 10:20:58 UTC  CROP  P15 P15_c01.jpg scan_box=886,1207,1474,1391 size=700x219 on=page.jpg
2026-12-01 10:20:59 UTC  CROP  P15 P15_c02.jpg scan_box=898,1452,1057,1502 size=700x220 on=G05
2026-12-01 10:20:59 UTC  CROP  P15 P15_c03.jpg scan_box=1065,1448,1189,1512 size=700x361 on=G05
2026-12-01 10:21:00 UTC  CROP  P15 P15_c04.jpg scan_box=954,1608,1188,1685 size=700x230 on=page.jpg
2026-12-01 10:21:00 UTC  CROP  P16 P16_c01.jpg scan_box=76,1697,155,1800 size=537x700 on=G06
2026-12-01 10:21:01 UTC  CROP  P16 P16_c02.jpg scan_box=364,1716,449,1807 size=654x700 on=G06
2026-12-01 10:21:01 UTC  CROP  P17 P17_c01.jpg scan_box=611,1741,935,1840 size=700x214
2026-12-01 10:21:02 UTC  CROP  P18 P18_c01.jpg scan_box=619,1881,913,1994 size=700x269 on=G07
2026-12-01 10:21:02 UTC  CROP  P21 P21_c01.jpg scan_box=1134,1944,1221,2019 size=700x603
2026-12-01 10:21:03 UTC  CROP  P22 P22_c01.jpg scan_box=1225,1938,1574,2027 size=700x179
2026-12-01 10:21:03 UTC  CROP  P23 P23_c01.jpg scan_box=968,2017,1341,2100 size=700x156
2026-12-01 10:21:04 UTC  CROP  P24 P24_c01.jpg scan_box=1349,2016,1418,2084 size=700x690
2026-12-01 10:21:23 UTC  CROP  P04 P04_c01.jpg scan_box=478,499,678,584 size=700x298
2026-12-01 10:21:24 UTC  CROP  P06 P06_c01.jpg scan_box=1092,493,1387,554 size=700x145
2026-12-01 10:21:24 UTC  CROP  P09 P09_c01.jpg scan_box=444,843,563,906 size=700x371
2026-12-01 10:21:25 UTC  CROP  P14 P14_c04.jpg scan_box=741,975,1112,1035 size=700x113 on=G04
2026-12-01 10:21:25 UTC  CROP  P14 P14_c05.jpg scan_box=1289,1024,1580,1094 size=700x168 on=G04
2026-12-01 10:21:26 UTC  CROP  P19 P19_c01.jpg scan_box=1159,1847,1560,1904 size=700x100
2026-12-01 10:21:26 UTC  CROP  P20 P20_c01.jpg scan_box=1354,1898,1610,1951 size=700x145
2026-12-01 10:21:27 UTC  CROP  P22 P22_c02.jpg scan_box=1357,1989,1567,2035 size=700x153
2026-12-01 10:21:27 UTC  CROP  P25 P25_c01.jpg scan_box=1515,2022,1589,2074 size=700x492
2026-12-01 10:22:19 UTC  READINGS  places=25 letters=37 seen_sha256=ed6741fe3602cc5244ae72cc57c8e20a9bec8530dc6ec3c9f6eb9ca8c3c20234
2026-12-01 10:22:40 UTC  CROP  P01 P01_c04.jpg scan_box=640,204,706,242 size=700x403 on=G02
2026-12-01 10:22:40 UTC  CROP  P04 P04_c02.jpg scan_box=450,430,838,503 size=700x132
2026-12-01 10:22:40 UTC  CROP  P04 P04_c03.jpg scan_box=854,423,1456,500 size=700x90
2026-12-01 10:22:41 UTC  CROP  P08 P08_c03.jpg scan_box=346,744,533,784 size=700x150
2026-12-01 10:22:41 UTC  CROP  P10 P10_c02.jpg scan_box=439,836,848,929 size=700x159 on=page.jpg
2026-12-01 10:22:42 UTC  CROP  P14 P14_c06.jpg scan_box=891,1044,1120,1098 size=700x165 on=G04
2026-12-01 10:22:42 UTC  CROP  P16 P16_c03.jpg scan_box=1057,1423,1184,1502 size=700x435
2026-12-01 10:22:43 UTC  CROP  P18 P18_c02.jpg scan_box=704,1921,785,1996 size=700x648 on=G07
2026-12-01 10:23:20 UTC  CROP  P04 P04_c04.jpg scan_box=1134,428,1480,500 size=700x146
2026-12-01 10:23:20 UTC  CROP  P10 P10_c03.jpg scan_box=731,843,1098,905 size=700x118
2026-12-01 10:23:21 UTC  CROP  P09 P09_c02.jpg scan_box=1091,904,1173,970 size=700x563
2026-12-01 10:23:21 UTC  CROP  P14 P14_c07.jpg scan_box=1025,977,1104,1027 size=700x443 on=G04
2026-12-01 10:23:22 UTC  CROP  P18 P18_c03.jpg scan_box=704,1929,792,1996 size=700x533 on=G07
2026-12-01 10:24:17 UTC  APPLY  places=25 changed=14 page_sha256=0f7048cbdb982fd3536f53141ab0666bee41130fa4db36955f6c9933fd84be4f answers_sha256=a68023259602527b216c4cd7d737292b30e70766b235a004891e1db519c83985 unknown_commands=0
2026-12-01 10:24:42 UTC  DONE  all conditions hold
2026-12-01 11:06:01 UTC  DONE  all conditions hold
```
