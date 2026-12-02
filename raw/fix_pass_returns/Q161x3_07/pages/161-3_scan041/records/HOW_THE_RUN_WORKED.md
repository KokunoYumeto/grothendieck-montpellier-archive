# How the run worked: Q161x3_07_161-3_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_07_161-3_041

Page: cote 161-3, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 36 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

36 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 7 |
| open | 13 |

| decided by | places |
|---|---|
| INK | 9 |
| SENSE | 2 |
| SKELETON | 10 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| low | 6 |
| medium | 9 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 17 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:07 UTC  PLACES  places=36 pictures=8 his=0 placed_by_map=41
2026-12-02 08:23:45 UTC  CROP  P01 P01_c01.jpg scan_box=276,119,580,196 size=700x177 on=G01
2026-12-02 08:23:45 UTC  CROP  P02 P02_c01.jpg scan_box=896,106,1049,181 size=700x343 on=G01
2026-12-02 08:23:45 UTC  CROP  P04 P04_c01.jpg scan_box=818,178,1457,280 size=700x112 on=G01
2026-12-02 08:23:46 UTC  CROP  P06 P06_c01.jpg scan_box=296,349,378,424 size=700x640 on=G01
2026-12-02 08:23:46 UTC  CROP  P07 P07_c01.jpg scan_box=477,354,540,421 size=658x700 on=G01
2026-12-02 08:23:46 UTC  CROP  P08 P08_c01.jpg scan_box=1125,343,1546,425 size=700x136 on=G01
2026-12-02 08:23:46 UTC  CROP  P12 P12_c01.jpg scan_box=316,640,833,736 size=700x130 on=G02
2026-12-02 08:23:46 UTC  CROP  P13 P13_c01.jpg scan_box=574,661,1445,733 size=700x58 on=G02
2026-12-02 08:23:46 UTC  CROP  P16 P16_c01.jpg scan_box=725,745,1055,856 size=700x235 on=G02
2026-12-02 08:23:46 UTC  CROP  P17 P17_c01.jpg scan_box=1245,784,1397,850 size=700x304 on=G02
2026-12-02 08:23:47 UTC  CROP  P18 P18_c01.jpg scan_box=612,847,764,926 size=700x364 on=G03
2026-12-02 08:23:47 UTC  CROP  P19 P19_c01.jpg scan_box=750,843,1220,929 size=700x128 on=G03
2026-12-02 08:23:47 UTC  CROP  P21 P21_c01.jpg scan_box=1096,888,1347,976 size=700x245 on=G03
2026-12-02 08:23:48 UTC  CROP  P22 P22_c01.jpg scan_box=1159,918,1628,1060 size=700x212 on=G03
2026-12-02 08:23:48 UTC  CROP  P23 P23_c01.jpg scan_box=334,1000,444,1086 size=700x547 on=G03
2026-12-02 08:23:48 UTC  CROP  P24 P24_c01.jpg scan_box=916,986,1176,1101 size=700x310 on=G03
2026-12-02 08:23:48 UTC  CROP  P25 P25_c01.jpg scan_box=749,1052,1112,1179 size=700x245 on=G04
2026-12-02 08:23:48 UTC  CROP  P26 P26_c01.jpg scan_box=881,1139,1051,1222 size=700x342 on=G04
2026-12-02 08:23:49 UTC  CROP  P27 P27_c01.jpg scan_box=1112,1244,1623,1363 size=700x163 on=G04
2026-12-02 08:23:49 UTC  CROP  P28 P28_c01.jpg scan_box=471,1294,561,1381 size=700x677 on=G04
2026-12-02 08:23:49 UTC  CROP  P29 P29_c01.jpg scan_box=1463,1321,1591,1408 size=700x476 on=G04
2026-12-02 08:23:49 UTC  CROP  P30 P30_c01.jpg scan_box=437,1373,816,1460 size=700x161 on=G04
2026-12-02 08:23:49 UTC  CROP  P30 P30_c02.jpg scan_box=960,1442,1539,1531 size=700x108 on=G04
2026-12-02 08:23:49 UTC  CROP  P33 P33_c01.jpg scan_box=897,1591,1555,1704 size=700x120 on=G05
2026-12-02 08:23:50 UTC  CROP  P35 P35_c01.jpg scan_box=832,1719,1002,1779 size=700x247 on=G06
2026-12-02 08:23:50 UTC  CROP  P36 P36_c01.jpg scan_box=1134,1678,1490,1796 size=700x232 on=G06
2026-12-02 08:23:51 UTC  CROP  P37 P37_c01.jpg scan_box=904,2023,1228,2096 size=700x158 on=G06
2026-12-02 08:23:51 UTC  CROP  P38 P38_c01.jpg scan_box=1319,2011,1580,2086 size=700x201 on=G06
2026-12-02 08:23:51 UTC  CROP  P39 P39_c01.jpg scan_box=398,2089,521,2189 size=700x569 on=G06
2026-12-02 08:23:51 UTC  CROP  P40 P40_c01.jpg scan_box=1144,2074,1350,2154 size=700x272 on=G06
2026-12-02 08:23:52 UTC  CROP  P42 P42_c01.jpg scan_box=21,297,319,538 size=700x566 on=M01
2026-12-02 08:23:53 UTC  CROP  P42 P42_c02.jpg scan_box=19,488,322,732 size=700x564 on=M01
2026-12-02 08:23:53 UTC  CROP  P44 P44_c01.jpg scan_box=25,965,425,1217 size=700x441 on=M02
2026-12-02 08:23:53 UTC  CROP  P45 P45_c01.jpg scan_box=65,1153,517,1371 size=700x338 on=M02
2026-12-02 08:23:53 UTC  CROP  P46 P46_c01.jpg scan_box=22,1414,407,1848 size=621x700 on=M02
2026-12-02 08:26:30 UTC  READINGS  places=36 letters=70 seen_sha256=cb2d844ecfad6872f1984c76ed5d74611261e04ddc82f8c5b6929ecac6f7996a
2026-12-02 08:28:25 UTC  CROP  P18 P18_c02.jpg scan_box=316,844,607,931 size=700x209 on=G03
2026-12-02 08:28:25 UTC  CROP  P46 P46_c02.jpg scan_box=43,1540,198,1708 size=646x700 on=M02
2026-12-02 08:28:26 UTC  CROP  X01 X01_c01.jpg scan_box=462,1630,634,1704 size=700x301 on=G05
2026-12-02 08:28:26 UTC  CROP  X02 X02_c01.jpg scan_box=1156,2071,1626,2160 size=700x133 on=G06
2026-12-02 08:31:19 UTC  APPLY  places=36 changed=18 page_sha256=1beca4a7dd07d0ab64a7ae25cb56447a165d67b8bd607caf351a5c79d0b1dc2d answers_sha256=9234433618a5413c680ac778a9fb481478f5a397d98e14719a430d6e31d246fe unknown_commands=0
2026-12-02 08:31:19 UTC  DONE  all conditions hold
2026-12-02 08:55:18 UTC  DONE  all conditions hold
```
