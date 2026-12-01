# How the run worked: FIXS09_34_060

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS09_34_060

Page: cote 34, scan 60. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 37 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 58 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

37 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| PLAIN | 11 |
| SKELETON | 5 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 32 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:48:47 UTC  PLACES  places=37 pictures=6 his=0 placed_by_map=0
2026-12-01 10:49:46 UTC  CROP  P01 P01_c01.jpg scan_box=204,63,473,129 size=700x172
2026-12-01 10:49:46 UTC  CROP  P02 P02_c01.jpg scan_box=349,48,689,147 size=700x204
2026-12-01 10:49:46 UTC  CROP  P02 P02_c02.jpg scan_box=675,47,1002,138 size=700x195
2026-12-01 10:49:47 UTC  CROP  P03 P03_c01.jpg scan_box=651,126,859,193 size=700x225
2026-12-01 10:49:47 UTC  CROP  P04 P04_c01.jpg scan_box=518,161,1061,294 size=700x171
2026-12-01 10:49:48 UTC  CROP  P04 P04_c02.jpg scan_box=1052,143,1466,255 size=700x189
2026-12-01 10:49:48 UTC  CROP  P04 P04_c03.jpg scan_box=1431,152,1659,265 size=700x347
2026-12-01 10:49:50 UTC  CROP  P04 P04_c04.jpg scan_box=269,285,676,365 size=700x138
2026-12-01 10:49:50 UTC  CROP  P05 P05_c01.jpg scan_box=917,236,1051,334 size=700x512
2026-12-01 10:49:51 UTC  CROP  P06 P06_c01.jpg scan_box=929,312,1371,390 size=700x124
2026-12-01 10:49:51 UTC  CROP  P07 P07_c01.jpg scan_box=893,405,1017,477 size=700x406
2026-12-01 10:49:52 UTC  CROP  P08 P08_c01.jpg scan_box=1308,372,1659,464 size=700x183
2026-12-01 10:49:52 UTC  CROP  P09 P09_c01.jpg scan_box=605,491,748,557 size=700x323
2026-12-01 10:49:52 UTC  CROP  P10 P10_c01.jpg scan_box=237,508,423,692 size=700x692 on=G01
2026-12-01 10:49:53 UTC  CROP  P11 P11_c01.jpg scan_box=504,715,669,791 size=700x322
2026-12-01 10:49:54 UTC  CROP  P12 P12_c01.jpg scan_box=1176,659,1257,743 size=675x700
2026-12-01 10:49:55 UTC  CROP  P13 P13_c01.jpg scan_box=530,766,587,882 size=344x700
2026-12-01 10:49:56 UTC  CROP  P14 P14_c01.jpg scan_box=1237,754,1341,822 size=700x458
2026-12-01 10:49:57 UTC  CROP  P15 P15_c01.jpg scan_box=925,850,1133,951 size=700x340
2026-12-01 10:49:58 UTC  CROP  P16 P16_c01.jpg scan_box=1321,839,1502,914 size=700x290
2026-12-01 10:49:59 UTC  CROP  P17 P17_c01.jpg scan_box=395,942,649,1024 size=700x226
2026-12-01 10:50:01 UTC  CROP  P18 P18_c01.jpg scan_box=1044,939,1145,1015 size=700x527
2026-12-01 10:50:02 UTC  CROP  P19 P19_c01.jpg scan_box=1171,958,1394,1005 size=700x148
2026-12-01 10:50:03 UTC  CROP  P20 P20_c01.jpg scan_box=325,1056,446,1125 size=700x399
2026-12-01 10:50:03 UTC  CROP  P21 P21_c01.jpg scan_box=697,998,882,1096 size=700x371
2026-12-01 10:50:04 UTC  CROP  P22 P22_c01.jpg scan_box=766,1062,845,1112 size=700x443
2026-12-01 10:50:05 UTC  CROP  P23 P23_c01.jpg scan_box=1035,1035,1193,1107 size=700x319
2026-12-01 10:50:06 UTC  CROP  P24 P24_c01.jpg scan_box=281,1134,769,1226 size=700x132 on=page.jpg
2026-12-01 10:50:07 UTC  CROP  P25 P25_c01.jpg scan_box=471,1122,925,1241 size=700x183 on=page.jpg
2026-12-01 10:50:08 UTC  CROP  P26 P26_c01.jpg scan_box=901,1057,1258,1159 size=700x200
2026-12-01 10:50:08 UTC  CROP  P26 P26_c02.jpg scan_box=1284,1048,1621,1139 size=700x189
2026-12-01 10:50:09 UTC  CROP  P26 P26_c03.jpg scan_box=258,1176,784,1408 size=700x309 on=page.jpg
2026-12-01 10:50:10 UTC  CROP  P26 P26_c04.jpg scan_box=749,1149,1252,1408 size=700x360 on=page.jpg
2026-12-01 10:50:10 UTC  CROP  P26 P26_c05.jpg scan_box=1221,1142,1617,1405 size=700x465 on=page.jpg
2026-12-01 10:50:11 UTC  CROP  P26 P26_c06.jpg scan_box=258,1381,784,1705 size=700x431 on=page.jpg
2026-12-01 10:50:12 UTC  CROP  P26 P26_c07.jpg scan_box=742,1378,1248,1702 size=700x448 on=page.jpg
2026-12-01 10:50:13 UTC  CROP  P26 P26_c08.jpg scan_box=1221,1355,1625,1675 size=700x554 on=page.jpg
2026-12-01 10:50:14 UTC  CROP  P27 P27_c01.jpg scan_box=860,1657,1292,1806 size=700x241
2026-12-01 10:50:15 UTC  CROP  P28 P28_c01.jpg scan_box=1307,1742,1661,1842 size=700x198
2026-12-01 10:50:16 UTC  CROP  P29 P29_c01.jpg scan_box=1121,1849,1308,1899 size=700x187
2026-12-01 10:50:17 UTC  CROP  P30 P30_c01.jpg scan_box=1353,1825,1558,1895 size=700x239
2026-12-01 10:50:18 UTC  CROP  P31 P31_c01.jpg scan_box=436,1461,898,1637 size=700x267
2026-12-01 10:50:20 UTC  CROP  P31 P31_c02.jpg scan_box=856,1469,1346,1651 size=700x260
2026-12-01 10:50:21 UTC  CROP  P32 P32_c01.jpg scan_box=224,1976,524,2080 size=700x243
2026-12-01 10:50:22 UTC  CROP  P33 P33_c01.jpg scan_box=615,1998,692,2073 size=700x682
2026-12-01 10:50:23 UTC  CROP  P34 P34_c01.jpg scan_box=1260,1963,1350,2032 size=700x537
2026-12-01 10:50:23 UTC  CROP  P35 P35_c01.jpg scan_box=1440,1946,1520,2033 size=644x700
2026-12-01 10:50:25 UTC  CROP  P37 P37_c01.jpg scan_box=24,1818,248,2037 size=700x684
2026-12-01 10:50:26 UTC  CROP  P37 P37_c02.jpg scan_box=23,1928,235,2066 size=700x456
2026-12-01 10:50:53 UTC  CROP  P17 P17_c02.jpg scan_box=403,963,649,1042 size=700x225
2026-12-01 10:50:54 UTC  CROP  P26 P26_c09.jpg scan_box=254,1617,753,1835 size=700x306 on=page.jpg
2026-12-01 10:50:54 UTC  CROP  P26 P26_c10.jpg scan_box=738,1640,1267,1782 size=700x188 on=page.jpg
2026-12-01 10:50:55 UTC  CROP  P26 P26_c11.jpg scan_box=704,1111,1225,1245 size=700x180 on=page.jpg
2026-12-01 10:50:56 UTC  CROP  P31 P31_c03.jpg scan_box=261,1857,732,2033 size=700x262 on=G05
2026-12-01 10:50:57 UTC  CROP  P31 P31_c04.jpg scan_box=724,1862,1186,2004 size=700x215 on=G05
2026-12-01 10:50:59 UTC  CROP  P31 P31_c05.jpg scan_box=1174,1866,1570,1963 size=700x171 on=G05
2026-12-01 10:50:59 UTC  CROP  P32 P32_c02.jpg scan_box=227,1990,603,2104 size=700x212
2026-12-01 10:51:00 UTC  CROP  P36 P36_c01.jpg scan_box=788,2052,972,2126 size=700x282
2026-12-01 10:52:10 UTC  READINGS  places=37 letters=53 seen_sha256=b0c9f008d58636c972e1da3c83086b197f1fe9f75410f95c54c8f6e7caad742e
2026-12-01 10:52:55 UTC  CROP  P26 P26_c12.jpg scan_box=983,1069,1076,1133 size=700x482
2026-12-01 10:53:02 UTC  CROP  P36 P36_c02.jpg scan_box=966,2038,1384,2101 size=700x106
2026-12-01 10:53:06 UTC  CROP  P02 P02_c03.jpg scan_box=368,60,573,139 size=700x270
2026-12-01 10:54:28 UTC  APPLY-STOPPED  row P02: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is '\deleted{En effet, \illegible{3} 1.5.} \inserted{1°) L'existence d
2026-12-01 10:54:34 UTC  APPLY  places=37 changed=10 page_sha256=6e6516716d7b0e4c6726a54bc1502fc4b5f29eaa79e6e7b1f93cabff34f15129 answers_sha256=793891e2af4de283da330898cad95e453e6893fca0eaf9d02a5b9e6c43eedf43 unknown_commands=0
2026-12-01 10:54:34 UTC  DONE  all conditions hold
2026-12-01 15:18:07 UTC  DONE  all conditions hold
```
