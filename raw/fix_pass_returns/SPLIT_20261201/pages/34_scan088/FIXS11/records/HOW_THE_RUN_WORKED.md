# How the run worked: FIXS11_34_088

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS11_34_088

Page: cote 34, scan 88. Written by tools/done.py from out/progress.log, 2026-12-01 11:01:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 38 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 14 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 2 |
| STROKE | 24 |

| confidence | places |
|---|---|
| high | 24 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:56:02 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=0
2026-12-01 10:56:53 UTC  CROP  P01 P01_c01.jpg scan_box=766,19,1179,110 size=700x154
2026-12-01 10:56:53 UTC  CROP  P01 P01_c02.jpg scan_box=1162,28,1638,155 size=700x187
2026-12-01 10:56:54 UTC  CROP  P02 P02_c01.jpg scan_box=268,184,335,258 size=634x700
2026-12-01 10:56:54 UTC  CROP  P03 P03_c01.jpg scan_box=698,180,768,248 size=700x680
2026-12-01 10:56:54 UTC  CROP  P04 P04_c01.jpg scan_box=1197,174,1306,249 size=700x482
2026-12-01 10:56:55 UTC  CROP  P05 P05_c01.jpg scan_box=265,258,399,320 size=700x324
2026-12-01 10:56:55 UTC  CROP  P06 P06_c01.jpg scan_box=583,241,684,301 size=700x416
2026-12-01 10:56:56 UTC  CROP  P07 P07_c01.jpg scan_box=1367,360,1484,425 size=700x389
2026-12-01 10:56:56 UTC  CROP  P08 P08_c01.jpg scan_box=743,299,1203,370 size=700x108
2026-12-01 10:56:56 UTC  CROP  P08 P08_c02.jpg scan_box=1167,314,1640,395 size=700x120
2026-12-01 10:56:57 UTC  CROP  P10 P10_c01.jpg scan_box=886,433,1081,516 size=700x298 on=G01
2026-12-01 10:56:57 UTC  CROP  P10 P10_c02.jpg scan_box=1105,450,1244,514 size=700x322 on=G01
2026-12-01 10:56:57 UTC  CROP  P11 P11_c01.jpg scan_box=1241,451,1610,530 size=700x150
2026-12-01 10:56:58 UTC  CROP  P12 P12_c01.jpg scan_box=267,527,576,610 size=700x188
2026-12-01 10:57:04 UTC  CROP  P13 P13_c01.jpg scan_box=903,521,1115,605 size=700x277
2026-12-01 10:57:04 UTC  CROP  P14 P14_c01.jpg scan_box=1120,539,1469,616 size=700x154
2026-12-01 10:57:04 UTC  CROP  P15 P15_c01.jpg scan_box=1468,528,1607,602 size=700x373
2026-12-01 10:57:05 UTC  CROP  P15 P15_c02.jpg scan_box=265,633,678,720 size=700x147
2026-12-01 10:57:20 UTC  CROP  P01 P01_c03.jpg scan_box=1417,66,1627,124 size=700x193
2026-12-01 10:57:21 UTC  CROP  P16 P16_c01.jpg scan_box=430,731,578,784 size=700x251
2026-12-01 10:57:22 UTC  CROP  P17 P17_c01.jpg scan_box=643,844,902,906 size=700x168
2026-12-01 10:57:25 UTC  CROP  P17 P17_c02.jpg scan_box=915,853,1144,907 size=700x165
2026-12-01 10:57:27 UTC  CROP  P18 P18_c01.jpg scan_box=618,974,837,1025 size=700x163
2026-12-01 10:57:29 UTC  CROP  P19 P19_c01.jpg scan_box=964,910,1355,1019 size=700x195
2026-12-01 10:57:31 UTC  CROP  P20 P20_c01.jpg scan_box=1263,1110,1351,1174 size=700x509 on=G03
2026-12-01 10:57:33 UTC  CROP  P21 P21_c01.jpg scan_box=618,1218,700,1288 size=700x598
2026-12-01 10:57:35 UTC  CROP  P22 P22_c01.jpg scan_box=1452,1402,1556,1487 size=700x572
2026-12-01 10:57:36 UTC  CROP  P24 P24_c01.jpg scan_box=249,1591,690,1700 size=700x173
2026-12-01 10:57:37 UTC  CROP  P25 P25_c01.jpg scan_box=1388,1557,1522,1635 size=700x407
2026-12-01 10:57:39 UTC  CROP  P26 P26_c01.jpg scan_box=564,1634,779,1745 size=700x361
2026-12-01 10:57:40 UTC  CROP  P27 P27_c01.jpg scan_box=995,1633,1366,1708 size=700x142
2026-12-01 10:57:45 UTC  CROP  P28 P28_c01.jpg scan_box=261,1787,383,1873 size=700x493
2026-12-01 10:57:46 UTC  CROP  P29 P29_c01.jpg scan_box=1421,1756,1586,1837 size=700x344
2026-12-01 10:57:48 UTC  CROP  P30 P30_c01.jpg scan_box=1096,1842,1615,1911 size=700x93
2026-12-01 10:57:50 UTC  CROP  P31 P31_c01.jpg scan_box=698,1928,842,1989 size=700x297
2026-12-01 10:57:52 UTC  CROP  P32 P32_c01.jpg scan_box=417,2008,523,2077 size=700x456
2026-12-01 10:57:53 UTC  CROP  P33 P33_c01.jpg scan_box=946,1998,1126,2061 size=700x245
2026-12-01 10:57:53 UTC  CROP  P34 P34_c01.jpg scan_box=126,229,294,348 size=700x496 on=page.jpg
2026-12-01 10:58:49 UTC  READINGS  places=34 letters=55 seen_sha256=535ea94997c9c8ed253fb0deb8b085d7dee95be314afa4dda68c946adc12c2b9
2026-12-01 11:01:21 UTC  APPLY  places=34 changed=16 page_sha256=b97b0e99ec9f0e0dddaff7642d4b4802dc6733a62bd956b060ffbde33d131dc7 answers_sha256=82fa202b889c3b1e1ab206a81719b52a4e928ff9fba4707d93235b7e89e89d25 unknown_commands=0
2026-12-01 11:01:24 UTC  DONE  all conditions hold
```
