# How the run worked: FIXA65_83_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA65_83_082

Page: cote 83, scan 82. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |

Flags (out/flags.tsv): 4.

## The log

```
2026-12-01 15:15:14 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=14
2026-12-01 15:16:04 UTC  CROP  P01 P01_c01.jpg scan_box=370,200,552,337 size=700x527
2026-12-01 15:16:04 UTC  CROP  P02 P02_c01.jpg scan_box=239,348,594,486 size=700x272
2026-12-01 15:16:04 UTC  CROP  P04 P04_c01.jpg scan_box=1281,382,1395,452 size=700x430
2026-12-01 15:16:04 UTC  CROP  P06 P06_c01.jpg scan_box=1296,910,1655,1022 size=700x218
2026-12-01 15:16:05 UTC  CROP  P07 P07_c01.jpg scan_box=212,1083,349,1147 size=700x327
2026-12-01 15:16:05 UTC  CROP  P08 P08_c01.jpg scan_box=181,1173,325,1276 size=700x501
2026-12-01 15:16:05 UTC  CROP  P08 P08_c02.jpg scan_box=717,1145,993,1264 size=700x302
2026-12-01 15:16:05 UTC  CROP  P09 P09_c01.jpg scan_box=194,1291,693,1391 size=700x140
2026-12-01 15:16:05 UTC  CROP  P10 P10_c01.jpg scan_box=311,1394,556,1490 size=700x274
2026-12-01 15:16:05 UTC  CROP  P11 P11_c01.jpg scan_box=1163,1450,1490,1594 size=700x308 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P12 P12_c01.jpg scan_box=518,1725,791,1803 size=700x200
2026-12-01 15:16:05 UTC  CROP  P15 P15_c01.jpg scan_box=231,1970,367,2050 size=700x412
2026-12-01 15:16:05 UTC  CROP  P16 P16_c01.jpg scan_box=389,1947,526,2043 size=700x491
2026-12-01 15:16:05 UTC  CROP  P17 P17_c01.jpg scan_box=1224,1942,1605,2016 size=700x136
2026-12-01 15:16:05 UTC  CROP  P18 P18_c01.jpg scan_box=450,2052,672,2133 size=700x255
2026-12-01 15:16:05 UTC  CROP  P20 P20_c01.jpg scan_box=11,1283,554,1809 size=700x678 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P20 P20_c02.jpg scan_box=362,928,932,1502 size=695x700 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P20 P20_c03.jpg scan_box=19,1641,590,2216 size=695x700 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P20 P20_c04.jpg scan_box=406,1207,992,1785 size=700x690 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P20 P20_c05.jpg scan_box=3,1900,422,2331 size=681x700 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P20 P20_c06.jpg scan_box=665,741,1171,1247 size=700x700 on=page.jpg
2026-12-01 15:16:05 UTC  CROP  P08 P08_c03.jpg scan_box=201,1013,271,1088 size=653x700
2026-12-01 15:16:05 UTC  CROP  P12 P12_c02.jpg scan_box=595,1511,1043,1587 size=700x119
2026-12-01 15:16:51 UTC  CROP  P11 P11_c02.jpg scan_box=798,1612,1265,1690 size=700x117 on=G04
2026-12-01 15:16:51 UTC  CROP  P12 P12_c03.jpg scan_box=510,1704,1358,1797 size=700x77 on=G04
2026-12-01 15:16:51 UTC  CROP  P06 P06_c02.jpg scan_box=359,908,684,1009 size=700x218 on=G02
2026-12-01 15:16:51 UTC  CROP  P06 P06_c03.jpg scan_box=803,913,1093,1008 size=700x229 on=G02
2026-12-01 15:16:51 UTC  CROP  P06 P06_c04.jpg scan_box=1546,901,1663,1020 size=688x700 on=G02
2026-12-01 15:16:52 UTC  CROP  P04 P04_c02.jpg scan_box=707,386,1039,465 size=700x167 on=G01
2026-12-01 15:16:52 UTC  CROP  P17 P17_c02.jpg scan_box=1399,1937,1625,2021 size=700x260 on=G04
2026-12-01 15:17:15 UTC  READINGS  places=15 letters=29 seen_sha256=329e9d864f4baca50b3a1c28da34bd5f23fd29101018ae2dfd9d84376761cd79
2026-12-01 15:17:35 UTC  CROP  P06 P06_c05.jpg scan_box=647,919,842,1003 size=700x302 on=G02
2026-12-01 15:17:35 UTC  CROP  P06 P06_c06.jpg scan_box=875,916,1076,992 size=700x265 on=G02
2026-12-01 15:17:35 UTC  CROP  P08 P08_c04.jpg scan_box=692,1142,778,1242 size=602x700 on=G03
2026-12-01 15:17:35 UTC  CROP  P04 P04_c03.jpg scan_box=1287,369,1399,454 size=700x531 on=G01
2026-12-01 15:17:35 UTC  CROP  P11 P11_c03.jpg scan_box=807,1623,1042,1691 size=700x203 on=G04
2026-12-01 15:17:35 UTC  CROP  P20 P20_c07.jpg scan_box=242,1482,825,2028 size=700x656 on=page.jpg
2026-12-01 15:17:35 UTC  CROP  P20 P20_c08.jpg scan_box=545,948,1135,1494 size=700x648 on=page.jpg
2026-12-01 15:18:36 UTC  APPLY  places=15 changed=5 page_sha256=a7448658b69dcf9d34b9164677a473067b7777116feb54aec40103511fa64caa answers_sha256=a65500af0afb49ad68ccc1fb8e8fc3be3e3337f0d4fcf95566a15262cea8e63c unknown_commands=0
2026-12-01 15:18:37 UTC  DONE  all conditions hold
2026-12-01 15:38:52 UTC  DONE  all conditions hold
```
