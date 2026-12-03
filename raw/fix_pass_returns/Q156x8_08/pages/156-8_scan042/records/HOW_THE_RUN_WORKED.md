# How the run worked: Q156x8_08_156-8_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_08_156-8_042

Page: cote 156-8, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 13:00:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 33 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 11 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 5 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 20 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:32:46 UTC  PLACES  places=26 pictures=4 his=0 placed_by_map=32
2026-12-03 12:34:16 UTC  CROP  P01 P01_c01.jpg scan_box=943,297,1344,402 size=700x183
2026-12-03 12:34:16 UTC  CROP  P02 P02_c01.jpg scan_box=241,407,461,487 size=700x255
2026-12-03 12:34:16 UTC  CROP  P03 P03_c01.jpg scan_box=404,417,558,487 size=700x318
2026-12-03 12:34:17 UTC  CROP  P04 P04_c01.jpg scan_box=783,583,1070,669 size=700x210
2026-12-03 12:34:17 UTC  CROP  P05 P05_c01.jpg scan_box=542,677,733,757 size=700x293
2026-12-03 12:34:17 UTC  CROP  P06 P06_c01.jpg scan_box=283,785,577,862 size=700x183
2026-12-03 12:34:17 UTC  CROP  P07 P07_c01.jpg scan_box=261,872,577,949 size=700x171
2026-12-03 12:34:17 UTC  CROP  P08 P08_c01.jpg scan_box=819,852,1110,962 size=700x265
2026-12-03 12:34:17 UTC  CROP  P08 P08_c02.jpg scan_box=1112,854,1551,959 size=700x167
2026-12-03 12:34:18 UTC  CROP  P09 P09_c01.jpg scan_box=1067,951,1567,1051 size=700x140
2026-12-03 12:34:18 UTC  CROP  P10 P10_c01.jpg scan_box=405,1061,845,1161 size=700x159
2026-12-03 12:34:18 UTC  CROP  P10 P10_c02.jpg scan_box=1273,1037,1443,1111 size=700x305
2026-12-03 12:34:18 UTC  CROP  P12 P12_c01.jpg scan_box=701,1243,1195,1347 size=700x147
2026-12-03 12:34:18 UTC  CROP  P13 P13_c01.jpg scan_box=258,1339,537,1420 size=700x203
2026-12-03 12:34:18 UTC  CROP  P14 P14_c01.jpg scan_box=1225,1291,1306,1362 size=700x614
2026-12-03 12:34:19 UTC  CROP  P15 P15_c01.jpg scan_box=975,1365,1062,1456 size=669x700
2026-12-03 12:34:45 UTC  CROP  P20 P20_c01.jpg scan_box=533,1703,768,1775 size=700x214
2026-12-03 12:34:45 UTC  CROP  P23 P23_c01.jpg scan_box=907,1735,1152,1807 size=700x206
2026-12-03 12:34:45 UTC  CROP  P24 P24_c01.jpg scan_box=1200,1811,1354,1909 size=700x445
2026-12-03 12:34:46 UTC  CROP  P24 P24_c02.jpg scan_box=638,1904,936,1986 size=700x193
2026-12-03 12:34:46 UTC  CROP  P25 P25_c01.jpg scan_box=317,2063,951,2171 size=700x119
2026-12-03 12:34:46 UTC  CROP  P29 P29_c01.jpg scan_box=338,2245,527,2311 size=700x244
2026-12-03 12:34:46 UTC  CROP  P31 P31_c01.jpg scan_box=509,2284,695,2342 size=700x218
2026-12-03 12:34:46 UTC  CROP  P32 P32_c01.jpg scan_box=736,2273,1434,2332 size=700x59
2026-12-03 12:34:47 UTC  CROP  P33 P33_c01.jpg scan_box=31,290,379,661 size=657x700 on=G01
2026-12-03 12:34:47 UTC  CROP  P35 P35_c01.jpg scan_box=22,914,264,1039 size=700x362 on=G02
2026-12-03 12:34:47 UTC  CROP  P36 P36_c01.jpg scan_box=25,983,264,1057 size=700x217 on=G02
2026-12-03 12:34:47 UTC  CROP  P37 P37_c01.jpg scan_box=31,1019,269,1089 size=700x206 on=G02
2026-12-03 12:34:47 UTC  CROP  P38 P38_c01.jpg scan_box=60,1420,249,1530 size=700x407 on=G02
2026-12-03 12:35:34 UTC  CROP  P33 P33_c02.jpg scan_box=136,292,374,509 size=700x638 on=G01
2026-12-03 12:35:35 UTC  CROP  P24 P24_c03.jpg scan_box=1257,1891,1349,1969 size=700x593
2026-12-03 12:35:35 UTC  CROP  P29 P29_c02.jpg scan_box=340,2279,532,2346 size=700x244
2026-12-03 12:35:35 UTC  CROP  P10 P10_c03.jpg scan_box=888,1065,1120,1158 size=700x281
2026-12-03 12:36:32 UTC  READINGS  places=26 letters=47 seen_sha256=95d58382a434a8c5226a193f125837171a468a8d367c930652de890adf28e022
2026-12-03 12:38:44 UTC  CROP  X01 X01_c01.jpg scan_box=461,2132,813,2214 size=700x163 on=G04
2026-12-03 12:38:44 UTC  CROP-REFUSED  P37 used=34 cap=33
2026-12-03 12:39:30 UTC  CROP  X02 X02_c01.jpg scan_box=1359,1359,1495,1427 size=700x350 on=G03
2026-12-03 12:42:14 UTC  APPLY  places=26 changed=18 page_sha256=f82d06ea786eb004054e49614618eefbfd260535d5102f3d1ac1ec477d511a28 answers_sha256=be83229c67053e56c57181ae7db15bb64c1655472f41ba72f50ba935d8fd21d2 unknown_commands=0
2026-12-03 12:42:14 UTC  DONE  all conditions hold
2026-12-03 13:00:29 UTC  APPLY  places=26 changed=18 page_sha256=f8708fc1064a9ba02858990670864d20b25754febd2db2ed600efae39090a8d3 answers_sha256=e8b2f96f016d6b1e20d102fcd7208c500fba3593f448b899e3feed1315ccb83b unknown_commands=0
2026-12-03 13:00:29 UTC  DONE  all conditions hold
```
